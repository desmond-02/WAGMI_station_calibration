"""Center (head) camera by hand-eye on the headset alone: tracker_hmd -> center camera optical frame.

The same method as the wrist cameras (tools/handeye.py), with the headset in place of the
controller: the board is fixed on the table, the operator looks at it from many head angles and
holds the head still now and then. For each still moment we have the headset pose in the tracker
world and the board pose in the center camera; X = tracker_hmd -> center optical is the one
transform that makes the board stay put in the world.

No wrist camera is involved, so the result does not depend on the wrist hand-eye, and the operator
does not have to keep the head camera and a wrist camera on the board at the same time.

What makes it good is head ROTATION in every direction: nod (up/down), turn (left/right) AND tilt
sideways (roll), plus closer/further. Tested 2026-11-30 on the center+wrist episodes of stations
1-3, where the head only turned ~17 deg (median): already within 2-6 mm / 0.2-1.1 deg of the
center+wrist result, but the five methods disagreed by 10-66 mm -- too little rotation. A
dedicated head recording turning ~40 deg should be as tight as the wrist cameras.
"""
from . import handeye


def solve(det_center, hmd_pose, recorded_hmd_center=None):
    """det_center: board detections of the center camera. hmd_pose: tracker rows of the headset.
    Returns the tools/handeye.py result dict; "X" = tracker_hmd -> center optical (4x4 list)."""
    out = handeye.solve(det_center, hmd_pose, recorded_hmd_center)
    if "error" in out:
        out["error"] = (f"only {out['views_used']} still head views of the board (need {handeye.MIN_VIEWS}): "
                        "look at the board from more head angles and hold the head still about a second each time")
    return out
