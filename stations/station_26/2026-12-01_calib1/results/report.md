# Station 26 camera extrinsics

Solved 2026-12-01T12:30:11+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_81_20261201_121341 | 12d7b4f | L026, R026 | 266.872 s |
| center_handeye | ep_81_20261201_121341 | 12d7b4f | L026, R026 | 266.872 s |

Lens per camera (as recorded):

- handeye/left: fx 270.57 fy 270.51 cx 326.71 cy 235.84 (camera_mounts.json (solved_at 2026-12-01T11:51:08+08:00))
- handeye/right: fx 270.40 fy 270.32 cx 320.81 cy 247.25 (camera_mounts.json (solved_at 2026-12-01T11:51:08+08:00))
- center_handeye/center: fx 271.29 fy 271.11 cx 315.40 cy 248.69 (camera_mounts.json (solved_at 2026-12-01T11:51:08+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 22 (of 331 still frames) | 24 (of 477 still frames) |
| board reprojection median / max | 0.37 / 0.47 px | 0.41 / 0.61 px |
| controller turned vs mean, median / max | 39 / 68 deg | 40 / 70 deg |
| 5 methods vs PARK, worst | 0.2 mm / 0.04 deg | 0.8 mm / 0.02 deg |
| board stays put in the world (median / max) | 1.1 / 4.8 mm | 1.5 / 3.1 mm |
| ... with the numbers the episode carried | 7.5 / 17.5 mm | 10.7 / 24.3 mm |
| leave-one-out shift, max | 0.3 mm / 0.12 deg | 0.2 mm / 0.05 deg |
| vs the numbers the episode carried | 2.2 mm / 4.30 deg | 4.3 mm / 6.70 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.1, -24.3, -35.4] rotvec(deg)=[108.79, 25.59, 32.60]
- right: xyz(mm)=[-36.2, -29.2, -32.3] rotvec(deg)=[104.69, -27.45, -31.03]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.4, 0.5, 41.4] rotvec(deg)=[-76.10, 80.42, -70.87]; URDF camera_joint xyz [-0.01037, 0.000532, 0.041351] rpy [-0.061239, 0.180072, -0.116436]
- right: xyz(mm)=[-6.0, 6.7, 42.4] rotvec(deg)=[-75.33, 79.96, -63.13]; URDF camera_joint xyz [-0.005987, 0.006729, 0.042436] rpy [0.033293, 0.202459, -0.026301]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 18 (of 916 still frames) |
| board reprojection median / max | 0.37 / 0.46 px |
| head turned vs mean, median / max | 17 / 37 deg |
| 5 methods vs PARK, worst | 4.5 mm / 0.22 deg |
| board stays put in the world (median / max) | 0.9 / 4.2 mm |
| ... with the numbers the episode carried | 9.0 / 14.2 mm |
| leave-one-out shift, max | 1.6 mm / 0.24 deg |

tracker_hmd -> center: **xyz(mm)=[-2.0, 40.0, -107.3] rotvec(deg)=[116.84, 0.40, -0.88]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 54.9 mm / 2.00 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
