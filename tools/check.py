"""Check a test episode recorded after applying: did the station record exactly what was solved?

1. camera_mounts.json: per camera port, method + transform equal to the applied entry.
2. The bag's /tf_static: gripper_base -> camera equals camera_mounts.json, and
   controller -> camera (through the recorded URDF) equals the hand-eye result.
3. One parent per frame in /tf_static and /tf, no frame on both.
4. QC verdict and findings, build, grippers.
"""
import numpy as np

from . import bag
from .geometry import diff, from_xyz_quat


def bag_parents(ep):
    static, dyn = {}, {}
    for topic, m in bag.iter_messages(ep, ["/tf_static", "/tf"]):
        d = static if topic == "/tf_static" else dyn
        for t in m.transforms:
            d.setdefault(t.child_frame_id, set()).add(t.header.frame_id)
    return {"static_double": {k: sorted(v) for k, v in static.items() if len(v) > 1},
            "tf_double": {k: sorted(v) for k, v in dyn.items() if len(v) > 1},
            "static_and_tf": sorted(set(static) & set(dyn))}


def run(ep, entries, X_by_side, center_T, gripper_base_by_side=None):
    """entries: {port: entry} as applied. X_by_side: {side: controller -> optical}. Returns (rows, info)."""
    rows = []

    def add(what, ok, detail):
        rows.append((what, "OK" if ok else "MISMATCH", detail))

    info = bag.episode_info(ep)
    mounts = bag.sidecar(ep, "camera_mounts.json")
    _, static, _ = bag.tracking(ep)
    if not mounts:
        add("camera_mounts.json", False, "missing")
    else:
        by_port = {c["identity"]["key"]: c for c in mounts["cameras"]}
        for port, e in sorted(entries.items()):
            c = by_port.get(port)
            if c is None:
                add(f"{port}", False, "camera not in camera_mounts.json")
                continue
            m = c.get("mount") or {}
            Te = from_xyz_quat(e["T_body_cam"]["xyz"], e["T_body_cam"]["quat_xyzw"])
            Tm = from_xyz_quat(m["transform"]["xyz"], m["transform"]["quat_xyzw"])
            mm, deg = diff(Te, Tm)
            add(f"{c['role']} camera_mounts.json", m.get("method") == e["method"] and m.get("parent_link") == e["body_frame"]
                and mm < 0.01 and deg < 0.01,
                f"method {m.get('method')}, parent {m.get('parent_link')}, vs applied {mm:.3f} mm / {deg:.3f} deg")
            Ts = bag.static_chain(static, c["optical_frame"], e["body_frame"])
            mm, deg = diff(Ts, Tm)
            add(f"{c['role']} bag /tf_static vs camera_mounts.json", mm < 0.01 and deg < 0.01, f"{mm:.3f} mm / {deg:.3f} deg")
    for side, X in X_by_side.items():
        C = bag.static_chain(static, f"{side}_camera_optical_frame", f"tracker_{side}_controller")
        mm, deg = diff(C, np.array(X))
        add(f"{side} controller -> camera (bag) vs hand-eye", mm < 0.1 and deg < 0.05, f"{mm:.2f} mm / {deg:.2f} deg")
    for side, G in (gripper_base_by_side or {}).items():
        C = bag.static_chain(static, f"{side}_gripper_base", f"tracker_{side}_controller")
        mm, deg = diff(C, np.array(G))
        add(f"{side} controller -> gripper_base (bag) vs solved", mm < 0.1 and deg < 0.05, f"{mm:.2f} mm / {deg:.2f} deg")
    if center_T is not None:
        C = bag.static_chain(static, "center_camera_optical_frame", "tracker_hmd")
        mm, deg = diff(C, np.array(center_T))
        add("center tracker_hmd -> camera (bag) vs solved", mm < 0.1 and deg < 0.05, f"{mm:.2f} mm / {deg:.2f} deg")
    p = bag_parents(ep)
    add("one parent per frame", not (p["static_double"] or p["tf_double"] or p["static_and_tf"]),
        f"static {p['static_double'] or 'none'}, tf {p['tf_double'] or 'none'}, both {p['static_and_tf'] or 'none'}")
    q = bag.sidecar(ep, "episode_qc.json")
    if q:
        add("QC verdict", q.get("verdict") == "pass", q.get("verdict"))
        info["qc_findings"] = [f"{f.get('severity')} {f.get('check')}: {str(f.get('detail'))[:160]}" for f in q.get("findings", [])]
    return rows, info
