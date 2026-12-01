# Station 05 camera extrinsics

Solved 2026-12-01T17:20:54+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_63_20261201_164232 | 12d7b4f | L005, R005 | 261.132 s |
| center_handeye | ep_63_20261201_164232 | 12d7b4f | L005, R005 | 261.132 s |

Lens per camera (as recorded):

- handeye/left: fx 269.51 fy 269.46 cx 305.66 cy 245.80 (camera_mounts.json (solved_at 2026-12-01T15:19:52+08:00))
- handeye/right: fx 270.13 fy 270.13 cx 322.33 cy 246.28 (camera_mounts.json (solved_at 2026-12-01T15:19:52+08:00))
- center_handeye/center: fx 270.14 fy 269.98 cx 319.41 cy 227.76 (camera_mounts.json (solved_at 2026-12-01T15:19:52+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 21 (of 233 still frames) | 18 (of 238 still frames) |
| board reprojection median / max | 0.37 / 0.66 px | 0.42 / 0.47 px |
| controller turned vs mean, median / max | 51 / 125 deg | 55 / 98 deg |
| 5 methods vs PARK, worst | 2.5 mm / 0.14 deg | 3.1 mm / 0.13 deg |
| board stays put in the world (median / max) | 2.5 / 5.1 mm | 3.1 / 10.2 mm |
| ... with the numbers the episode carried | 7.4 / 14.8 mm | 25.0 / 43.5 mm |
| leave-one-out shift, max | 0.5 mm / 0.12 deg | 0.7 mm / 0.12 deg |
| vs the numbers the episode carried | 3.2 mm / 2.50 deg | 7.6 mm / 5.89 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.0, -22.2, -35.8] rotvec(deg)=[109.63, 23.16, 32.84]
- right: xyz(mm)=[-34.5, -30.2, -37.0] rotvec(deg)=[106.47, -22.06, -27.48]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-11.7, -0.2, 42.8] rotvec(deg)=[-74.92, 80.62, -68.78]; URDF camera_joint xyz [-0.011735, -0.000194, 0.042802] rpy [-0.024784, 0.180315, -0.098057]
- right: xyz(mm)=[-4.2, 4.0, 46.4] rotvec(deg)=[-74.85, 82.56, -68.87]; URDF camera_joint xyz [-0.004184, 0.004007, 0.046378] rpy [-0.022299, 0.199809, -0.120171]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 18 (of 233 still frames) |
| board reprojection median / max | 0.40 / 0.60 px |
| head turned vs mean, median / max | 15 / 48 deg |
| 5 methods vs PARK, worst | 2.1 mm / 0.36 deg |
| board stays put in the world (median / max) | 2.0 / 7.1 mm |
| ... with the numbers the episode carried | 9.3 / 15.2 mm |
| leave-one-out shift, max | 3.0 mm / 0.17 deg |

tracker_hmd -> center: **xyz(mm)=[0.5, 38.7, -112.0] rotvec(deg)=[117.66, -1.70, -0.49]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 58.8 mm / 1.12 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
