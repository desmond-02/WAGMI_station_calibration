"""Wrist cameras: controller -> wrist camera optical frame by hand-eye (AX = XB).

The board is fixed on the table; the gripper is moved around it and held still now and then.
For each still moment we have the controller pose in the tracker world (A side) and the board
pose in the wrist camera (B side). X = controller -> camera is the one transform that makes the
board stay put in the world. Solved with all five OpenCV methods; PARK is the answer, the others
and the board-in-world scatter are the evidence.

Same gating as station 2 (2026-11-24): >= 20 corners, PnP RMS <= 2 px, controller still for
+-0.5 s (6 mm, 1.5 deg), one view per still segment (lowest RMS).
"""
import cv2
import numpy as np

from . import board
from .geometry import angle_deg, group_still_segments, inv, mean_pose, scatter, still

METHODS = {"TSAI": cv2.CALIB_HAND_EYE_TSAI, "PARK": cv2.CALIB_HAND_EYE_PARK,
           "HORAUD": cv2.CALIB_HAND_EYE_HORAUD, "ANDREFF": cv2.CALIB_HAND_EYE_ANDREFF,
           "DANIILIDIS": cv2.CALIB_HAND_EYE_DANIILIDIS}
MIN_VIEWS = 8


def _solve(Tb, Tcb, method):
    R, t = cv2.calibrateHandEye([T[:3, :3] for T in Tb], [T[:3, 3] for T in Tb],
                                [T[:3, :3] for T in Tcb], [T[:3, 3] for T in Tcb], method=method)
    X = np.eye(4)
    X[:3, :3] = R
    X[:3, 3] = t.ravel()
    return X


def board_in_world_scatter(Tb, Tcb, X):
    mm, deg = scatter([Tb[i] @ X @ Tcb[i] for i in range(len(Tb))])
    return {"median_mm": float(np.median(mm)), "max_mm": float(mm.max()),
            "median_deg": float(np.median(deg)), "max_deg": float(deg.max())}


def solve(det, controller_pose, recorded_ctrl_cam=None):
    """det: board detections (bag.load_detections) of one wrist camera.
    controller_pose: tracker rows for that side's controller.
    recorded_ctrl_cam: the chain the episode itself carried, for comparison only.
    Returns a result dict (JSON-able) with "X" = controller -> camera optical (4x4 list)."""
    poses = board.board_poses(det)
    rows = []
    for t, (Tcb, rms, n) in sorted(poses.items()):
        Tc = still(controller_pose, t)
        if Tc is not None:
            rows.append((t, n, rms, Tc, Tcb))
    groups = group_still_segments(rows)
    sel = [min(g, key=lambda r: r[2]) for g in groups]
    out = {"board_views": len(poses), "still_views": len(rows), "views_used": len(sel)}
    if len(sel) < MIN_VIEWS:
        out["error"] = f"only {len(sel)} still views (need {MIN_VIEWS}): hold the gripper still more often"
        return out
    Tb = [s[3] for s in sel]
    Tcb = [s[4] for s in sel]
    out["reproj_median_px"] = float(np.median([s[2] for s in sel]))
    out["reproj_max_px"] = float(max(s[2] for s in sel))
    out["corners_median"] = int(np.median([s[1] for s in sel]))
    _, spread = scatter(Tb)
    out["controller_turn_vs_mean_deg"] = {"median": float(np.median(spread)), "max": float(spread.max())}

    X = {n: _solve(Tb, Tcb, f) for n, f in METHODS.items()}
    ref = X["PARK"]
    out["methods_vs_park"] = {n: {"mm": float(np.linalg.norm(M[:3, 3] - ref[:3, 3]) * 1000),
                                  "deg": angle_deg(ref[:3, :3], M[:3, :3])} for n, M in X.items()}
    out["board_scatter_park"] = board_in_world_scatter(Tb, Tcb, ref)
    if recorded_ctrl_cam is not None:
        out["board_scatter_recorded"] = board_in_world_scatter(Tb, Tcb, recorded_ctrl_cam)
        out["park_vs_recorded"] = {"mm": float(np.linalg.norm(ref[:3, 3] - recorded_ctrl_cam[:3, 3]) * 1000),
                                   "deg": angle_deg(recorded_ctrl_cam[:3, :3], ref[:3, :3])}
    loo = []
    for k in range(len(Tb)):
        idx = [i for i in range(len(Tb)) if i != k]
        M = _solve([Tb[i] for i in idx], [Tcb[i] for i in idx], cv2.CALIB_HAND_EYE_PARK)
        loo.append((np.linalg.norm(M[:3, 3] - ref[:3, 3]) * 1000, angle_deg(ref[:3, :3], M[:3, :3])))
    loo = np.array(loo)
    out["leave_one_out"] = {"median_mm": float(np.median(loo[:, 0])), "max_mm": float(loo[:, 0].max()),
                            "median_deg": float(np.median(loo[:, 1])), "max_deg": float(loo[:, 1].max())}
    out["X"] = ref.tolist()
    return out
