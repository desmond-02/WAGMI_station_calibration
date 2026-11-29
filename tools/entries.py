"""Turn solved transforms into ~/.wagmi/camera_extrinsics.yaml entries.

A wrist entry is gripper_base -> camera optical. The board only measures controller -> camera,
so it is split against the gripper_base the station's WAGMI build uses as its default
(tracker_hand.urdf.xacro args *_gripper_xyz/rpy, station 2's measured gripper since 5c282a9):

    T_gripper_base_optical = inv(T_controller_gripper_base_default) @ X_controller_optical

An entry is therefore only valid with that gripper_base. The default it was split against is
written into the results (gripper_base_used) and apply refuses a station whose build differs.
"""
import re

import numpy as np

from .geometry import T_LINK_OPT, from_xyz_rpy, inv, quat_of, rpy_of

_ARG = re.compile(r'<xacro:arg name="(left|right)_(gripper|camera)_(xyz|rpy)" default="([^"]+)"')


def xacro_defaults(text):
    """{side: {"gripper_xyz": [...], "gripper_rpy": [...], "camera_xyz": [...], "camera_rpy": [...]}}"""
    out = {"left": {}, "right": {}}
    for side, what, kind, val in _ARG.findall(text):
        out[side][f"{what}_{kind}"] = [float(v) for v in val.split()]
    for side in out:
        if set(out[side]) != {"gripper_xyz", "gripper_rpy", "camera_xyz", "camera_rpy"}:
            raise SystemExit(f"tracker_hand.urdf.xacro has no per-side gripper/camera args for {side}: "
                             "WAGMI older than 9da0bf4 cannot take a measured wrist camera")
    return out


def gripper_base_T(defaults, side):
    d = defaults[side]
    return from_xyz_rpy(d["gripper_xyz"], d["gripper_rpy"])


def camera_joint(T_gb_opt):
    """URDF camera_joint (gripper_base -> hand_cam_link) xyz, rpy from gripper_base -> optical."""
    J = T_gb_opt @ inv(T_LINK_OPT)
    return [float(v) for v in J[:3, 3]], rpy_of(J)


def _pose_fields(T):
    return {"quat_xyzw": [round(v, 6) for v in quat_of(T)],
            "rpy_urdf": [round(v, 6) for v in rpy_of(T)],
            "xyz": [round(float(v), 6) for v in T[:3, 3]]}


def gripper_base_record(T):
    """{xyz, rpy} of a controller -> gripper_base, as stored with a wrist entry and in gripper_mounts.yaml."""
    return {"xyz": [round(float(v), 6) for v in T[:3, 3]], "rpy": [round(v, 6) for v in rpy_of(T)]}


def wrist_entry(side, T_gb_opt, he, episode, solved_at, gripper_ids, gb_used):
    return {
        # The controller -> gripper_base this entry was split against. WAGMI's bringup compares it
        # with the gripper_base in effect and warns if they differ (the camera would move).
        "gripper_base_used": gb_used,
        "T_body_cam": _pose_fields(T_gb_opt),
        "base_frame": "tracker_origin",
        "body_frame": f"{side}_gripper_base",
        "camera_frame": f"{side}_camera_optical_frame",
        "method": "hand_eye",
        "note": (f"Hand-eye (PARK, {he['views_used']} still views) gives controller -> camera; split against "
                 f"the controller -> gripper_base in gripper_base_used, so only valid with that gripper_base. "
                 f"Grippers {', '.join(gripper_ids) or '?'}."),
        "quality": {"n_views": int(he["views_used"]), "reproj_median_px": round(he["reproj_median_px"], 2),
                    "verdict": "consistent"},
        "role_at_capture": side,
        "solved_at": solved_at,
        "source": f"{side} wrist cam hand-eye, episode {episode} (WAGMI_station_calibration)",
    }


def center_entry(T, ce, episode, solved_at):
    sides = [s for s, v in ce["sides"].items() if v.get("poses_used")]
    return {
        "T_body_cam": _pose_fields(T),
        "base_frame": "tracker_origin",
        "body_frame": "tracker_hmd",
        "camera_frame": "center_camera_optical_frame",
        "method": "hand_eye",
        "note": (f"Center + {'/'.join(sides)} wrist camera on one fixed ChArUco board at the same moments, "
                 f"through the wrist hand-eye; {ce['poses_used']} still poses, median position / mean rotation."),
        "quality": {"n_views": int(ce["poses_used"]), "verdict": "consistent"},
        "role_at_capture": "center",
        "solved_at": solved_at,
        "source": f"center + wrist cam on one static ChArUco board, episode {episode} (WAGMI_station_calibration)",
    }


def center_handeye_entry(T, r, episode, solved_at):
    """Center camera solved by hand-eye on the headset alone (tools/center_handeye.py)."""
    return {
        "T_body_cam": _pose_fields(T),
        "base_frame": "tracker_origin",
        "body_frame": "tracker_hmd",
        "camera_frame": "center_camera_optical_frame",
        "method": "hand_eye",
        "note": (f"Hand-eye on the headset alone: center camera on one fixed ChArUco board from "
                 f"{r['views_used']} still head poses (PARK); no wrist camera involved."),
        "quality": {"n_views": int(r["views_used"]), "reproj_median_px": round(float(r["reproj_median_px"]), 2),
                    "verdict": "consistent"},
        "role_at_capture": "center",
        "solved_at": solved_at,
        "source": f"head hand-eye on one static ChArUco board, episode {episode} (WAGMI_station_calibration)",
    }
