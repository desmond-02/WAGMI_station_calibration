"""The ChArUco board and its detection: DFOPTIX CC400-30-22.5.

12 x 9 squares, 30 mm squares, 22.5 mm markers, DICT_5X5_1000, ids 0-53, 360 x 270 mm.
Detector settings and the fisheye PnP are the ones station 2 was solved with (2026-11-23/24).
Needs opencv-contrib 5.1 (see requirements.txt): 4.8 misplaces corners on the small head-camera board
and OpenCV 4.5.4's legacy detector with subpixel
refinement corrupted corners on the lens page.
"""
import numpy as np
import cv2

SQUARES = (12, 9)
SQUARE_M = 0.030
MARKER_M = 0.0225
DICTIONARY = cv2.aruco.DICT_5X5_1000

MIN_CORNERS_DETECT = 6      # kept in the detection cache
MIN_CORNERS_POSE = 20       # used for a pose
MAX_PNP_RMS_PX = 2.0


def make_board():
    b = cv2.aruco.CharucoBoard(SQUARES, SQUARE_M, MARKER_M, cv2.aruco.getPredefinedDictionary(DICTIONARY))
    b.setLegacyPattern(False)
    return b


def make_detector():
    params = cv2.aruco.DetectorParameters()
    params.cornerRefinementMethod = cv2.aruco.CORNER_REFINE_SUBPIX
    params.polygonalApproxAccuracyRate = 0.05
    params.minMarkerPerimeterRate = 0.01
    return cv2.aruco.CharucoDetector(make_board(), cv2.aruco.CharucoParameters(), params)


OBJ = make_board().getChessboardCorners()


def pnp(ids, corners, K, D):
    """Board pose in the camera (4x4, board -> camera) and reprojection RMS px, or None.

    Fisheye (Kannala-Brandt): undistort to pinhole, SQPnP + LM refine, then reproject through
    the fisheye model for an honest RMS.
    """
    objp = OBJ[np.asarray(ids, int)].astype(np.float64)
    und = cv2.fisheye.undistortPoints(np.asarray(corners, np.float64).reshape(1, -1, 2), K, D, P=K).reshape(-1, 2)
    ok, rv, tv = cv2.solvePnP(objp.reshape(-1, 1, 3), und.reshape(-1, 1, 2), K, None, flags=cv2.SOLVEPNP_SQPNP)
    if not ok:
        return None
    rv, tv = cv2.solvePnPRefineLM(objp.reshape(-1, 1, 3), und.reshape(-1, 1, 2), K, None, rv, tv)
    if tv[2, 0] <= 0:
        return None
    pr, _ = cv2.fisheye.projectPoints(objp.reshape(-1, 1, 3), rv, tv, K, D)
    rms = float(np.sqrt(np.mean(np.sum((pr.reshape(-1, 2) - np.asarray(corners).reshape(-1, 2)) ** 2, axis=1))))
    R, _ = cv2.Rodrigues(rv)
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = tv.ravel()
    return T, rms


def board_poses(det):
    """{t: (T_cam_board, rms, n_corners)} for every cached detection good enough for a pose."""
    out = {}
    K, D = det["K"], det["D"]
    for t, ids, c in zip(det["t"], det["ids"], det["corners"]):
        if not np.isfinite(t) or len(ids) < MIN_CORNERS_POSE:
            continue
        r = pnp(ids, c, K, D)
        if r and r[1] <= MAX_PNP_RMS_PX:
            out[float(t)] = (r[0], r[1], len(ids))
    return out
