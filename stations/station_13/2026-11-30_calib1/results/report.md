# Station 13 camera extrinsics

Solved 2026-11-30T15:28:24+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_59_20261130_150959 | 12d7b4f | L013, R013 | 264.25 s |
| center_handeye | ep_59_20261130_150959 | 12d7b4f | L013, R013 | 264.25 s |

Lens per camera (as recorded):

- handeye/left: fx 270.06 fy 269.98 cx 317.53 cy 227.63 (camera_mounts.json (solved_at 2026-11-30T09:34:01+08:00))
- handeye/right: fx 271.49 fy 271.35 cx 316.28 cy 225.53 (camera_mounts.json (solved_at 2026-11-30T09:34:01+08:00))
- center_handeye/center: fx 269.74 fy 269.73 cx 324.38 cy 239.23 (camera_mounts.json (solved_at 2026-11-30T09:34:01+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 29 (of 475 still frames) | 17 (of 212 still frames) |
| board reprojection median / max | 0.39 / 0.51 px | 0.41 / 0.53 px |
| controller turned vs mean, median / max | 49 / 100 deg | 43 / 128 deg |
| 5 methods vs PARK, worst | 0.1 mm / 0.07 deg | 0.4 mm / 0.03 deg |
| board stays put in the world (median / max) | 1.7 / 3.6 mm | 1.4 / 3.2 mm |
| ... with the numbers the episode carried | 11.3 / 21.3 mm | 11.1 / 37.6 mm |
| leave-one-out shift, max | 0.2 mm / 0.03 deg | 0.5 mm / 0.05 deg |
| vs the numbers the episode carried | 3.5 mm / 2.76 deg | 4.6 mm / 3.64 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.5, -26.7, -34.6] rotvec(deg)=[107.74, 21.01, 29.57]
- right: xyz(mm)=[-37.5, -30.3, -34.5] rotvec(deg)=[106.79, -20.15, -30.06]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-8.9, 1.1, 39.4] rotvec(deg)=[-78.53, 79.85, -65.37]; URDF camera_joint xyz [-0.00889, 0.001101, 0.039415] rpy [-0.026976, 0.223982, -0.043628]
- right: xyz(mm)=[-3.5, 6.7, 43.7] rotvec(deg)=[-77.62, 80.84, -69.76]; URDF camera_joint xyz [-0.003495, 0.006745, 0.043711] rpy [-0.065013, 0.204487, -0.105663]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 15 (of 291 still frames) |
| board reprojection median / max | 0.40 / 0.48 px |
| head turned vs mean, median / max | 20 / 36 deg |
| 5 methods vs PARK, worst | 4.1 mm / 0.09 deg |
| board stays put in the world (median / max) | 1.4 / 2.9 mm |
| ... with the numbers the episode carried | 8.5 / 13.5 mm |
| leave-one-out shift, max | 1.9 mm / 0.37 deg |

tracker_hmd -> center: **xyz(mm)=[0.7, 39.8, -108.3] rotvec(deg)=[116.36, 0.46, -0.98]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.7 mm / 2.41 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
