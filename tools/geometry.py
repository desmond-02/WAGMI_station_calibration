"""Transform maths shared by every step. 4x4 homogeneous matrices, metres, radians.

URDF rpy convention everywhere: fixed-axis X then Y then Z, R = Rz(yaw) Ry(pitch) Rx(roll),
which is scipy's lower-case "xyz".
"""
import numpy as np
from scipy.spatial.transform import Rotation as Rot

# The description's fixed *_hand_cam_link -> *_camera_optical_frame rotation, rpy (-pi/2, 0, -pi/2):
# optical +Z (forward) = cam_link +X, optical +X (right) = cam_link -Y, optical +Y (down) = cam_link -Z.
R_LINK_OPT = np.array([[0.0, 0.0, 1.0], [-1.0, 0.0, 0.0], [0.0, -1.0, 0.0]])
T_LINK_OPT = np.eye(4)
T_LINK_OPT[:3, :3] = R_LINK_OPT


def make_T(R=None, t=(0.0, 0.0, 0.0)):
    M = np.eye(4)
    if R is not None:
        M[:3, :3] = R
    M[:3, 3] = t
    return M


def from_xyz_quat(xyz, quat_xyzw):
    return make_T(Rot.from_quat(quat_xyzw).as_matrix(), xyz)


def from_xyz_rpy(xyz, rpy):
    return make_T(Rot.from_euler("xyz", rpy).as_matrix(), xyz)


def inv(M):
    R, t = M[:3, :3], M[:3, 3]
    return make_T(R.T, -R.T @ t)


def rpy_of(M):
    return [float(v) for v in Rot.from_matrix(M[:3, :3]).as_euler("xyz")]


def quat_of(M):
    """xyzw, w >= 0 so the same rotation always prints the same."""
    q = Rot.from_matrix(M[:3, :3]).as_quat()
    return [float(v) for v in (q if q[3] >= 0 else -q)]


def angle_deg(Ra, Rb):
    return float(np.degrees(np.linalg.norm(Rot.from_matrix(Ra.T @ Rb).as_rotvec())))


def diff(A, B):
    """(mm, deg) between two poses."""
    return float(np.linalg.norm(A[:3, 3] - B[:3, 3]) * 1000), angle_deg(A[:3, :3], B[:3, :3])


def fmt_diff(A, B):
    mm, deg = diff(A, B)
    return f"{mm:.1f} mm / {deg:.2f} deg"


def mean_pose(Ts):
    """Median translation, mean rotation: robust to the odd outlier pose."""
    t = np.median([M[:3, 3] for M in Ts], axis=0)
    R = Rot.from_matrix(np.array([M[:3, :3] for M in Ts])).mean().as_matrix()
    return make_T(R, t)


def scatter(Ts, ref=None):
    """Per-pose distance from ref (default: the mean pose): arrays of mm and deg."""
    ref = mean_pose(Ts) if ref is None else ref
    mm = np.array([np.linalg.norm(M[:3, 3] - ref[:3, 3]) * 1000 for M in Ts])
    deg = np.array([angle_deg(ref[:3, :3], M[:3, :3]) for M in Ts])
    return mm, deg


def report(M):
    rv = np.degrees(Rot.from_matrix(M[:3, :3]).as_rotvec())
    return (f"xyz(mm)=[{M[0,3]*1e3:.1f}, {M[1,3]*1e3:.1f}, {M[2,3]*1e3:.1f}] "
            f"rotvec(deg)=[{rv[0]:.2f}, {rv[1]:.2f}, {rv[2]:.2f}]")


def still(pose, t, win=0.5, max_move_m=0.006, max_turn_deg=1.5):
    """The tracked pose at t if the device was held still for +-win s around it, else None.

    pose: array rows [t, x, y, z, qx, qy, qz, qw, tracked]. Still moments are what make a
    camera frame and a tracker sample comparable despite the ~58 ms camera stamp lag.
    """
    ts = pose[:, 0]
    m = (ts >= t - win) & (ts <= t + win)
    if m.sum() < 20 or (pose[m, 8] == 0).any():
        return None
    pos = pose[m, 1:4]
    q = Rot.from_quat(pose[m, 4:8])
    if np.linalg.norm(pos - pos.mean(0), axis=1).max() > max_move_m:
        return None
    mean = q.mean()
    if np.degrees((mean.inv() * q).magnitude()).max() > max_turn_deg:
        return None
    i = int(np.argmin(abs(ts - t)))
    return from_xyz_quat(pose[i, 1:4], pose[i, 4:8])


def group_still_segments(rows, gap_s=0.4):
    """rows sorted by time (row[0] = t) -> list of groups split where the gap exceeds gap_s."""
    groups = []
    for r in rows:
        if groups and r[0] - groups[-1][-1][0] < gap_s:
            groups[-1].append(r)
        else:
            groups.append([r])
    return groups
