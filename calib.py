#!/usr/bin/env python3
"""WAGMI station camera extrinsics: wrist cameras (hand-eye) and center camera (through a wrist camera,
or by hand-eye on the headset alone with  solve --center handeye).

  calib.py init   stations/station_N --host <tailscale ip>     station.yaml from the station itself
  calib.py new    stations/station_N [--name calib1]           a dated calibration folder to copy episodes into
  calib.py solve  ... --center handeye                          center camera by hand-eye on the headset alone
  calib.py solve  stations/station_N/<calibration>             episodes -> results/ + report.md + preview sheets
  calib.py apply  stations/station_N/<calibration> [--dry-run] [--yes]
                                                               backup, write, restart, verify the live tree
  calib.py check  stations/station_N/<calibration>             test episode -> check.md + confirm sheets
  calib.py solve  ... --center keep                             only the grippers changed: keep the earlier center
  calib.py remote-solve stations/station_N/<calibration> --episode ep_...
                                                               solve ON the station (paused while it records);
                                                               only results/ come back here

Lens (intrinsics) is NOT done here: save it on the station with the lens page first
(eastworlds/wholebody_calibration). solve refuses recordings made with the fleet-default lens.
See README.md for how to record.
"""
import argparse
import datetime
import glob
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tools import bag, center, center_handeye, check, entries, handeye, overlay, remote  # noqa: E402
from tools.geometry import diff, fmt_diff, from_xyz_quat, inv, report  # noqa: E402
from tools.station import GRIPPER_MOUNTS, INTRINSICS, Station  # noqa: E402

LOCAL_WAGMI_XACRO = "/home/robo/CodeSpace/eastworlds/WAGMI/src/tracker_device_description/urdf/tracker_hand.urdf.xacro"
SIDES = ("left", "right")


# ── folders ──────────────────────────────────────────────────────────────────

def station_dir_of(calib_dir):
    return os.path.dirname(os.path.abspath(calib_dir.rstrip("/")))


def load_station(station_dir):
    p = os.path.join(station_dir, "station.yaml")
    if not os.path.exists(p):
        raise SystemExit(f"{p} missing: run  calib.py init {station_dir} --host <ip>")
    return yaml.safe_load(open(p))


def one_episode(calib_dir, kind, required=True):
    eps = sorted(d for d in glob.glob(os.path.join(calib_dir, "episodes", kind, "ep_*")) if os.path.isdir(d))
    if not eps:
        if required:
            raise SystemExit(f"no episode in {calib_dir}/episodes/{kind}/ (copy the ep_... folder there)")
        return None
    if len(eps) > 1:
        print(f"  note: {len(eps)} episodes in episodes/{kind}/, using the newest: {os.path.basename(eps[-1])}")
    return eps[-1]


def dump_json(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=1)


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


# ── init / new ───────────────────────────────────────────────────────────────

def cmd_init(a):
    st = Station(a.host, a.user)
    sid = st.station_id()
    roles = st.camera_roles()
    ver = st.version()
    host_name = st.run("hostname").strip()
    os.makedirs(a.station_dir, exist_ok=True)
    doc = {"station": sid, "host": a.host, "user": a.user, "hostname": host_name,
           "camera_ports": roles, "wagmi_at_init": {"build": ver.get("build"), "git": ver.get("git"),
                                                   "channel": ver.get("channel")},
           "written": now_iso()}
    with open(os.path.join(a.station_dir, "station.yaml"), "w") as f:
        f.write("# Station facts (from the station over ssh). Camera ports: the USB port owns the role.\n")
        yaml.safe_dump(doc, f, sort_keys=False)
    print(yaml.safe_dump(doc, sort_keys=False))


def cmd_new(a):
    name = f"{datetime.date.today().isoformat()}_{a.name}"
    d = os.path.join(a.station_dir, name)
    for k in ("handeye", "center_wrist", "center_handeye", "test"):
        os.makedirs(os.path.join(d, "episodes", k), exist_ok=True)
    print(f"created {d}\n  copy the hand-eye episode into      {d}/episodes/handeye/\n"
          f"  copy the center+wrist episode into  {d}/episodes/center_wrist/\n"
          f"  or the head hand-eye episode into   {d}/episodes/center_handeye/  (solve --center handeye)\n"
          f"  (after apply) the test episode into {d}/episodes/test/")


# ── gripper: this station's own gripper position ─────────────────────────────

GRIPPER_FILE = "gripper.yaml"


def load_own_gripper(calib):
    """{side: {"T": gripper_base -> camera optical 4x4, "source": str}} from <calib>/gripper.yaml, or {}."""
    p = os.path.join(calib, GRIPPER_FILE)
    if not os.path.exists(p):
        return {}
    d = (yaml.safe_load(open(p)) or {}).get("gripper") or {}
    out = {}
    for side, e in d.items():
        t = e["T_gripper_base_optical"]
        out[side] = {"T": from_xyz_quat(t["xyz"], t["quat_xyzw"]), "source": e.get("source", "?")}
    return out


def cmd_gripper(a):
    """Record this station's own gripper (gripper_base -> camera from a fingers + jaw-tip pivot
    measurement, wrist_mount_<side>.json) for solve to use instead of the WAGMI default."""
    calib = os.path.abspath(a.calib_dir)
    doc = {"gripper": {}}
    for side in a.sides.split(","):
        f = os.path.join(a.from_dir, f"wrist_mount_{side}.json")
        w = json.load(open(f))
        T = np.array(w["T_gripper_base_camera_optical"])
        from tools.geometry import quat_of
        doc["gripper"][side] = {
            "T_gripper_base_optical": {"xyz": [round(float(v), 6) for v in T[:3, 3]], "quat_xyzw": [round(v, 6) for v in quat_of(T)]},
            "source": f"fingers + jaw-tip pivot, {os.path.relpath(f, '/home/robo/CodeSpace')}",
            "note": a.note or "",
        }
        print(f"  {side}: gripper_base -> camera {report(T)}  ({f})")
    with open(os.path.join(calib, GRIPPER_FILE), "w") as fh:
        fh.write("# This station's own gripper position, measured (CAD fingers fitted to the real fingers in the\n"
                 "# wrist image + jaw-tip pivot). solve uses it instead of the WAGMI default for these sides.\n")
        yaml.safe_dump(doc, fh, sort_keys=False)
    print(f"wrote {os.path.join(calib, GRIPPER_FILE)}; run solve again")


# ── solve ────────────────────────────────────────────────────────────────────

def _detect_job(args):
    ep, cam, out, stride = args
    return bag.detect(ep, cam, out, stride)


def gripper_defaults(station_cfg, use_local, on_station=False):
    """The controller -> gripper_base (and camera) defaults of the WAGMI build the station runs."""
    if not use_local:
        try:
            st = Station("local" if on_station else station_cfg["host"], station_cfg.get("user", "robo"))
            ver = st.version()
            return entries.xacro_defaults(st.build_xacro()), f"station build {ver.get('build')} (git {ver.get('git', '')[:7]})"
        except (SystemExit, Exception) as e:  # noqa: BLE001 - fall back loudly
            print(f"  WARNING: could not read the station's build ({e}); using the local WAGMI checkout")
    return entries.xacro_defaults(open(LOCAL_WAGMI_XACRO).read()), f"local checkout {LOCAL_WAGMI_XACRO}"


def cmd_solve(a):
    calib = os.path.abspath(a.calib_dir)
    cfg = load_station(station_dir_of(calib))
    ports = cfg["camera_ports"]
    he_ep = one_episode(calib, "handeye")
    # Which center method: "wrist" = center + wrist camera on one board (the original, default when its
    # episode is there), "handeye" = hand-eye on the headset alone, "keep" = the head camera did not change
    # (only the grippers did): take its entry unchanged from an earlier calibration of this station.
    use = a.center
    if use == "keep":
        cw_ep = ch_ep = None     # a center episode in the folder is not used
    else:
        cw_ep = one_episode(calib, "center_wrist", required=False)
        ch_ep = one_episode(calib, "center_handeye", required=False)
    if use == "auto":
        use = "wrist" if cw_ep else "handeye"
    if use == "wrist" and not cw_ep:
        raise SystemExit(f"--center wrist needs an episode in {calib}/episodes/center_wrist/")
    if use == "handeye" and not ch_ep:
        raise SystemExit(f"--center handeye needs an episode in {calib}/episodes/center_handeye/ "
                         "(the head looking at the fixed board from many angles; may be the hand-eye episode itself)")
    work, res = os.path.join(calib, "work"), os.path.join(calib, "results")
    os.makedirs(work, exist_ok=True)
    os.makedirs(res, exist_ok=True)

    print("episodes:")
    infos = {"handeye": bag.episode_info(he_ep)}
    if cw_ep:
        infos["center_wrist"] = bag.episode_info(cw_ep)
    if ch_ep:
        infos["center_handeye"] = bag.episode_info(ch_ep)
    for k, i in infos.items():
        print(f"  {k:14s} {i['episode']}  build {str(i.get('code_revision'))[:7]}  grippers {i['grippers']}  {i.get('duration_s')} s")
    kept = None
    if use == "keep":
        kept = kept_center(calib, a.center_from, ports["center"], he_ep)
        print(f"center camera method: kept unchanged from {kept['calibration']} (solved {kept['solved_at']}, "
              f"{kept['method']}); the head lens in this episode is the same one")
    else:
        print(f"center camera method: {'center + wrist camera' if use == 'wrist' else 'hand-eye on the headset alone'}")
    # Lens: every camera used must carry its own lens, not the fleet default.
    lenses = {}
    lens_jobs = [("handeye", he_ep, SIDES)]
    if cw_ep:
        lens_jobs.append(("center_wrist", cw_ep, ("center",) + SIDES))
    if ch_ep:
        lens_jobs.append(("center_handeye", ch_ep, ("center",)))
    for kind, ep, cams in lens_jobs:
        for cam in cams:
            K, D, src = bag.lens(ep, cam)
            if bag.is_fleet_default_lens(K):
                raise SystemExit(f"{kind}: the {cam} camera was recorded with the FLEET-DEFAULT lens. Save this "
                                 "station's lens with the lens page first, restart WAGMI, then record again.")
            lenses[f"{kind}/{cam}"] = {"fx": float(K[0, 0]), "fy": float(K[1, 1]), "cx": float(K[0, 2]),
                                       "cy": float(K[1, 2]), "D": [float(v) for v in D], "from": src}
    pairs_to_compare = [(f"handeye/{c}", f"center_wrist/{c}") for c in SIDES if cw_ep]
    if cw_ep and ch_ep:
        pairs_to_compare.append(("center_wrist/center", "center_handeye/center"))
    for ka, kb in pairs_to_compare:
        a_, b_ = lenses[ka], lenses[kb]
        if abs(a_["fx"] - b_["fx"]) > 0.01 or abs(a_["cx"] - b_["cx"]) > 0.01:
            print(f"  WARNING: lens differs between {ka} and {kb} (fx {a_['fx']:.2f} vs {b_['fx']:.2f})")

    defaults, defaults_src = gripper_defaults(cfg, a.local_wagmi, getattr(a, "on_station", False))
    print(f"gripper_base default from {defaults_src}")

    print("detecting the board (cached in work/):")
    # Every 4th frame is plenty for hand-eye. The center solve pairs center and wrist frames within
    # 20 ms, and the two cameras are not in step: checking every 2nd wrist frame guarantees a partner
    # within 10 ms for every center frame instead of leaving it to the luck of the phase.
    jobs = [(he_ep, s, os.path.join(work, f"det_handeye_{s}_s4.npz"), 4) for s in SIDES]
    if cw_ep:
        jobs += [(cw_ep, "center", os.path.join(work, "det_center_wrist_center_s4.npz"), 4)] + \
                [(cw_ep, s, os.path.join(work, f"det_center_wrist_{s}_s2.npz"), 2) for s in SIDES]
    if ch_ep:
        jobs += [(ch_ep, "center", os.path.join(work, "det_center_handeye_center_s4.npz"), 4)]
    # 3 at a time: each decodes a full camera stream; 5 at once ran a 19 GB PC out of memory on 2 GB takes
    with ProcessPoolExecutor(max_workers=min(3, os.cpu_count() or 1)) as ex:
        list(ex.map(_detect_job, jobs))

    he_poses, he_static, _ = bag.tracking(he_ep)
    he, X = {}, {}
    for s in SIDES:
        det = bag.load_detections(os.path.join(work, f"det_handeye_{s}_s4.npz"))
        recorded = bag.static_chain(he_static, f"{s}_camera_optical_frame", f"tracker_{s}_controller")
        he[s] = handeye.solve(det, he_poses[s], recorded)
        if "error" in he[s]:
            raise SystemExit(f"{s} hand-eye: {he[s]['error']}")
        X[s] = np.array(he[s]["X"])
        dump_json(os.path.join(res, f"handeye_{s}.json"), he[s])
        print(f"  {s} hand-eye: {he[s]['views_used']} views, controller -> camera {report(X[s])}")

    ce, ch = None, None
    cw_static = ch_static = None
    if cw_ep:
        cw_poses, cw_static, _ = bag.tracking(cw_ep)
        det_c = bag.load_detections(os.path.join(work, "det_center_wrist_center_s4.npz"))
        det_w = {s: bag.load_detections(os.path.join(work, f"det_center_wrist_{s}_s2.npz")) for s in SIDES}
        rec_center = bag.static_chain(cw_static, "center_camera_optical_frame", "tracker_hmd")
        ce = center.solve(det_c, det_w, cw_poses, {s: X[s] for s in SIDES}, rec_center)
        if "error" in ce:
            if use == "wrist":
                raise SystemExit(f"center: {ce['error']}")
            print(f"  center + wrist: {ce['error']} (not used)")
            ce = None
        else:
            dump_json(os.path.join(res, "center.json"), ce)
            for s, v in ce["sides"].items():
                if v.get("T"):
                    print(f"  center via {s}: {v['poses_used']} poses, {report(np.array(v['T']))}")
            print(f"  center + wrist (both): {report(np.array(ce['T']))}")
    if ch_ep:
        ch_poses, ch_static, _ = bag.tracking(ch_ep)
        det_ch = bag.load_detections(os.path.join(work, "det_center_handeye_center_s4.npz"))
        rec_center_ch = bag.static_chain(ch_static, "center_camera_optical_frame", "tracker_hmd")
        ch = center_handeye.solve(det_ch, ch_poses["hmd"], rec_center_ch)
        if "error" in ch:
            if use == "handeye":
                raise SystemExit(f"center hand-eye: {ch['error']}")
            print(f"  center hand-eye: {ch['error']} (not used)")
            ch = None
        else:
            dump_json(os.path.join(res, "center_handeye.json"), ch)
            print(f"  center hand-eye: {ch['views_used']} views, head turned {ch['controller_turn_vs_mean_deg']['median']:.0f} deg "
                  f"(median), tracker_hmd -> center {report(np.array(ch['X']))}")
    if ce and ch:
        print(f"  center: hand-eye vs center + wrist: {fmt_diff(np.array(ce['T']), np.array(ch['X']))}")
    if use == "keep":
        Tc = np.array(kept["T"])
        rec_he = bag.static_chain(he_static, "center_camera_optical_frame", "tracker_hmd")
        if rec_he is not None:
            kept["vs_recorded"] = fmt_diff(Tc, np.array(rec_he))
            print(f"  center kept vs the center this episode carried: {kept['vs_recorded']}")
    else:
        Tc = np.array(ce["T"]) if use == "wrist" else np.array(ch["X"])
    print(f"  center used ({use}): {report(Tc)}")

    solved_at = now_iso()
    own = load_own_gripper(calib)
    gb, T_gb_opt, gb_used = {}, {}, {}
    for s in SIDES:
        if s in own:
            # This station's own gripper: the measured gripper_base -> camera (fingers + pivot) stays,
            # and controller -> gripper_base follows from today's hand-eye, so the camera stays
            # exactly where the hand-eye put it.
            T_gb_opt[s] = own[s]["T"]
            gb[s] = X[s] @ inv(T_gb_opt[s])
            src = f"this station's own ({own[s]['source']})"
        else:
            gb[s] = entries.gripper_base_T(defaults, s)
            T_gb_opt[s] = inv(gb[s]) @ X[s]
            src = f"WAGMI default ({defaults_src})"
        gb_used[s] = dict(entries.gripper_base_record(gb[s]), own=s in own, source=src)
        print(f"  {s} gripper_base: {src}")
    grippers = infos["handeye"]["grippers"]
    ent = {ports[s]: entries.wrist_entry(s, T_gb_opt[s], he[s], infos["handeye"]["episode"], solved_at, grippers,
                                         {"xyz": gb_used[s]["xyz"], "rpy": gb_used[s]["rpy"]})
           for s in SIDES}
    if use == "wrist":
        ent[ports["center"]] = entries.center_entry(Tc, ce, infos["center_wrist"]["episode"], solved_at)
    elif use == "keep":
        ent[ports["center"]] = kept["entry"]     # unchanged, byte for byte: apply then changes 0.0 mm there
    else:
        ent[ports["center"]] = entries.center_handeye_entry(Tc, ch, infos["center_handeye"]["episode"], solved_at)
    with open(os.path.join(res, "camera_extrinsics.yaml"), "w") as f:
        f.write(f"# Station {cfg['station']} camera extrinsics, solved {solved_at} by WAGMI_station_calibration.\n"
                f"# Wrist entries are gripper_base -> camera, valid only with the gripper_base_used each records.\n")
        yaml.safe_dump({"camera_extrinsics": ent}, f, sort_keys=True)
    gm = {s: {"T_controller_gripper_base": {"xyz": gb_used[s]["xyz"], "rpy_radians": gb_used[s]["rpy"]},
              "gripper_base_source": own[s]["source"], "solved_at": solved_at}
          for s in SIDES if s in own}
    gm_path = os.path.join(res, "gripper_mounts.yaml")
    if gm:
        with open(gm_path, "w") as f:
            f.write("# This station's own controller -> gripper_base (merged into ~/.wagmi/gripper_mounts.yaml by apply).\n")
            yaml.safe_dump({"gripper_mounts": gm}, f, sort_keys=True)
    elif os.path.exists(gm_path):
        os.remove(gm_path)
    summary = {"station": cfg["station"], "solved_at": solved_at, "episodes": infos, "lenses": lenses,
               "camera_ports": ports, "gripper_base_used": gb_used, "gripper_base_default_source": defaults_src,
               "gripper_base_default": {s: entries.gripper_base_record(entries.gripper_base_T(defaults, s)) for s in SIDES},
               "X_controller_optical": {s: X[s].tolist() for s in SIDES}, "center_T": Tc.tolist(), "center_method": use,
               "center_kept_from": {k: kept[k] for k in ("calibration", "solved_at", "method", "lens", "vs_recorded") if k in kept} if kept else None,
               "T_gripper_base_optical": {s: T_gb_opt[s].tolist() for s in SIDES},
               "T_controller_gripper_base": {s: gb[s].tolist() for s in SIDES}}
    dump_json(os.path.join(res, "solve.json"), summary)

    if not a.no_preview:
        print("preview sheets:")
        new_mounts = {s: T_gb_opt[s] for s in SIDES}
        overlay.wrist_sheet(he_ep, os.path.join(res, "preview_wrist.jpg"),
                            [("as recorded", {}), ("NEW (this solve)", new_mounts)], title="preview: before applying")
        overrides = {}
        for s in SIDES:
            overrides[f"{s}_gripper_base_joint"] = gb[s]
            xyz, rpy = entries.camera_joint(T_gb_opt[s])
            overrides[f"{s}_camera_joint"] = overlay.joint_override((xyz, rpy))
        # The center sheet is drawn on the center + wrist episode when there is one (the grippers are in
        # the head camera's view there); otherwise on the head hand-eye episode; with a kept center, on the
        # wrist hand-eye episode (the new grippers seen by the unchanged head camera).
        if ce:
            times = sorted(t for v in ce["sides"].values() for t in v.get("times", []))
            sheet_ep = cw_ep
        else:
            times, sheet_ep = [], ch_ep or he_ep
        pick = [times[int(i)] for i in np.linspace(0, len(times) - 1, min(6, len(times)))] if times else None
        overlay.center_sheet(sheet_ep, os.path.join(res, "preview_center.jpg"),
                             [("as recorded", {}, None), ("NEW (this solve)", overrides, Tc)], times=pick,
                             title="preview: before applying")
    write_report(res, cfg, summary, he, ce, ch, use)
    print(f"\nresults in {res}/  (report.md, camera_extrinsics.yaml, preview_*.jpg)")


def kept_center(calib, center_from, center_port, he_ep):
    """The center entry of an earlier calibration of this station, for a solve where only the grippers
    changed. From --center-from, else the newest other calibration folder of the station with results.
    Refuses when that entry belongs to another USB port, or the head lens in this episode differs from
    the lens it was solved with (a center extrinsic is only valid with its own lens)."""
    if center_from:
        cands = [os.path.abspath(center_from)]
    else:
        sdir = station_dir_of(calib)
        cands = sorted((d for d in glob.glob(os.path.join(sdir, "*"))
                        if os.path.isdir(d) and os.path.abspath(d) != calib
                        and os.path.exists(os.path.join(d, "results", "solve.json"))), reverse=True)
        if not cands:
            raise SystemExit(f"--center keep: no earlier calibration with results/solve.json in {sdir} (or give --center-from)")
    prev = cands[0]
    s = json.load(open(os.path.join(prev, "results", "solve.json")))
    ext = (yaml.safe_load(open(os.path.join(prev, "results", "camera_extrinsics.yaml"))) or {}).get("camera_extrinsics", {})
    if s.get("camera_ports", {}).get("center") != center_port or center_port not in ext:
        raise SystemExit(f"--center keep: {os.path.basename(prev)} has no center entry for USB port {center_port} "
                         f"(its center was {s.get('camera_ports', {}).get('center')}): the head camera moved port, calibrate it")
    lens_prev = next((v for k, v in s.get("lenses", {}).items() if k.endswith("/center")), None)
    if lens_prev is None and s.get("center_kept_from"):
        lens_prev = s["center_kept_from"].get("lens")
    K, D, src = bag.lens(he_ep, "center")
    now = {"fx": float(K[0, 0]), "fy": float(K[1, 1]), "cx": float(K[0, 2]), "cy": float(K[1, 2]), "D": [float(v) for v in D]}
    if lens_prev is None:
        raise SystemExit(f"--center keep: {os.path.basename(prev)} does not record the head lens it was solved with")
    worst = max(abs(now[k] - lens_prev[k]) for k in ("fx", "fy", "cx", "cy"))
    worst_d = max(abs(x - y) for x, y in zip(now["D"], lens_prev["D"]))
    if worst > 0.01 or worst_d > 1e-6:
        raise SystemExit(f"--center keep: the head lens changed since {os.path.basename(prev)} (fx {lens_prev['fx']:.2f} -> "
                         f"{now['fx']:.2f}, cx {lens_prev['cx']:.2f} -> {now['cx']:.2f}): the center must be solved again "
                         "with the new lens (record a head hand-eye episode)")
    return {"calibration": os.path.basename(prev), "solved_at": s.get("solved_at"),
            "method": (s.get("center_kept_from") or {}).get("method") or s.get("center_method"),
            "T": s["center_T"], "entry": ext[center_port], "lens": dict(now, **{"from": src})}


def write_report(res, cfg, s, he, ce, ch, use):
    L = [f"# Station {cfg['station']} camera extrinsics", "", f"Solved {s['solved_at']}.", "",
         "## Episodes", "", "| | episode | WAGMI | grippers | length |", "|---|---|---|---|---|"]
    for k, i in s["episodes"].items():
        L.append(f"| {k} | {i['episode']} | {str(i.get('code_revision'))[:7]} | {', '.join(i['grippers'])} | {i.get('duration_s')} s |")
    L += ["", "Lens per camera (as recorded):", ""]
    for k, v in s["lenses"].items():
        L.append(f"- {k}: fx {v['fx']:.2f} fy {v['fy']:.2f} cx {v['cx']:.2f} cy {v['cy']:.2f} ({v['from']})")
    L += ["", "## Gripper position (controller -> gripper_base)", "",
          "| | used | vs WAGMI default | jaw tip moves |", "|---|---|---|---|"]
    tip = np.array([0.0878, 0.0, -0.0004, 1.0])   # closed jaw tip in gripper_base (CAD)
    from tools.geometry import from_xyz_rpy
    for side in SIDES:
        u, d = s["gripper_base_used"][side], s["gripper_base_default"][side]
        Tu, Td = from_xyz_rpy(u["xyz"], u["rpy"]), from_xyz_rpy(d["xyz"], d["rpy"])
        L.append(f"| {side} | {'**own**' if u['own'] else 'default'}: {u['source']} | {fmt_diff(Td, Tu)} | "
                 f"{np.linalg.norm((Tu @ tip - Td @ tip)[:3]) * 1000:.1f} mm |")
    L += ["", "## Wrist cameras (hand-eye)", "",
          "| | left | right |", "|---|---|---|"]

    def row(name, f):
        L.append(f"| {name} | {f(he['left'])} | {f(he['right'])} |")
    row("still views used", lambda r: f"{r['views_used']} (of {r['still_views']} still frames)")
    row("board reprojection median / max", lambda r: f"{r['reproj_median_px']:.2f} / {r['reproj_max_px']:.2f} px")
    row("controller turned vs mean, median / max", lambda r: f"{r['controller_turn_vs_mean_deg']['median']:.0f} / {r['controller_turn_vs_mean_deg']['max']:.0f} deg")
    row("5 methods vs PARK, worst", lambda r: "%.1f mm / %.2f deg" % (max(v["mm"] for v in r["methods_vs_park"].values()),
                                                                     max(v["deg"] for v in r["methods_vs_park"].values())))
    row("board stays put in the world (median / max)", lambda r: f"{r['board_scatter_park']['median_mm']:.1f} / {r['board_scatter_park']['max_mm']:.1f} mm")
    row("... with the numbers the episode carried", lambda r: f"{r['board_scatter_recorded']['median_mm']:.1f} / {r['board_scatter_recorded']['max_mm']:.1f} mm")
    row("leave-one-out shift, max", lambda r: f"{r['leave_one_out']['max_mm']:.1f} mm / {r['leave_one_out']['max_deg']:.2f} deg")
    row("vs the numbers the episode carried", lambda r: f"{r['park_vs_recorded']['mm']:.1f} mm / {r['park_vs_recorded']['deg']:.2f} deg")
    L += ["", "Controller -> camera optical (the measurement):", ""]
    for side in SIDES:
        L.append(f"- {side}: {report(np.array(s['X_controller_optical'][side]))}")
    L += ["", "Gripper_base -> camera optical (what goes on the station):", ""]
    for side in SIDES:
        T = np.array(s["T_gripper_base_optical"][side])
        xyz, rpy = entries.camera_joint(T)
        L.append(f"- {side}: {report(T)}; URDF camera_joint xyz {np.round(xyz, 6).tolist()} rpy {np.round(rpy, 6).tolist()}")
    used_label = {"wrist": "center + wrist on one board", "keep": "kept unchanged"}.get(use, "hand-eye on the headset alone")
    L += ["", f"## Center camera (used: {used_label})"]
    if use == "keep":
        k = s["center_kept_from"]
        L += ["", f"Only the grippers changed, so the head camera's entry is taken **unchanged** from `{k['calibration']}` "
                  f"(solved {k['solved_at']}, {k['method']}). Checked: same USB port, same head lens in this episode "
                  f"(fx {k['lens']['fx']:.2f} cx {k['lens']['cx']:.2f} cy {k['lens']['cy']:.2f}).", "",
              f"tracker_hmd -> center: **{report(np.array(s['center_T']))}**"]
        if k.get("vs_recorded"):
            L += ["", f"Vs the center this episode carried (what the station runs now): {k['vs_recorded']}."]
    if ce:
        L += ["", "### Center + wrist on one board", "", "| | poses | tracker_hmd -> center | scatter median / max |", "|---|---|---|---|"]
        for side, v in ce["sides"].items():
            if v.get("T"):
                L.append(f"| via {side} | {v['poses_used']} | {report(np.array(v['T']))} | {v['scatter']['median_mm']:.1f} / {v['scatter']['max_mm']:.1f} mm, {v['scatter']['median_deg']:.2f} deg |")
        L.append(f"| **both** | {ce['poses_used']} | **{report(np.array(ce['T']))}** | |")
        sides = [np.array(v["T"]) for v in ce["sides"].values() if v.get("T")]
        if len(sides) == 2:
            L += ["", f"Left vs right estimate: {fmt_diff(sides[0], sides[1])}."]
    if ch:
        L += ["", "### Hand-eye on the headset alone", "", "| | center |", "|---|---|",
              f"| still views used | {ch['views_used']} (of {ch['still_views']} still frames) |",
              f"| board reprojection median / max | {ch['reproj_median_px']:.2f} / {ch['reproj_max_px']:.2f} px |",
              f"| head turned vs mean, median / max | {ch['controller_turn_vs_mean_deg']['median']:.0f} / {ch['controller_turn_vs_mean_deg']['max']:.0f} deg |",
              "| 5 methods vs PARK, worst | %.1f mm / %.2f deg |" % (max(v["mm"] for v in ch["methods_vs_park"].values()),
                                                                 max(v["deg"] for v in ch["methods_vs_park"].values())),
              f"| board stays put in the world (median / max) | {ch['board_scatter_park']['median_mm']:.1f} / {ch['board_scatter_park']['max_mm']:.1f} mm |",
              f"| ... with the numbers the episode carried | {ch['board_scatter_recorded']['median_mm']:.1f} / {ch['board_scatter_recorded']['max_mm']:.1f} mm |",
              f"| leave-one-out shift, max | {ch['leave_one_out']['max_mm']:.1f} mm / {ch['leave_one_out']['max_deg']:.2f} deg |",
              "", f"tracker_hmd -> center: **{report(np.array(ch['X']))}**"]
        L += ["", "Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more",
              "than a few mm, the head did not turn enough."]
    if ce and ch:
        L += ["", f"Hand-eye vs center + wrist: {fmt_diff(np.array(ce['T']), np.array(ch['X']))}."]
    Tc = np.array(s["center_T"])
    rec = np.array(ce["recorded"]) if use == "wrist" else None
    if rec is not None:
        L += [f"Vs the center numbers the episode carried: {fmt_diff(Tc, rec)}."]
    elif ch and "park_vs_recorded" in ch:
        L += [f"Vs the center numbers the episode carried: {ch['park_vs_recorded']['mm']:.1f} mm / {ch['park_vs_recorded']['deg']:.2f} deg."]
    L += ["",
          "## Sheets", "", "- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)",
          "- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)", "",
          "Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).", ""]
    open(os.path.join(res, "report.md"), "w").write("\n".join(L))


# ── apply ────────────────────────────────────────────────────────────────────

def merged_text(current_text, new_entries, note):
    cur = yaml.safe_load(current_text) if current_text.strip() else None
    cur = cur if isinstance(cur, dict) and isinstance(cur.get("camera_extrinsics"), dict) else {"camera_extrinsics": {}}
    header = current_text.split("camera_extrinsics:")[0] if current_text.strip() else \
        "# body_frame -> camera_optical_frame per camera USB port. Valid only while the mounts stay rigid.\n"
    header = "".join(l for l in header.splitlines(True) if l.startswith("#"))
    cur["camera_extrinsics"].update(new_entries)
    return header + note + yaml.safe_dump(cur, sort_keys=True), cur["camera_extrinsics"]


def merged_gripper_text(current_text, own, note):
    """~/.wagmi/gripper_mounts.yaml with T_controller_gripper_base set for the sides this calibration
    gives and REMOVED for the others (their wrist entries were split against the WAGMI default).
    Everything else (T_hand_root_controller, ...) is kept.

    The section WAGMI reads is `mounts:` (eastworlds_core.station.config.load_mounts); anything
    under another top-level key is invisible to it. An earlier version of this tool wrote
    `gripper_mounts:` -- merged in here and dropped, so a re-apply repairs such a file."""
    cur = yaml.safe_load(current_text) if current_text.strip() else None
    cur = cur if isinstance(cur, dict) else {}
    gm = dict(cur.get("mounts") or {}) if isinstance(cur.get("mounts"), dict) else {}
    legacy = cur.pop("gripper_mounts", None)
    if isinstance(legacy, dict):
        for side, e in legacy.items():
            if isinstance(e, dict):
                gm.setdefault(side, {}).update({k: v for k, v in e.items() if k not in gm.get(side, {})})
    for side in SIDES:
        e = gm.get(side) if isinstance(gm.get(side), dict) else {}
        for k in ("T_controller_gripper_base", "gripper_base_source", "solved_at"):
            e.pop(k, None)
        if side in own:
            e.update(own[side])
        if e:
            gm[side] = e
        else:
            gm.pop(side, None)
    cur["mounts"] = gm
    header = "".join(l for l in current_text.splitlines(True) if l.startswith("#") and "WAGMI_station_calibration" not in l) \
        if current_text.strip() else "# Per-side gripper mounts on this station (WAGMI bringup reads the mounts: section).\n"
    return header + note + yaml.safe_dump(cur, sort_keys=True), bool(gm)


def cmd_apply(a):
    calib = os.path.abspath(a.calib_dir)
    sdir = station_dir_of(calib)
    cfg = load_station(sdir)
    res = os.path.join(calib, "results")
    s = json.load(open(os.path.join(res, "solve.json")))
    new = yaml.safe_load(open(os.path.join(res, "camera_extrinsics.yaml")))["camera_extrinsics"]
    gm_path = os.path.join(res, "gripper_mounts.yaml")
    own = (yaml.safe_load(open(gm_path)) or {}).get("gripper_mounts", {}) if os.path.exists(gm_path) else {}
    st = Station(cfg["host"], cfg.get("user", "robo"))

    print("checking the station:")
    sid = st.station_id()
    if str(int(sid)) != str(int(cfg["station"])):
        raise SystemExit(f"station_id on {cfg['host']} is {sid}, this folder is station {cfg['station']}")
    ver = st.version()
    print(f"  station {sid}, WAGMI {ver.get('build')} (git {ver.get('git', '')[:7]}, {ver.get('channel')})")
    if not st.supports_wrist_mounts():
        raise SystemExit("this WAGMI build cannot take a measured wrist camera (needs 9da0bf4 or later): "
                         "a wrist entry would give the camera two parents. Update the station first.")
    if own and not st.supports_station_gripper_base():
        raise SystemExit(f"this calibration gives the station its own gripper ({', '.join(own)}), but this WAGMI "
                         "build cannot take one (needs faf3fbc or later). Update the station first.")
    live = entries.xacro_defaults(st.build_xacro())
    for side in SIDES:
        if side in own:
            continue
        used = s["gripper_base_used"][side]
        if not (np.allclose(live[side]["gripper_xyz"], used["xyz"], atol=2e-6) and
                np.allclose(live[side]["gripper_rpy"], used["rpy"], atol=2e-6)):
            raise SystemExit(f"the station build's {side} gripper_base default {live[side]['gripper_xyz']} / "
                             f"{live[side]['gripper_rpy']} is not the one this side was split against "
                             f"{used['xyz']} / {used['rpy']}: run solve again against this build")
    roles = st.camera_roles()
    for port, e in new.items():
        role = e["role_at_capture"]
        if roles.get(role) != port:
            raise SystemExit(f"{role} camera is on port {roles.get(role)} on the station, the entry is for {port}: "
                             "a camera was moved or re-roled; record again")
    print("  build, gripper default and camera ports match")

    current = st.read_extrinsics()
    cur_entries = (yaml.safe_load(current) or {}).get("camera_extrinsics", {}) if current.strip() else {}
    cur_gm_text = st.read_file(GRIPPER_MOUNTS)
    _g = (yaml.safe_load(cur_gm_text) or {}) if cur_gm_text.strip() else {}
    cur_gm = {**(_g.get("gripper_mounts") or {}), **(_g.get("mounts") or {})} if isinstance(_g, dict) else {}
    print("change:")
    for port, e in sorted(new.items()):
        Tn = from_xyz_quat(e["T_body_cam"]["xyz"], e["T_body_cam"]["quat_xyzw"])
        old = cur_entries.get(port)
        if old:
            To = from_xyz_quat(old["T_body_cam"]["xyz"], old["T_body_cam"]["quat_xyzw"])
            print(f"  {e['role_at_capture']:6s} camera {port}: {fmt_diff(To, Tn)} from the current entry")
        else:
            print(f"  {e['role_at_capture']:6s} camera {port}: NEW entry (was the fleet default)")
    from tools.geometry import from_xyz_rpy
    for side in SIDES:
        had = (cur_gm.get(side) or {}).get("T_controller_gripper_base")
        if side in own:
            t = own[side]["T_controller_gripper_base"]
            ref = from_xyz_rpy(had["xyz"], had["rpy_radians"]) if had else from_xyz_rpy(live[side]["gripper_xyz"], live[side]["gripper_rpy"])
            print(f"  {side:6s} gripper: OWN, {fmt_diff(ref, from_xyz_rpy(t['xyz'], t['rpy_radians']))} from "
                  f"{'the current own entry' if had else 'the WAGMI default'}")
        elif had:
            print(f"  {side:6s} gripper: back to the WAGMI default (own entry removed)")
    kept = sorted(set(cur_entries) - set(new))
    if kept:
        print(f"  other camera entries kept as they are: {kept}")
    if a.dry_run:
        print("dry run: nothing written")
        return
    if st.recording_now():
        raise SystemExit("the station wrote a recording in the last 2 minutes: wait until it is idle")
    if not a.yes and input("write this to the station and restart WAGMI? [y/N] ").strip().lower() != "y":
        print("not applied")
        return
    note = f"# {now_iso()}: from {os.path.relpath(calib, sdir)} (WAGMI_station_calibration)\n"
    text, _ = merged_text(current, new, note)
    applied = os.path.join(res, "applied")
    os.makedirs(applied, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    open(os.path.join(applied, f"{stamp}_camera_extrinsics_before.yaml"), "w").write(current)
    open(os.path.join(applied, f"{stamp}_camera_extrinsics_after.yaml"), "w").write(text)
    # Record the lens the station has now (read only, never written here): the extrinsics are only
    # right with this lens. Kept next to camera_extrinsics.yaml so the record is complete.
    lens_text = st.read_file(INTRINSICS)
    if lens_text.strip():
        head = (f"# Record: the station's {INTRINSICS.replace('/home/robo', '~')}, copied from {cfg['host']} at "
                f"{now_iso()} by apply.\n# The station file is the original.\n\n")
        open(os.path.join(res, "camera_intrinsics.yaml"), "w").write(head + lens_text)
        open(os.path.join(applied, f"{stamp}_camera_intrinsics.yaml"), "w").write(lens_text)
    else:
        print("  WARNING: no ~/.wagmi/camera_intrinsics.yaml on the station (fleet-default lens?)")
    backups = [st.write_extrinsics(text)]
    if own or any((cur_gm.get(sd) or {}).get("T_controller_gripper_base") for sd in SIDES):
        gtext, _ = merged_gripper_text(cur_gm_text, own, note)
        open(os.path.join(applied, f"{stamp}_gripper_mounts_before.yaml"), "w").write(cur_gm_text)
        open(os.path.join(applied, f"{stamp}_gripper_mounts_after.yaml"), "w").write(gtext)
        backups.append(st.write_file(GRIPPER_MOUNTS, gtext))
    backups = [b for b in backups if b]
    print(f"written (backups on the station: {', '.join('~/.wagmi/' + b for b in backups) or 'none, no earlier file'});"
          " restarting WAGMI ...")
    for line in st.restart_and_wait():
        print("  " + line.split("] ", 1)[-1])
    tf = st.live_tf()
    rows = [("one parent per frame", not tf["double_parents"], str(tf["double_parents"] or "none"))]
    for side in SIDES:
        mm, deg = diff(np.array(tf[side]), np.array(s["X_controller_optical"][side]))
        rows.append((f"{side} controller -> camera vs hand-eye", mm < 0.1 and deg < 0.05, f"{mm:.2f} mm / {deg:.2f} deg"))
        mm, deg = diff(np.array(tf[f"{side}_gripper_base"]), np.array(s["T_controller_gripper_base"][side]))
        rows.append((f"{side} controller -> gripper_base vs solved", mm < 0.1 and deg < 0.05, f"{mm:.2f} mm / {deg:.2f} deg"))
    mm, deg = diff(np.array(tf["center"]), np.array(s["center_T"]))
    rows.append(("center tracker_hmd -> camera vs solved", mm < 0.1 and deg < 0.05, f"{mm:.2f} mm / {deg:.2f} deg"))
    print("live check:")
    for what, ok, detail in rows:
        print(f"  {'OK      ' if ok else 'MISMATCH'} {what}: {detail}")
    dump_json(os.path.join(applied, f"{stamp}_live_check.json"), {"rows": rows, "build": ver, "backups": backups})
    with open(os.path.join(sdir, "applied.log"), "a") as f:
        f.write(f"{now_iso()}  {os.path.basename(calib)}  WAGMI {ver.get('build')} ({ver.get('git', '')[:7]})  "
                f"station backups {', '.join(backups) or 'none'}  live check {'OK' if all(r[1] for r in rows) else 'MISMATCH'}\n")
    print(f"next: let the station record an episode, then  calib.py check {a.calib_dir} --fetch-latest")


# ── check ────────────────────────────────────────────────────────────────────

def fetch_latest_episode(calib):
    """Copy the station's newest finished episode into episodes/test/ (any ordinary take recorded
    after apply will do). Refuses one recorded before the last apply."""
    import subprocess
    sdir = station_dir_of(calib)
    cfg = load_station(sdir)
    st = Station(cfg["host"], cfg.get("user", "robo"))
    names = [n for n in st.run("ls -1d ~/recordings/ep_* 2>/dev/null | xargs -n1 basename", check=False).split() if n]
    done = [n for n in names if st.run(f"test -f ~/recordings/{n}/episode.json && echo y", check=False).strip() == "y"]
    if not done:
        raise SystemExit("no finished episode on the station yet (or it was already uploaded and removed)")
    latest = sorted(done, key=lambda n: n.split("_", 2)[-1])[-1]
    log = os.path.join(sdir, "applied.log")
    last_apply = open(log).read().strip().splitlines()[-1].split()[0] if os.path.exists(log) else ""
    stamp = datetime.datetime.strptime(latest.split("_", 2)[-1], "%Y%m%d_%H%M%S")
    if last_apply and stamp.isoformat() < last_apply[:19]:
        raise SystemExit(f"the newest episode {latest} was recorded before the last apply ({last_apply}): "
                         "let the station record one more")
    dest = os.path.join(calib, "episodes", "test")
    os.makedirs(dest, exist_ok=True)
    print(f"fetching {latest} from station {cfg['station']} ...")
    subprocess.run(["rsync", "-a", "--partial", f"{cfg.get('user', 'robo')}@{cfg['host']}:recordings/{latest}", dest + "/"],
                   check=True)
    return os.path.join(dest, latest)


def cmd_check(a):
    calib = os.path.abspath(a.calib_dir)
    res = os.path.join(calib, "results")
    s = json.load(open(os.path.join(res, "solve.json")))
    ent = yaml.safe_load(open(os.path.join(res, "camera_extrinsics.yaml")))["camera_extrinsics"]
    if a.fetch_latest:
        ep = fetch_latest_episode(calib)
    else:
        ep = a.episode or one_episode(calib, "test")
    rows, info = check.run(ep, ent, s["X_controller_optical"], s["center_T"], s.get("T_controller_gripper_base"))
    L = [f"# Check of {info['episode']}", "",
         f"WAGMI {str(info.get('code_revision'))[:7]}, grippers {', '.join(info['grippers'])}, {info.get('duration_s')} s.", "",
         "| check | result | detail |", "|---|---|---|"]
    L += [f"| {w} | {r} | {d} |" for w, r, d in rows]
    if info.get("qc_findings"):
        L += ["", "QC findings:", ""] + [f"- {f}" for f in info["qc_findings"]]
    L += ["", "Sheets: confirm_wrist.jpg, confirm_center.jpg (as recorded).", ""]
    open(os.path.join(res, "check.md"), "w").write("\n".join(L))
    for w, r, d in rows:
        print(f"  {r:8s} {w}: {d}")
    if not a.no_sheets:
        overlay.wrist_sheet(ep, os.path.join(res, "confirm_wrist.jpg"), [("as recorded", {})], title="confirm: after applying")
        overlay.center_sheet(ep, os.path.join(res, "confirm_center.jpg"), [("as recorded", {}, None)], title="confirm: after applying")
    print(f"\n{res}/check.md, confirm_wrist.jpg, confirm_center.jpg")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("init")
    q.add_argument("station_dir")
    q.add_argument("--host", required=True)
    q.add_argument("--user", default="robo")
    q = sub.add_parser("new")
    q.add_argument("station_dir")
    q.add_argument("--name", default="calib1")
    q = sub.add_parser("gripper", help="use this station's own measured gripper (fingers + pivot) for some sides")
    q.add_argument("calib_dir")
    q.add_argument("--from", dest="from_dir", required=True, help="folder with wrist_mount_<side>.json")
    q.add_argument("--sides", default="left,right")
    q.add_argument("--note", default="")
    q = sub.add_parser("solve")
    q.add_argument("calib_dir")
    q.add_argument("--local-wagmi", action="store_true", help="take the gripper default from the local WAGMI checkout")
    q.add_argument("--center", choices=("auto", "wrist", "handeye", "keep"), default="auto",
                   help="center camera method: wrist = center + wrist camera on one board (episodes/center_wrist), "
                        "handeye = hand-eye on the headset alone (episodes/center_handeye); auto (default) = wrist "
                        "when its episode is there, else handeye. With both episodes, both are solved and compared. "
                        "keep = only the grippers changed: the center entry of an earlier calibration of this station, "
                        "unchanged (refused if the head lens or its USB port changed since)")
    q.add_argument("--center-from", help="with --center keep: the calibration folder to keep the center from "
                                         "(default: the newest other one of this station with results)")
    q.add_argument("--on-station", action="store_true", help="this process runs on the station itself (remote-solve)")
    q.add_argument("--no-preview", action="store_true")
    q = sub.add_parser("remote-solve", help="solve ON the station from its own recordings; only results/ come back")
    q.add_argument("calib_dir")
    q.add_argument("--episode", required=True, help="the hand-eye episode, by name, in the station's ~/recordings")
    q.add_argument("--center", choices=("keep", "handeye"), default="keep",
                   help="keep (default): the center of an earlier calibration; handeye: solve it from --center-episode")
    q.add_argument("--center-from", help="with --center keep: the local calibration folder to keep the center from")
    q.add_argument("--center-episode", help="with --center handeye: the head hand-eye episode in ~/recordings")
    q.add_argument("--no-preview", action="store_true")
    q = sub.add_parser("apply")
    q.add_argument("calib_dir")
    q.add_argument("--dry-run", action="store_true")
    q.add_argument("--yes", action="store_true", help="do not ask before writing")
    q = sub.add_parser("check")
    q.add_argument("calib_dir")
    q.add_argument("--episode")
    q.add_argument("--fetch-latest", action="store_true", help="copy the station's newest episode into episodes/test/ first")
    q.add_argument("--no-sheets", action="store_true")
    a = p.parse_args()
    {"init": cmd_init, "new": cmd_new, "gripper": cmd_gripper, "solve": cmd_solve, "apply": cmd_apply,
     "check": cmd_check, "remote-solve": remote.cmd_remote_solve}[a.cmd](a)


if __name__ == "__main__":
    main()
