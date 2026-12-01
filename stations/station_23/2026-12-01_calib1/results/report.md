# Station 23 camera extrinsics

Solved 2026-12-01T11:17:00+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_07_20261201_105023 | 12d7b4f | L023, R023 | 315.032 s |
| center_handeye | ep_07_20261201_105023 | 12d7b4f | L023, R023 | 315.032 s |

Lens per camera (as recorded):

- handeye/left: fx 270.74 fy 270.62 cx 321.00 cy 210.84 (camera_mounts.json (solved_at 2026-12-01T10:19:44+08:00))
- handeye/right: fx 271.79 fy 271.59 cx 324.52 cy 232.96 (camera_mounts.json (solved_at 2026-12-01T10:19:44+08:00))
- center_handeye/center: fx 269.87 fy 269.75 cx 318.50 cy 239.11 (camera_mounts.json (solved_at 2026-12-01T10:19:44+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 24 (of 1284 still frames) | 22 (of 1072 still frames) |
| board reprojection median / max | 0.35 / 0.48 px | 0.40 / 0.51 px |
| controller turned vs mean, median / max | 33 / 65 deg | 47 / 103 deg |
| 5 methods vs PARK, worst | 0.7 mm / 0.01 deg | 1.2 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.3 / 4.8 mm | 1.5 / 2.6 mm |
| ... with the numbers the episode carried | 10.7 / 24.7 mm | 16.3 / 45.0 mm |
| leave-one-out shift, max | 0.4 mm / 0.06 deg | 0.2 mm / 0.04 deg |
| vs the numbers the episode carried | 3.8 mm / 4.98 deg | 6.6 mm / 4.93 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[38.5, -22.2, -35.5] rotvec(deg)=[110.20, 24.66, 35.42]
- right: xyz(mm)=[-36.0, -31.5, -35.2] rotvec(deg)=[107.23, -21.17, -28.71]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-11.2, -1.7, 42.5] rotvec(deg)=[-72.75, 81.78, -71.01]; URDF camera_joint xyz [-0.011194, -0.001658, 0.042492] rpy [-0.023924, 0.161375, -0.140654]
- right: xyz(mm)=[-3.2, 4.8, 44.0] rotvec(deg)=[-75.88, 81.25, -69.75]; URDF camera_joint xyz [-0.003239, 0.004774, 0.043988] rpy [-0.045212, 0.191781, -0.113532]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 19 (of 1329 still frames) |
| board reprojection median / max | 0.37 / 0.51 px |
| head turned vs mean, median / max | 18 / 41 deg |
| 5 methods vs PARK, worst | 7.7 mm / 0.09 deg |
| board stays put in the world (median / max) | 1.1 / 2.0 mm |
| ... with the numbers the episode carried | 14.2 / 28.6 mm |
| leave-one-out shift, max | 0.6 mm / 0.12 deg |

tracker_hmd -> center: **xyz(mm)=[-2.1, 42.9, -107.4] rotvec(deg)=[119.63, 1.04, -0.65]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 56.2 mm / 2.26 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
