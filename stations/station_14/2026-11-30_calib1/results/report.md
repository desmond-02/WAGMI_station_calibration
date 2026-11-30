# Station 14 camera extrinsics

Solved 2026-11-30T15:43:08+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_15_20261130_152358 | 12d7b4f | L014, R014 | 350.837 s |
| center_handeye | ep_15_20261130_152358 | 12d7b4f | L014, R014 | 350.837 s |

Lens per camera (as recorded):

- handeye/left: fx 270.91 fy 270.76 cx 316.69 cy 220.59 (camera_mounts.json (solved_at 2026-11-30T09:47:40+08:00))
- handeye/right: fx 272.08 fy 271.94 cx 314.95 cy 233.76 (camera_mounts.json (solved_at 2026-11-30T09:47:40+08:00))
- center_handeye/center: fx 268.95 fy 268.81 cx 323.53 cy 208.04 (camera_mounts.json (solved_at 2026-11-30T09:47:40+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 25 (of 480 still frames) | 16 (of 219 still frames) |
| board reprojection median / max | 0.33 / 0.62 px | 0.37 / 0.51 px |
| controller turned vs mean, median / max | 64 / 161 deg | 46 / 144 deg |
| 5 methods vs PARK, worst | 1.7 mm / 0.48 deg | 0.6 mm / 0.06 deg |
| board stays put in the world (median / max) | 1.9 / 5.9 mm | 1.9 / 4.3 mm |
| ... with the numbers the episode carried | 14.8 / 28.7 mm | 13.3 / 22.0 mm |
| leave-one-out shift, max | 0.5 mm / 0.05 deg | 1.1 mm / 0.11 deg |
| vs the numbers the episode carried | 4.3 mm / 3.79 deg | 1.4 mm / 4.05 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[34.3, -28.4, -37.4] rotvec(deg)=[107.34, 21.57, 28.22]
- right: xyz(mm)=[-38.9, -26.3, -31.5] rotvec(deg)=[106.11, -24.67, -34.30]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-7.7, 5.2, 41.2] rotvec(deg)=[-79.89, 78.94, -65.46]; URDF camera_joint xyz [-0.007671, 0.005169, 0.041155] rpy [-0.044272, 0.228124, -0.032363]
- right: xyz(mm)=[-6.7, 10.7, 42.7] rotvec(deg)=[-78.52, 77.11, -65.26]; URDF camera_joint xyz [-0.006731, 0.01067, 0.042712] rpy [-0.030775, 0.196018, -0.012671]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 20 (of 490 still frames) |
| board reprojection median / max | 0.36 / 0.41 px |
| head turned vs mean, median / max | 33 / 40 deg |
| 5 methods vs PARK, worst | 4.4 mm / 0.22 deg |
| board stays put in the world (median / max) | 1.2 / 3.9 mm |
| ... with the numbers the episode carried | 8.4 / 20.3 mm |
| leave-one-out shift, max | 0.6 mm / 0.11 deg |

tracker_hmd -> center: **xyz(mm)=[-0.3, 38.9, -112.3] rotvec(deg)=[117.15, 0.40, -1.97]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 59.1 mm / 2.42 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
