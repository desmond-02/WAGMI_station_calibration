# Station 20 camera extrinsics

Solved 2026-11-30T18:24:08+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_127_20261130_175918 | 12d7b4f | L020, R020 | 217.936 s |
| center_handeye | ep_127_20261130_175918 | 12d7b4f | L020, R020 | 217.936 s |

Lens per camera (as recorded):

- handeye/left: fx 270.88 fy 270.81 cx 317.01 cy 223.21 (camera_mounts.json (solved_at 2026-11-30T17:51:41+08:00))
- handeye/right: fx 270.68 fy 270.58 cx 318.60 cy 224.92 (camera_mounts.json (solved_at 2026-11-30T17:51:41+08:00))
- center_handeye/center: fx 270.48 fy 270.28 cx 326.43 cy 236.95 (camera_mounts.json (solved_at 2026-11-30T17:51:41+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 20 (of 343 still frames) | 21 (of 351 still frames) |
| board reprojection median / max | 0.38 / 0.49 px | 0.41 / 0.51 px |
| controller turned vs mean, median / max | 40 / 71 deg | 33 / 105 deg |
| 5 methods vs PARK, worst | 0.9 mm / 0.01 deg | 0.4 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.6 / 4.3 mm | 1.1 / 2.1 mm |
| ... with the numbers the episode carried | 6.0 / 14.2 mm | 9.7 / 24.8 mm |
| leave-one-out shift, max | 0.4 mm / 0.14 deg | 0.2 mm / 0.02 deg |
| vs the numbers the episode carried | 3.7 mm / 2.37 deg | 4.6 mm / 4.85 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.0, -22.7, -34.5] rotvec(deg)=[110.54, 23.05, 32.63]
- right: xyz(mm)=[-36.6, -30.0, -32.5] rotvec(deg)=[107.12, -23.55, -29.95]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-12.0, -0.2, 41.4] rotvec(deg)=[-74.30, 79.91, -68.85]; URDF camera_joint xyz [-0.012034, -0.000248, 0.041432] rpy [-0.019856, 0.166307, -0.092684]
- right: xyz(mm)=[-5.1, 6.6, 42.2] rotvec(deg)=[-75.59, 79.86, -67.80]; URDF camera_joint xyz [-0.005145, 0.006554, 0.042204] rpy [-0.022299, 0.183309, -0.077256]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 18 (of 515 still frames) |
| board reprojection median / max | 0.43 / 0.51 px |
| head turned vs mean, median / max | 15 / 38 deg |
| 5 methods vs PARK, worst | 4.1 mm / 0.21 deg |
| board stays put in the world (median / max) | 0.7 / 3.1 mm |
| ... with the numbers the episode carried | 6.6 / 16.9 mm |
| leave-one-out shift, max | 1.0 mm / 0.20 deg |

tracker_hmd -> center: **xyz(mm)=[-0.5, 40.7, -106.3] rotvec(deg)=[117.43, -0.63, -0.33]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 54.2 mm / 0.97 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
