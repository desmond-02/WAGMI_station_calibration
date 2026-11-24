"""Overlay sheets: the gripper model drawn into the camera images.

wrist sheet  - the gripper CAD (fingers at the recorded angle) in each wrist camera, through
               gripper_base -> camera. No tracking involved: if the green sits on the real
               fingers, the camera mount relative to the gripper is right.
center sheet - both grippers drawn into the head camera through tracker_hmd -> center camera
               and controller -> gripper_base, with the live tracker poses.

Each sheet can show several variants of the same frames (e.g. as recorded vs new numbers), one
row per variant, so a change is judged on identical images. One jpg per sheet.
"""
import os
import struct
import xml.etree.ElementTree as ET

import cv2
import numpy as np

from . import bag
from .geometry import from_xyz_rpy, inv, make_T

MESH_DIR = os.path.join(os.path.dirname(__file__), "meshes")
LIGHT = np.array([0.3, -0.5, -0.8]) / np.linalg.norm([0.3, -0.5, -0.8])
GREEN, ORANGE, MAGENTA, WHITE, YELLOW = (60, 230, 60), (0, 140, 255), (255, 0, 255), (255, 255, 255), (0, 255, 255)


# ── URDF: visuals + forward kinematics ───────────────────────────────────────

def _stl(path):
    b = open(path, "rb").read()
    n = struct.unpack("<I", b[80:84])[0]
    a = np.frombuffer(b[84:84 + n * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return a["v"].astype(float)


def _box(size):
    h = np.array(size) / 2
    v = np.array([[sx, sy, sz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]) * h
    f = [(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1),
         (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]
    return v[np.array(f)]


def _origin(el):
    o = el.find("origin") if el is not None else None
    if o is None:
        return np.eye(4)
    return from_xyz_rpy([float(v) for v in o.get("xyz", "0 0 0").split()],
                        [float(v) for v in o.get("rpy", "0 0 0").split()])


class Urdf:
    def __init__(self, xml, overrides=None):
        """overrides: {joint_name: 4x4 origin} replacing that joint's recorded origin."""
        root = ET.fromstring(xml)
        overrides = overrides or {}
        self.visuals = {}
        for link in root.findall("link"):
            for vis in link.findall("visual"):
                g = vis.find("geometry")
                if g.find("box") is not None:
                    tris = _box([float(v) for v in g.find("box").get("size").split()])
                elif g.find("mesh") is not None:
                    m = g.find("mesh")
                    tris = _stl(os.path.join(MESH_DIR, os.path.basename(m.get("filename"))))
                    if m.get("scale"):
                        tris = tris * np.array([float(v) for v in m.get("scale").split()])
                else:
                    continue
                self.visuals.setdefault(link.get("name"), []).append((_origin(vis), tris))
        self.children = {}
        for j in root.findall("joint"):
            name = j.get("name")
            mim = j.find("mimic")
            ax = j.find("axis")
            self.children.setdefault(j.find("parent").get("link"), []).append({
                "name": name, "type": j.get("type"), "child": j.find("child").get("link"),
                "origin": overrides.get(name, _origin(j)),
                "axis": np.array([float(v) for v in ax.get("xyz").split()]) if ax is not None else None,
                "mimic": (mim.get("joint"), float(mim.get("multiplier", 1)), float(mim.get("offset", 0))) if mim is not None else None})

    def fk(self, link, T_link, q, out=None):
        out = {} if out is None else out
        out[link] = T_link
        for j in self.children.get(link, []):
            if j["type"] == "floating":
                continue
            M = T_link @ j["origin"]
            if j["type"] in ("revolute", "continuous"):
                a = (j["mimic"][1] * q.get(j["mimic"][0], 0.0) + j["mimic"][2]) if j["mimic"] else q.get(j["name"], 0.0)
                R, _ = cv2.Rodrigues(j["axis"] / np.linalg.norm(j["axis"]) * a)
                M = M @ make_T(R)
            self.fk(j["child"], M, q, out)
        return out

    def triangles(self, links):
        parts = [(np.concatenate([tr, np.ones(tr.shape[:2] + (1,))], 2) @ (links[l] @ Tv).T)[:, :, :3]
                 for l in links for Tv, tr in self.visuals.get(l, [])]
        return np.concatenate(parts) if parts else np.zeros((0, 3, 3))


def joint_override(xyz_rpy):
    xyz, rpy = xyz_rpy
    return from_xyz_rpy(xyz, rpy)


# ── drawing ──────────────────────────────────────────────────────────────────

def _project(P, K, D):
    uv, _ = cv2.fisheye.projectPoints(P.reshape(-1, 1, 3).astype(np.float64), np.zeros(3), np.zeros(3), K, D)
    return uv.reshape(-1, 2)


def _fill(img, tris, color, K, D, alpha, outline):
    tris = tris[(tris[:, :, 2] > 0.01).all(1)]
    if not len(tris):
        return img
    ov = img.copy()
    uv = _project(tris.reshape(-1, 3), K, D).reshape(-1, 3, 2)
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
    shade = 0.35 + 0.65 * np.abs(n @ LIGHT)
    for k in np.argsort(-tris[:, :, 2].mean(1)):
        cv2.fillConvexPoly(ov, np.round(uv[k] * 4).astype(np.int32), tuple(int(c * shade[k]) for c in color), cv2.LINE_AA, 2)
    out = cv2.addWeighted(ov, alpha, img, 1 - alpha, 0)
    if outline:
        mask = (cv2.absdiff(ov, img).max(2) > 0).astype(np.uint8)
        cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(out, cnts, -1, color, 1, cv2.LINE_AA)
    return out


def _label(img, top, bottom):
    cv2.putText(img, top, (8, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, WHITE, 1, cv2.LINE_AA)
    (w, h), _ = cv2.getTextSize(bottom, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
    cv2.rectangle(img, (0, bag.H - h - 14), (w + 14, bag.H), (0, 0, 0), -1)
    cv2.putText(img, bottom, (7, bag.H - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, YELLOW, 2, cv2.LINE_AA)
    return img


def _frames_at(ep, cam, picks_t=None, n=4, lo=0.15, hi=0.85):
    """[(t, bgr frame)] at the given times (nearest frame) or n evenly spaced."""
    ts, path = bag.video_file(ep, cam)
    if picks_t is None:
        want = set(np.linspace(len(ts) * lo, len(ts) * hi, n).astype(int))
    else:
        want = {int(np.argmin(abs(ts - t))) for t in picks_t}
    out = []
    try:
        for i, img in bag.decode(path, "bgr24"):
            if i in want:
                out.append((float(ts[min(i, len(ts) - 1)]), img.copy()))
            if i >= max(want):
                break
    finally:
        os.remove(path)
    return out


def _joint_states(ep):
    js = {}
    for _, m in bag.iter_messages(ep, ["/tracker/gripper/left/joint_state", "/tracker/gripper/right/joint_state"]):
        st = m.header.stamp.sec + m.header.stamp.nanosec * 1e-9
        for n, p in zip(m.name, m.position):
            js.setdefault(n, []).append((st, p))
    return {k: (np.array([a for a, _ in v]), np.array([b for _, b in v])) for k, v in js.items()}


def _q_at(js, t):
    return {n: float(np.interp(t, *v)) for n, v in js.items()}


def _pose_at(arr, t):
    """Tracker pose interpolated at t (linear position, slerp rotation)."""
    ts = arr[:, 0]
    i = int(np.clip(np.searchsorted(ts, t), 1, len(ts) - 1))
    a = float(np.clip((t - ts[i - 1]) / max(ts[i] - ts[i - 1], 1e-9), 0, 1))
    from scipy.spatial.transform import Rotation as Rot, Slerp
    R = Slerp([0, 1], Rot.from_quat(arr[i - 1:i + 1, 4:8]))(a).as_matrix()
    return make_T(R, (1 - a) * arr[i - 1, 1:4] + a * arr[i, 1:4])


def _grid(tiles_by_row, per_row=3):
    """tiles_by_row: [[tiles of variant 0], [tiles of variant 1], ...] (same frames) -> one image,
    frames chunked per_row, variants interleaved under each other."""
    nf = len(tiles_by_row[0])
    rows = []
    for c in range(0, nf, per_row):
        for tiles in tiles_by_row:
            chunk = tiles[c:c + per_row]
            chunk += [np.zeros_like(tiles[0])] * (per_row - len(chunk))
            rows.append(np.hstack(chunk))
    return np.vstack(rows)


def wrist_sheet(ep, out, variants, n=4, title=""):
    """variants: [(label, {side: T_gripper_base_optical or None (= as recorded)})]."""
    _, static, urdf_xml = bag.tracking(ep)
    urdf = Urdf(urdf_xml)
    js = _joint_states(ep)
    rows = []
    for side in ("left", "right"):
        K, D, _ = bag.lens(ep, side)
        recorded = bag.static_chain(static, f"{side}_camera_optical_frame", f"{side}_gripper_base")
        frames = _frames_at(ep, side, n=n)
        for label, mounts in variants:
            T_gb_opt = mounts.get(side) if mounts.get(side) is not None else recorded
            tiles = []
            for t, img in frames:
                q = _q_at(js, t)
                links = urdf.fk(f"{side}_gripper_base", inv(T_gb_opt), q)
                # fingers only: the palm box sits right beside the lens and smears across the bottom
                links = {k: v for k, v in links.items() if "finger" in k}
                tile = _fill(img, urdf.triangles(links), GREEN, K, D, 0.45, True)
                fing = [round(v, 2) for k, v in q.items() if k.startswith(side)]
                tiles.append(_label(tile, f"{side} wrist  t={t - frames[0][0]:5.1f}s  finger={fing}", label))
            rows.append(np.hstack(tiles))
    sheet = np.vstack(rows)
    foot = np.zeros((34, sheet.shape[1], 3), np.uint8)
    cv2.putText(foot, f"{os.path.basename(ep.rstrip('/'))}   green = gripper CAD fingers via gripper_base -> camera   {title}",
                (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.6, WHITE, 1, cv2.LINE_AA)
    cv2.imwrite(out, np.vstack([sheet, foot]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    return out


def center_sheet(ep, out, variants, times=None, n=6, title=""):
    """variants: [(label, {joint_name: 4x4 origin} overrides, T_hmd_center or None (= as recorded))]."""
    poses, static, urdf_xml = bag.tracking(ep)
    js = _joint_states(ep)
    K, D, _ = bag.lens(ep, "center")
    recorded_center = bag.static_chain(static, "center_camera_optical_frame", "tracker_hmd")
    frames = _frames_at(ep, "center", picks_t=times, n=n, lo=0.08, hi=0.92)
    t0 = frames[0][0]
    by_variant = []
    for label, overrides, T_hc in variants:
        urdf = Urdf(urdf_xml, overrides)
        T_hc = recorded_center if T_hc is None else T_hc
        tiles = []
        for t, img in frames:
            q = _q_at(js, t)
            T_cam_w = inv(_pose_at(poses["hmd"], t) @ T_hc)
            tile = img
            for side in ("left", "right"):
                Tc = T_cam_w @ _pose_at(poses[side], t)
                tile = _fill(tile, urdf.triangles(urdf.fk(f"tracker_{side}_controller", Tc, q)), ORANGE, K, D, 0.85, False)
                if Tc[2, 3] > 0.03:
                    p = tuple(np.round(_project(Tc[:3, 3], K, D)[0]).astype(int))
                    cv2.drawMarker(tile, p, MAGENTA, cv2.MARKER_CROSS, 18, 2, cv2.LINE_AA)
            tiles.append(_label(tile, f"{os.path.basename(ep.rstrip('/'))}  t={t - t0:6.2f}s   magenta + = controller", label))
        by_variant.append(tiles)
    sheet = _grid(by_variant)
    foot = np.zeros((34, sheet.shape[1], 3), np.uint8)
    cv2.putText(foot, f"orange = gripper model on the tracked controllers, seen from the head camera   {title}",
                (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.6, WHITE, 1, cv2.LINE_AA)
    cv2.imwrite(out, np.vstack([sheet, foot]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    return out
