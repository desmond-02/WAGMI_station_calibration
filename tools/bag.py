"""Reading a WAGMI episode: sidecars, lens, tracker poses, fixed transforms, URDF, video.

No ROS needed: mcap + mcap_ros2 decode the CDR messages.
"""
import json
import os
import re
import subprocess
import tempfile

import numpy as np
from mcap.reader import make_reader
from mcap_ros2.decoder import DecoderFactory

from . import board
from .geometry import from_xyz_quat

W, H = 640, 480
CAMERAS = ("center", "left", "right")

# The shipped fleet-default lens (camera_calibration.yaml, pooled 2026-08-04). A recording made
# with it was not made with this camera's own lens, and every extrinsic solved from it is wrong
# by however far the real lens is from the pool.
FLEET_DEFAULT_FX_FY = (267.1531065498009, 266.0654408544166)


def mcap_path(ep):
    files = sorted(f for f in os.listdir(ep) if f.endswith(".mcap"))
    if not files:
        raise SystemExit(f"no .mcap in {ep}")
    return os.path.join(ep, files[0])


def iter_messages(ep, topics):
    with open(mcap_path(ep), "rb") as fh:
        r = make_reader(fh, decoder_factories=[DecoderFactory()])
        for _, ch, _, msg in r.iter_decoded_messages(topics=topics):
            yield ch.topic, msg


def sidecar(ep, name):
    p = os.path.join(ep, name)
    return json.load(open(p)) if os.path.exists(p) else None


def episode_info(ep):
    """What the episode says about itself: build, grippers, cameras, QC."""
    info = {"episode": os.path.basename(ep.rstrip("/"))}
    sl = sidecar(ep, "session_log.json") or {}
    info["code_revision"] = sl.get("code_revision")
    prov = sidecar(ep, "provenance.json")
    info["grippers"] = sorted(set(re.findall(r'"device_id": "([^"]+)"', json.dumps(prov)))) if prov else []
    e = sidecar(ep, "episode.json") or {}
    info["duration_s"] = e.get("duration_sec")
    roles = sidecar(ep, "camera_roles.json")
    if roles:
        info["camera_ports"] = {r["role"]: (r.get("identity") or {}).get("key") for r in roles.get("roles", [])}
    q = sidecar(ep, "episode_qc.json")
    if q:
        info["qc_verdict"] = q.get("verdict")
    return info


def lens(ep, cam):
    """(K, D, where_from) for one camera, as the station recorded it.

    camera_mounts.json first (what the episode declares), else the bag's own camera_info.
    """
    mounts = sidecar(ep, "camera_mounts.json")
    if mounts:
        for c in mounts["cameras"]:
            if c["role"] == cam and c.get("intrinsics"):
                i = c["intrinsics"]
                return (np.array(i["K"], float).reshape(3, 3), np.array(i["D"], float),
                        f"camera_mounts.json (solved_at {i.get('solved_at', '?')})")
    for _, m in iter_messages(ep, [f"/{cam}_camera/camera_info"]):
        return np.array(m.k, float).reshape(3, 3), np.array(m.d, float), "bag camera_info"
    raise SystemExit(f"{ep}: no lens for {cam}")


def is_fleet_default_lens(K):
    return abs(K[0, 0] - FLEET_DEFAULT_FX_FY[0]) < 1e-3 and abs(K[1, 1] - FLEET_DEFAULT_FX_FY[1]) < 1e-3


def tracking(ep):
    """Tracker poses, /tf_static and /robot_description.

    poses: {"left"|"right"|"hmd": array rows [t, x, y, z, qx, qy, qz, qw, tracked]} in tracker_origin.
    static: {child_frame: (parent_frame, 4x4)}.
    """
    d = {k: [] for k in ("left", "right", "hmd")}
    static, urdf = {}, None
    topics = ["/tracker/controller/left/state", "/tracker/controller/right/state", "/tracker/hmd/state",
              "/tf_static", "/robot_description"]
    for topic, m in iter_messages(ep, topics):
        if topic == "/tf_static":
            for t in m.transforms:
                tr, q = t.transform.translation, t.transform.rotation
                static[t.child_frame_id] = (t.header.frame_id, from_xyz_quat([tr.x, tr.y, tr.z], [q.x, q.y, q.z, q.w]))
            continue
        if topic == "/robot_description":
            urdf = m.data
            continue
        k = "hmd" if "hmd" in topic else ("left" if "left" in topic else "right")
        s = m.header.stamp
        ok = getattr(m, "tracked", True) and getattr(m, "valid", True)
        d[k].append([s.sec + s.nanosec * 1e-9, m.position.x, m.position.y, m.position.z,
                     m.rotation.x, m.rotation.y, m.rotation.z, m.rotation.w, float(ok)])
    poses = {k: np.array(v) for k, v in d.items()}
    return poses, static, urdf


def static_chain(static, frame, base):
    """T_base_frame composed from /tf_static."""
    M, f = np.eye(4), frame
    while f != base:
        if f not in static:
            raise KeyError(f"{frame} does not reach {base} in /tf_static (stuck at {f})")
        p, Tpf = static[f]
        M = Tpf @ M
        f = p
    return M


# ── video ─────────────────────────────────────────────────────────────────────

def _has_sps(d):
    return any(m.end() < len(d) and d[m.end()] & 31 == 7 for m in re.finditer(b"\x00\x00\x01", d))


def video_file(ep, cam):
    """Write one camera's H.264 stream to a temp file, from the first keyframe on (ffmpeg drops
    packets before it, so the stamps would otherwise be shifted against the decoded frames).
    Streams packet by packet: a long take is GBs and several cameras are decoded in parallel.
    Returns (stamps_s, path); the caller deletes path."""
    ts = []
    started = False
    f = tempfile.NamedTemporaryFile(suffix=".h264", delete=False)
    try:
        for _, m in iter_messages(ep, [f"/{cam}_camera/image_raw/ffmpeg"]):
            d = bytes(m.data)
            if not started:
                if not _has_sps(d):
                    continue
                started = True
            f.write(d)
            ts.append(m.header.stamp.sec + m.header.stamp.nanosec * 1e-9)
    finally:
        f.close()
    if not ts:
        os.remove(f.name)
        raise SystemExit(f"{ep}: no keyframe in /{cam}_camera")
    return np.array(ts), f.name


def decode(path, pix="gray"):
    """Yield (index, frame) from an H.264 file, frame i belonging to stamp i.

    Plain ffmpeg defaults on purpose: "-vsync passthrough" was tried and hands frames out of
    order on these streams (mean pixel error growing from frame 1, board RMS 0.55 -> 2.7 px).
    The defaults can emit a few more frames than packets over a long take (3 in 28 000 seen);
    still-moment gating absorbs that, and it is what station 2 was solved with."""
    ch = 1 if pix == "gray" else 3
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-f", "h264", "-i", path,
                          "-f", "rawvideo", "-pix_fmt", pix, "-"], stdout=subprocess.PIPE)
    try:
        n = 0
        while True:
            buf = p.stdout.read(W * H * ch)
            if len(buf) < W * H * ch:
                break
            yield n, np.frombuffer(buf, np.uint8).reshape((H, W) if ch == 1 else (H, W, 3))
            n += 1
    finally:
        p.stdout.close()
        p.kill()
        p.wait()


def detect(ep, cam, out_npz, stride=4):
    """Board detections for one camera, cached as npz: t, ids, corners, K, D."""
    if os.path.exists(out_npz):
        return out_npz
    K, D, src = lens(ep, cam)
    ts, path = video_file(ep, cam)
    det = board.make_detector()
    res, n = [], 0
    try:
        for i, img in decode(path, "gray"):
            n = i + 1
            if i % stride:
                continue
            cc, ci, _, _ = det.detectBoard(img)
            if ci is not None and len(ci) >= board.MIN_CORNERS_DETECT:
                res.append((i, ts[i] if i < len(ts) else np.nan, ci.reshape(-1), cc.reshape(-1, 2)))
    finally:
        os.remove(path)
    if abs(n - len(ts)) > 10:
        print(f"  WARNING {cam}: decoded {n} frames for {len(ts)} packets; stamps may be offset")
    tmp = out_npz + ".tmp.npz"
    np.savez(tmp, K=K, D=D, lens_source=src, n_frames=n, n_packets=len(ts),
             idx=np.array([r[0] for r in res]), t=np.array([r[1] for r in res]),
             ids=np.array([r[2] for r in res], dtype=object), corners=np.array([r[3] for r in res], dtype=object))
    os.replace(tmp, out_npz)
    print(f"  {cam}: {n} frames, board in {len(res)} (every {stride}th frame checked); lens from {src}")
    return out_npz


def load_detections(npz):
    return dict(np.load(npz, allow_pickle=True))
