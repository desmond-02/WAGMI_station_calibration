# Station 10 camera extrinsics

Solved 2026-12-01T18:51:09+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_73_20261201_181138 | 12d7b4f | L010, R010 | 243.601 s |
| center_handeye | ep_73_20261201_181138 | 12d7b4f | L010, R010 | 243.601 s |

Lens per camera (as recorded):

- handeye/left: fx 268.79 fy 268.64 cx 314.70 cy 248.11 (camera_mounts.json (solved_at 2026-11-27T09:03:13+08:00))
- handeye/right: fx 270.44 fy 270.29 cx 314.22 cy 246.58 (camera_mounts.json (solved_at 2026-11-27T09:03:13+08:00))
- center_handeye/center: fx 269.88 fy 269.73 cx 323.52 cy 239.98 (camera_mounts.json (solved_at 2026-11-27T09:03:13+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 24 (of 490 still frames) | 19 (of 434 still frames) |
| board reprojection median / max | 0.35 / 0.45 px | 0.33 / 0.41 px |
| controller turned vs mean, median / max | 32 / 85 deg | 40 / 86 deg |
| 5 methods vs PARK, worst | 2.1 mm / 0.03 deg | 0.6 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.7 / 6.3 mm | 0.7 / 1.7 mm |
| ... with the numbers the episode carried | 7.8 / 22.5 mm | 6.5 / 13.5 mm |
| leave-one-out shift, max | 0.3 mm / 0.08 deg | 0.3 mm / 0.03 deg |
| vs the numbers the episode carried | 2.7 mm / 3.69 deg | 3.2 mm / 3.61 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.9, -24.6, -34.9] rotvec(deg)=[107.03, 23.49, 30.60]
- right: xyz(mm)=[-36.9, -27.5, -31.3] rotvec(deg)=[105.74, -23.84, -32.03]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.5, 0.7, 40.8] rotvec(deg)=[-78.77, 80.53, -67.86]; URDF camera_joint xyz [-0.010533, 0.000719, 0.040793] rpy [-0.05684, 0.221829, -0.078924]
- right: xyz(mm)=[-7.2, 8.5, 42.2] rotvec(deg)=[-77.54, 79.33, -66.04]; URDF camera_joint xyz [-0.007165, 0.008461, 0.042244] rpy [-0.024681, 0.205398, -0.04745]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 16 (of 310 still frames) |
| board reprojection median / max | 0.35 / 0.44 px |
| head turned vs mean, median / max | 20 / 43 deg |
| 5 methods vs PARK, worst | 16.0 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.2 / 4.0 mm |
| ... with the numbers the episode carried | 9.1 / 16.8 mm |
| leave-one-out shift, max | 2.4 mm / 0.20 deg |

tracker_hmd -> center: **xyz(mm)=[1.8, 38.8, -110.8] rotvec(deg)=[115.96, -0.55, -2.43]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 57.7 mm / 3.22 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
