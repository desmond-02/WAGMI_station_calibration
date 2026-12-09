"""calib.py remote-solve: solve ON the station, from the episode in its own ~/recordings; only results/ come
back. Nothing large crosses the network, which matters when the link to a station is slow (a tailscale
relay moves ~0.5 MB/s; a hand-eye episode is 1.5-3 GB).

On the station, everything lives in ~/wagmi_station_calibration (this repo's calib.py + tools/, a venv with
requirements.txt and an ffmpeg from imageio-ffmpeg; WAGMI, its container and the system python are not
touched). The episode is hard-linked from ~/recordings (no copy, no extra disk; the validator deleting the
original after upload does not remove the link). tools/station_run.py runs the solve at the lowest
priority and pauses it while the station records.
"""
import glob
import json
import os
import subprocess
import sys
import time

import yaml

from .station import Station

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REMOTE_DIR = "wagmi_station_calibration"
POLL_S = 10

# Idempotent: creates the venv once, reinstalls only when requirements.txt changes. The station's python has
# no ensurepip (python3-venv is not installed), so the venv is made without pip and pip is bootstrapped.
SETUP = r'''
set -e
cd "$HOME/wagmi_station_calibration"
if [ ! -x .venv/bin/python ]; then python3 -m venv --without-pip .venv; fi
if ! .venv/bin/python -m pip --version >/dev/null 2>&1; then
  curl -fsSL https://bootstrap.pypa.io/get-pip.py -o /tmp/wagmi_calib_get-pip.py \
    || curl -fsSL https://bootstrap.pypa.io/pip/3.10/get-pip.py -o /tmp/wagmi_calib_get-pip.py
  .venv/bin/python /tmp/wagmi_calib_get-pip.py -q
  rm -f /tmp/wagmi_calib_get-pip.py
fi
want="$(sha256sum requirements.txt | cut -c1-16)+imageio-ffmpeg"
if [ "$(cat .venv/.wagmi_calib_env 2>/dev/null)" != "$want" ]; then
  echo "installing the solve's python packages (once per requirements.txt) ..."
  nice -n 19 .venv/bin/python -m pip install -q -r requirements.txt imageio-ffmpeg
  ln -sf "$(.venv/bin/python -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')" .venv/bin/ffmpeg
  echo "$want" > .venv/.wagmi_calib_env
fi
.venv/bin/python -c "import cv2, numpy, scipy, mcap, yaml; print('env: opencv', cv2.__version__, 'numpy', numpy.__version__)"
echo "env: $(.venv/bin/ffmpeg -version | head -1)"
'''


def _sh(argv, **kw):
    return subprocess.run(argv, **kw)


def _newest_other_with_results(station_dir, calib):
    c = sorted((d for d in glob.glob(os.path.join(station_dir, "*"))
                if os.path.isdir(d) and os.path.abspath(d) != calib
                and os.path.exists(os.path.join(d, "results", "solve.json"))), reverse=True)
    return c[0] if c else None


def cmd_remote_solve(a):
    calib = os.path.abspath(a.calib_dir.rstrip("/"))
    sdir = os.path.dirname(calib)
    cfg = yaml.safe_load(open(os.path.join(sdir, "station.yaml")))
    user, host = cfg.get("user", "robo"), cfg["host"]
    st = Station(host, user)
    target = f"{user}@{host}"
    home = st.run("echo $HOME").strip()
    root = f"{home}/{REMOTE_DIR}"
    rstation = f"{root}/stations/{os.path.basename(sdir)}"
    rcalib = f"{rstation}/{os.path.basename(calib)}"
    print(f"station {cfg['station']} ({target}); working folder there: {rcalib}")

    if st.run(f"cat ~/.wagmi/station_id", check=False).strip() != str(cfg["station"]):
        raise SystemExit(f"{host} is not station {cfg['station']} (station.yaml): refusing")
    eps = [a.episode] + ([a.center_episode] if a.center == "handeye" and a.center_episode else [])
    if a.center == "handeye" and not a.center_episode:
        raise SystemExit("--center handeye needs --center-episode (the head hand-eye episode in ~/recordings)")
    for ep in eps:
        if st.run(f"test -f ~/recordings/{ep}/episode.json && echo ok", check=False).strip() != "ok":
            raise SystemExit(f"{ep}: not a finished episode in the station's ~/recordings (already deleted after upload?)")

    print("code -> station")
    st.run(f"mkdir -p {root}/tools {rcalib}/episodes/handeye {rcalib}/episodes/center_handeye")
    r = _sh(["rsync", "-a", "--delete", "--exclude", "__pycache__", os.path.join(HERE, "tools") + "/", f"{target}:{root}/tools/"])
    r2 = _sh(["rsync", "-a", os.path.join(HERE, "calib.py"), os.path.join(HERE, "requirements.txt"), f"{target}:{root}/"])
    if r.returncode or r2.returncode:
        raise SystemExit("copying the code to the station failed")
    st.run(f"cat > {rstation}/station.yaml", input=open(os.path.join(sdir, "station.yaml")).read())

    print("python environment on the station:")
    print("  " + st.run(SETUP, timeout=3600).strip().replace("\n", "\n  "))

    print("episodes (hard links into ~/recordings, no copy):")
    for kind, ep in [("handeye", a.episode)] + ([("center_handeye", a.center_episode)] if a.center == "handeye" else []):
        d = f"{rcalib}/episodes/{kind}"
        st.run(f"cd {d} && for x in ep_*; do [ -e \"$x\" ] && [ \"$x\" != {ep} ] && sudo rm -rf -- \"$x\"; done; "
               f"[ -d {d}/{ep} ] || sudo cp -al ~/recordings/{ep} {d}/{ep}")
        print(f"  {kind}: {ep}")

    args = ["--center", a.center]
    if a.center == "keep":
        prev = os.path.abspath(a.center_from) if a.center_from else _newest_other_with_results(sdir, calib)
        if not prev or not os.path.exists(os.path.join(prev, "results", "solve.json")):
            raise SystemExit("--center keep: no earlier calibration with results here (give --center-from)")
        rprev = f"{rstation}/{os.path.basename(prev)}"
        st.run(f"mkdir -p {rprev}/results")
        for f in ("solve.json", "camera_extrinsics.yaml"):
            st.run(f"cat > {rprev}/results/{f}", input=open(os.path.join(prev, "results", f)).read())
        args += ["--center-from", rprev]
        print(f"center: kept from {os.path.basename(prev)}")
    if a.no_preview:
        args.append("--no-preview")

    state = st.run(f"cat {rcalib}/remote/status.json 2>/dev/null", check=False).strip()
    running = None
    if state:
        try:
            j = json.loads(state)
        except ValueError:
            j = {}
        if j.get("state") in ("waiting", "running", "paused") and \
                st.run(f"kill -0 {j.get('pid')} 2>/dev/null && echo alive", check=False).strip() == "alive":
            running = j
    if running:
        # Started earlier (a dropped link, or the command run again): follow that one instead of a second solve.
        if running.get("args") != args:
            raise SystemExit(f"a solve with other arguments is running there ({running.get('args')}); wait for it")
        print(f"a solve of this folder is already running on the station (pid {running.get('pid')}): following it")
    else:
        st.run(f"rm -rf {rcalib}/remote {rcalib}/results")
        # setsid -f: fully detached, so this ssh call returns at once and a dropped link does not stop it
        st.run(f"cd {root} && setsid -f python3 tools/station_run.py {rcalib} {' '.join(args)} "
               f">/dev/null 2>&1 </dev/null; echo started")
        print("solve started on the station (lowest priority; paused while it records). Following it:")

    offset, t0, last, misses = 0, time.time(), None, 0
    while True:
        time.sleep(POLL_S)
        try:
            out = st.run(f"cat {rcalib}/remote/status.json 2>/dev/null; echo; echo @@LOG@@; "
                         f"tail -c +{offset + 1} {rcalib}/remote/solve.log 2>/dev/null", timeout=60, check=False)
            misses = 0
        except Exception as e:  # noqa: BLE001 - a flaky link must not kill the follower: the solve goes on
            misses += 1
            print(f"  (station not reachable: {type(e).__name__}; the solve keeps running there)")
            if misses > 60:
                raise SystemExit(f"lost the station for 10 min; the solve may still finish: rerun with the same "
                                 f"arguments later, or fetch {rcalib}/results by hand")
            continue
        head, _, logpart = out.partition("@@LOG@@\n")
        if logpart:
            sys.stdout.write(logpart)
            sys.stdout.flush()
            offset += len(logpart.encode())
        try:
            s = json.loads(head.strip() or "{}")
        except ValueError:
            continue
        if s.get("state") != last and s.get("state") in ("waiting", "paused"):
            print(f"  [{s['state']}: an episode is recording]")
        last = s.get("state")
        if last in ("done", "failed"):
            break
    if last == "failed":
        raise SystemExit(f"the solve failed on the station (return code {s.get('rc')}); log above, also in {rcalib}/remote/solve.log")

    print("results -> here")
    os.makedirs(os.path.join(calib, "results"), exist_ok=True)
    os.makedirs(os.path.join(calib, "episodes", "handeye", a.episode), exist_ok=True)
    for src, dst, extra in [(f"{rcalib}/results/", os.path.join(calib, "results") + "/", []),
                            (f"{rcalib}/remote/solve.log", os.path.join(calib, "results", "solve_on_station.log"), []),
                            (f"{rcalib}/episodes/handeye/{a.episode}/", os.path.join(calib, "episodes", "handeye", a.episode) + "/",
                             ["--exclude", "*.mcap"])]:
        for attempt in range(5):
            if _sh(["rsync", "-a", "--timeout=120"] + extra + [f"{target}:{src}", dst]).returncode == 0:
                break
            time.sleep(10)
        else:
            raise SystemExit(f"could not fetch {src}; it is on the station, fetch it by hand")
    paused = f", paused {s.get('paused_s', 0):.0f} s for recordings" if s.get("pauses") else ""
    print(f"\ndone in {(time.time() - t0) / 60:.1f} min{paused}. Results in {calib}/results/ "
          f"(report.md, camera_extrinsics.yaml, preview_*.jpg).\n"
          f"Next, as usual:  calib.py apply {os.path.relpath(calib)} --dry-run")
