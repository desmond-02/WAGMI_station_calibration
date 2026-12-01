# Station 27 camera extrinsics

Solved 2026-12-01T12:53:05+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_87_20261201_123729 | 12d7b4f | L027, R027 | 251.913 s |
| center_handeye | ep_87_20261201_123729 | 12d7b4f | L027, R027 | 251.913 s |

Lens per camera (as recorded):

- handeye/left: fx 270.97 fy 270.75 cx 306.49 cy 252.13 (camera_mounts.json (solved_at 2026-12-01T12:18:44+08:00))
- handeye/right: fx 271.26 fy 271.21 cx 332.94 cy 231.77 (camera_mounts.json (solved_at 2026-12-01T12:06:38+08:00))
- center_handeye/center: fx 269.17 fy 268.90 cx 326.13 cy 238.90 (camera_mounts.json (solved_at 2026-12-01T12:18:44+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 23 (of 329 still frames) | 25 (of 520 still frames) |
| board reprojection median / max | 0.34 / 0.56 px | 0.35 / 0.49 px |
| controller turned vs mean, median / max | 42 / 85 deg | 39 / 106 deg |
| 5 methods vs PARK, worst | 2.0 mm / 0.04 deg | 3.7 mm / 0.05 deg |
| board stays put in the world (median / max) | 1.7 / 9.9 mm | 1.0 / 4.5 mm |
| ... with the numbers the episode carried | 5.9 / 15.4 mm | 6.3 / 15.4 mm |
| leave-one-out shift, max | 1.0 mm / 0.07 deg | 0.2 mm / 0.04 deg |
| vs the numbers the episode carried | 3.3 mm / 2.25 deg | 3.1 mm / 2.88 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.7, -23.6, -34.6] rotvec(deg)=[111.09, 22.16, 32.90]
- right: xyz(mm)=[-38.0, -29.0, -31.4] rotvec(deg)=[107.00, -22.22, -32.37]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-11.0, -0.4, 41.1] rotvec(deg)=[-73.52, 79.95, -68.20]; URDF camera_joint xyz [-0.010985, -0.000425, 0.04105] rpy [-0.004041, 0.161961, -0.087869]
- right: xyz(mm)=[-5.4, 8.5, 41.6] rotvec(deg)=[-78.08, 78.46, -67.99]; URDF camera_joint xyz [-0.005438, 0.008465, 0.041558] rpy [-0.05417, 0.192985, -0.058956]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 21 (of 409 still frames) |
| board reprojection median / max | 0.30 / 0.68 px |
| head turned vs mean, median / max | 18 / 57 deg |
| 5 methods vs PARK, worst | 2.0 mm / 0.19 deg |
| board stays put in the world (median / max) | 1.6 / 2.5 mm |
| ... with the numbers the episode carried | 11.0 / 23.5 mm |
| leave-one-out shift, max | 1.4 mm / 0.18 deg |

tracker_hmd -> center: **xyz(mm)=[-1.4, 40.7, -106.1] rotvec(deg)=[117.34, -0.06, -0.80]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 54.0 mm / 1.44 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
