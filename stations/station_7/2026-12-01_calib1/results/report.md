# Station 07 camera extrinsics

Solved 2026-12-01T17:55:28+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_71_20261201_173638 | 12d7b4f | L007, R007 | 280.792 s |
| center_handeye | ep_71_20261201_173638 | 12d7b4f | L007, R007 | 280.792 s |

Lens per camera (as recorded):

- handeye/left: fx 270.33 fy 270.32 cx 318.42 cy 241.97 (camera_mounts.json (solved_at 2026-12-01T17:31:14+08:00))
- handeye/right: fx 271.98 fy 271.90 cx 313.87 cy 238.00 (camera_mounts.json (solved_at 2026-12-01T17:31:14+08:00))
- center_handeye/center: fx 269.99 fy 269.84 cx 328.27 cy 239.03 (camera_mounts.json (solved_at 2026-11-26T08:57:18+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 30 (of 365 still frames) | 16 (of 101 still frames) |
| board reprojection median / max | 0.35 / 0.89 px | 0.40 / 0.60 px |
| controller turned vs mean, median / max | 54 / 136 deg | 59 / 129 deg |
| 5 methods vs PARK, worst | 0.5 mm / 0.02 deg | 0.6 mm / 0.09 deg |
| board stays put in the world (median / max) | 2.5 / 9.3 mm | 2.1 / 5.1 mm |
| ... with the numbers the episode carried | 7.7 / 14.1 mm | 15.2 / 23.3 mm |
| leave-one-out shift, max | 0.4 mm / 0.06 deg | 0.9 mm / 0.10 deg |
| vs the numbers the episode carried | 3.9 mm / 2.01 deg | 2.5 mm / 3.17 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[38.2, -28.4, -38.2] rotvec(deg)=[109.01, 19.70, 29.65]
- right: xyz(mm)=[-40.2, -28.0, -34.6] rotvec(deg)=[107.85, -18.61, -32.29]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-5.5, 1.9, 41.5] rotvec(deg)=[-77.19, 79.39, -64.48]; URDF camera_joint xyz [-0.005454, 0.001896, 0.041451] rpy [-0.003021, 0.209472, -0.031144]
- right: xyz(mm)=[-3.4, 10.3, 44.4] rotvec(deg)=[-79.54, 78.61, -71.06]; URDF camera_joint xyz [-0.003354, 0.010256, 0.044427] rpy [-0.104185, 0.194844, -0.092398]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 19 (of 371 still frames) |
| board reprojection median / max | 0.40 / 0.92 px |
| head turned vs mean, median / max | 18 / 46 deg |
| 5 methods vs PARK, worst | 5.3 mm / 0.08 deg |
| board stays put in the world (median / max) | 1.4 / 4.3 mm |
| ... with the numbers the episode carried | 5.9 / 15.7 mm |
| leave-one-out shift, max | 1.0 mm / 0.18 deg |

tracker_hmd -> center: **xyz(mm)=[-2.3, 40.8, -107.5] rotvec(deg)=[118.73, -0.80, -0.01]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.4 mm / 0.58 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
