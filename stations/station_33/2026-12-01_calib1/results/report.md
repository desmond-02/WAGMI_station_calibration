# Station 33 camera extrinsics

Solved 2026-12-01T16:21:33+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_101_20261201_160324 | 12d7b4f | L033, R033 | 241.504 s |
| center_handeye | ep_101_20261201_160324 | 12d7b4f | L033, R033 | 241.504 s |

Lens per camera (as recorded):

- handeye/left: fx 270.15 fy 269.87 cx 325.43 cy 240.89 (camera_mounts.json (solved_at 2026-12-01T15:04:56+08:00))
- handeye/right: fx 272.24 fy 271.93 cx 324.07 cy 252.23 (camera_mounts.json (solved_at 2026-12-01T15:04:56+08:00))
- center_handeye/center: fx 270.38 fy 270.16 cx 324.49 cy 236.13 (camera_mounts.json (solved_at 2026-12-01T15:04:56+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 24 (of 560 still frames) | 21 (of 465 still frames) |
| board reprojection median / max | 0.34 / 0.60 px | 0.35 / 0.55 px |
| controller turned vs mean, median / max | 41 / 89 deg | 39 / 106 deg |
| 5 methods vs PARK, worst | 0.7 mm / 0.06 deg | 0.1 mm / 0.05 deg |
| board stays put in the world (median / max) | 1.5 / 2.7 mm | 1.0 / 3.0 mm |
| ... with the numbers the episode carried | 9.9 / 24.6 mm | 7.2 / 18.7 mm |
| leave-one-out shift, max | 0.2 mm / 0.03 deg | 0.2 mm / 0.04 deg |
| vs the numbers the episode carried | 4.2 mm / 3.20 deg | 3.6 mm / 2.13 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[38.0, -25.3, -33.5] rotvec(deg)=[108.51, 23.44, 33.29]
- right: xyz(mm)=[-37.4, -28.7, -34.6] rotvec(deg)=[106.77, -19.07, -32.54]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.2, -0.2, 39.2] rotvec(deg)=[-75.58, 81.62, -68.88]; URDF camera_joint xyz [-0.010233, -0.000165, 0.039176] rpy [-0.031617, 0.196856, -0.108373]
- right: xyz(mm)=[-4.6, 7.6, 44.6] rotvec(deg)=[-79.99, 79.20, -69.85]; URDF camera_joint xyz [-0.004565, 0.007558, 0.044569] rpy [-0.094679, 0.211069, -0.084704]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 22 (of 371 still frames) |
| board reprojection median / max | 0.46 / 0.52 px |
| head turned vs mean, median / max | 20 / 44 deg |
| 5 methods vs PARK, worst | 6.9 mm / 0.10 deg |
| board stays put in the world (median / max) | 1.3 / 4.8 mm |
| ... with the numbers the episode carried | 8.9 / 21.6 mm |
| leave-one-out shift, max | 0.8 mm / 0.15 deg |

tracker_hmd -> center: **xyz(mm)=[0.7, 40.2, -107.9] rotvec(deg)=[117.32, 0.97, 0.42]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.4 mm / 1.77 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
