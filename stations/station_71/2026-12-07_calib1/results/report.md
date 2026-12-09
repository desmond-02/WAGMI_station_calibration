# Station 71 camera extrinsics

Solved 2026-12-07T13:25:57+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_66_20261207_125554 | 12d7b4f | L032, R029 | 320.85 s |
| center_handeye | ep_66_20261207_125554 | 12d7b4f | L032, R029 | 320.85 s |

Lens per camera (as recorded):

- handeye/left: fx 271.45 fy 271.31 cx 305.82 cy 253.28 (camera_mounts.json (solved_at 2026-12-07T12:51:04+08:00))
- handeye/right: fx 271.73 fy 271.63 cx 311.06 cy 245.90 (camera_mounts.json (solved_at 2026-12-07T12:51:04+08:00))
- center_handeye/center: fx 270.28 fy 270.02 cx 311.80 cy 212.72 (camera_mounts.json (solved_at 2026-12-07T12:51:04+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 19 (of 342 still frames) | 20 (of 436 still frames) |
| board reprojection median / max | 0.37 / 0.53 px | 0.38 / 0.44 px |
| controller turned vs mean, median / max | 53 / 135 deg | 68 / 156 deg |
| 5 methods vs PARK, worst | 2.9 mm / 0.04 deg | 3.7 mm / 0.05 deg |
| board stays put in the world (median / max) | 2.5 / 6.3 mm | 3.9 / 30.4 mm |
| ... with the numbers the episode carried | 6.4 / 14.1 mm | 7.8 / 33.3 mm |
| leave-one-out shift, max | 0.8 mm / 0.05 deg | 2.4 mm / 0.04 deg |
| vs the numbers the episode carried | 1.1 mm / 2.08 deg | 4.0 mm / 1.48 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.4, -24.9, -36.6] rotvec(deg)=[109.74, 22.00, 33.14]
- right: xyz(mm)=[-41.3, -30.0, -33.8] rotvec(deg)=[105.94, -19.08, -32.90]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.2, 0.8, 42.1] rotvec(deg)=[-74.46, 81.04, -67.77]; URDF camera_joint xyz [-0.009229, 0.000761, 0.042093] rpy [-0.007709, 0.184791, -0.092236]
- right: xyz(mm)=[-1.7, 10.0, 42.7] rotvec(deg)=[-80.64, 79.58, -69.11]; URDF camera_joint xyz [-0.001738, 0.010048, 0.042676] rpy [-0.092941, 0.225013, -0.079761]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 21 (of 582 still frames) |
| board reprojection median / max | 0.33 / 0.45 px |
| head turned vs mean, median / max | 32 / 72 deg |
| 5 methods vs PARK, worst | 8.1 mm / 0.12 deg |
| board stays put in the world (median / max) | 1.3 / 3.1 mm |
| ... with the numbers the episode carried | 15.4 / 29.1 mm |
| leave-one-out shift, max | 1.3 mm / 0.17 deg |

tracker_hmd -> center: **xyz(mm)=[0.1, 40.2, -107.4] rotvec(deg)=[118.30, 0.33, 0.44]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.0 mm / 0.99 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
