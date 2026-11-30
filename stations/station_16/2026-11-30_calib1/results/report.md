# Station 16 camera extrinsics

Solved 2026-11-30T16:40:07+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_21_20261130_162157 | 12d7b4f | L016, R016 | 246.942 s |
| center_handeye | ep_21_20261130_162157 | 12d7b4f | L016, R016 | 246.942 s |

Lens per camera (as recorded):

- handeye/left: fx 269.48 fy 269.38 cx 296.07 cy 244.23 (camera_mounts.json (solved_at 2026-11-30T16:10:01+08:00))
- handeye/right: fx 270.40 fy 270.39 cx 332.72 cy 238.52 (camera_mounts.json (solved_at 2026-11-30T16:10:01+08:00))
- center_handeye/center: fx 269.23 fy 269.09 cx 315.44 cy 242.18 (camera_mounts.json (solved_at 2026-11-30T16:13:01+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 21 (of 554 still frames) | 18 (of 468 still frames) |
| board reprojection median / max | 0.29 / 0.42 px | 0.39 / 0.49 px |
| controller turned vs mean, median / max | 44 / 84 deg | 47 / 131 deg |
| 5 methods vs PARK, worst | 0.7 mm / 0.02 deg | 0.5 mm / 0.03 deg |
| board stays put in the world (median / max) | 1.5 / 15.4 mm | 1.6 / 2.9 mm |
| ... with the numbers the episode carried | 2.4 / 17.5 mm | 9.5 / 27.1 mm |
| leave-one-out shift, max | 1.5 mm / 0.04 deg | 0.3 mm / 0.05 deg |
| vs the numbers the episode carried | 2.2 mm / 0.82 deg | 2.1 mm / 4.20 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.8, -24.4, -35.3] rotvec(deg)=[109.95, 21.59, 31.65]
- right: xyz(mm)=[-38.8, -28.2, -31.6] rotvec(deg)=[109.01, -21.94, -33.04]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.5, 0.8, 41.3] rotvec(deg)=[-75.28, 79.89, -67.06]; URDF camera_joint xyz [-0.01046, 0.000809, 0.041281] rpy [-0.01063, 0.183903, -0.069953]
- right: xyz(mm)=[-5.5, 9.5, 41.9] rotvec(deg)=[-77.76, 76.40, -69.55]; URDF camera_joint xyz [-0.005458, 0.00951, 0.041941] rpy [-0.072242, 0.161685, -0.054626]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 16 (of 509 still frames) |
| board reprojection median / max | 0.39 / 0.46 px |
| head turned vs mean, median / max | 14 / 37 deg |
| 5 methods vs PARK, worst | 2.6 mm / 0.10 deg |
| board stays put in the world (median / max) | 1.0 / 1.8 mm |
| ... with the numbers the episode carried | 4.9 / 12.6 mm |
| leave-one-out shift, max | 1.8 mm / 0.31 deg |

tracker_hmd -> center: **xyz(mm)=[-0.8, 39.3, -108.3] rotvec(deg)=[116.16, -0.92, 0.29]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.5 mm / 2.06 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
