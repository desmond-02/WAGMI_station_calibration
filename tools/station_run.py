#!/usr/bin/env python3
"""Runs ON a WAGMI station, started by `calib.py remote-solve` (system python3, standard library only).

    python3 tools/station_run.py <calib folder> [calib.py solve arguments ...]

Starts one `calib.py solve <calib folder> --on-station ...` from the station's own venv, at the lowest CPU
and disk priority, in its own process group, and keeps it out of the way of recording:

  * it does not start while an episode is recording;
  * while one records, the whole solve (python, its worker processes, ffmpeg) is PAUSED with SIGSTOP and
    resumed with SIGCONT a few seconds after recording stopped. A paused solve costs the cameras nothing:
    on these stations any CPU taken during a recording shows up as lost camera frames.

"Recording" is the rule the eastworlds validator uses (the recorder keeps a lock file fresh while it
records; fresh = touched in the last 120 s), plus any bag written to in the last 20 s.

Writes <calib>/remote/status.json (state, pid, paused seconds, return code) and <calib>/remote/solve.log.
It is started detached (setsid + nohup), so it keeps going if the ssh session that started it drops.
"""
import glob
import json
import os
import signal
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCKS = ("/run/eastworlds/recording.lock", "/var/lib/eastworlds/recording.lock")
LOCK_MAX_AGE_S = 120
BAG_FRESH_S = 20
RESUME_AFTER_IDLE_S = 5


def recording():
    now = time.time()
    for p in LOCKS:
        try:
            if now - os.stat(p).st_mtime <= LOCK_MAX_AGE_S:
                return True
        except OSError:
            pass
    for p in glob.glob(os.path.expanduser("~/recordings/*/*.mcap")):
        try:
            if now - os.stat(p).st_mtime < BAG_FRESH_S:
                return True
        except OSError:
            pass
    return False


def main():
    calib, extra = os.path.abspath(sys.argv[1]), sys.argv[2:]
    rd = os.path.join(calib, "remote")
    os.makedirs(rd, exist_ok=True)
    status_path = os.path.join(rd, "status.json")
    st = {"state": "waiting", "started": None, "finished": None, "pid": os.getpid(), "paused_s": 0.0,
          "pauses": 0, "rc": None, "args": extra}

    def status(**kw):
        st.update(kw)
        tmp = status_path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(st, f)
        os.replace(tmp, status_path)

    log_path = os.path.join(rd, "solve.log")
    open(log_path, "w").close()
    log = open(log_path, "a", buffering=1)

    def say(msg):
        log.write(f"[station_run {time.strftime('%H:%M:%S')}] {msg}\n")

    status()
    if recording():
        say("an episode is recording: waiting until it stops before starting")
        while recording():
            time.sleep(2)
    venv_bin = os.path.join(ROOT, ".venv", "bin")
    env = dict(os.environ, PATH=venv_bin + os.pathsep + os.environ.get("PATH", ""), PYTHONUNBUFFERED="1",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    cmd = ["ionice", "-c3", "nice", "-n", "19", os.path.join(venv_bin, "python"), "-u", "calib.py", "solve", calib,
           "--on-station"] + extra
    say("starting: " + " ".join(cmd[4:]))
    p = subprocess.Popen(cmd, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, env=env, start_new_session=True)
    status(state="running", started=time.time(), solve_pid=p.pid)
    paused, idle_since, paused_at = False, None, 0.0
    while p.poll() is None:
        now = time.time()
        if recording():
            idle_since = None
            if not paused:
                try:
                    os.killpg(p.pid, signal.SIGSTOP)
                except ProcessLookupError:
                    break
                paused, paused_at = True, now
                say("recording started: solve PAUSED")
                status(state="paused", pauses=st["pauses"] + 1)
        elif paused:
            idle_since = idle_since or now
            if now - idle_since >= RESUME_AFTER_IDLE_S:
                try:
                    os.killpg(p.pid, signal.SIGCONT)
                except ProcessLookupError:
                    break
                paused = False
                st["paused_s"] += now - paused_at
                say("recording stopped: solve resumed")
                status(state="running")
        time.sleep(1)
    rc = p.wait()
    say(f"solve finished, return code {rc}")
    status(state="done" if rc == 0 else "failed", rc=rc, finished=time.time())


if __name__ == "__main__":
    main()
