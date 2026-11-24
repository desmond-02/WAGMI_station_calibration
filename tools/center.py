"""Center (head) camera: tracker_hmd -> center camera optical frame, through a wrist camera.

The center camera and a wrist camera see the same fixed board at the same moment. With the wrist
camera already known on its controller (hand-eye), each such moment gives one estimate:

    T_hmd_center = inv(T_world_hmd) @ T_world_controller @ X_wrist @ T_wrist_board @ inv(T_center_board)

Only moments where both cameras see the board within 20 ms and both the headset and that
controller are still. One estimate per still segment (lowest combined RMS); per side the median
position and mean rotation; the answer pools both sides.
"""
import numpy as np

from . import board
from .geometry import group_still_segments, inv, mean_pose, scatter, still

MAX_DT_S = 0.02


def solve(det_center, det_wrist, poses, X_wrist, recorded_hmd_center=None):
    """det_wrist / X_wrist: {side: ...} for the sides to use. Returns a JSON-able dict."""
    cen = board.board_poses(det_center)
    ct = np.array(sorted(cen))
    out = {"center_board_views": len(cen), "sides": {}}
    pooled = []
    for side, det in det_wrist.items():
        wr = board.board_poses(det)
        pairs = []
        for t in sorted(wr):
            if not len(ct):
                break
            j = int(np.argmin(abs(ct - t)))
            if abs(ct[j] - t) > MAX_DT_S:
                continue
            Tc = still(poses[side], t)
            Th = still(poses["hmd"], t)
            if Tc is None or Th is None:
                continue
            pairs.append((t, cen[ct[j]], wr[t], Tc, Th))
        sel = [min(g, key=lambda p: p[1][1] + p[2][1]) for g in group_still_segments(pairs)]
        s = {"wrist_board_views": len(wr), "simultaneous_still_pairs": len(pairs), "poses_used": len(sel)}
        if sel:
            X = np.array(X_wrist[side])
            A = [inv(p[4]) @ p[3] @ X @ p[2][0] @ inv(p[1][0]) for p in sel]
            M = mean_pose(A)
            mm, deg = scatter(A, M)
            s.update({"T": M.tolist(), "times": [float(p[0]) for p in sel],
                      "scatter": {"median_mm": float(np.median(mm)), "max_mm": float(mm.max()),
                                  "median_deg": float(np.median(deg)), "max_deg": float(deg.max())}})
            pooled += A
        out["sides"][side] = s
    if not pooled:
        out["error"] = "no simultaneous still views of the board in the center and a wrist camera"
        return out
    M = mean_pose(pooled)
    out["T"] = M.tolist()
    out["poses_used"] = len(pooled)
    if recorded_hmd_center is not None:
        out["recorded"] = recorded_hmd_center.tolist()
    return out
