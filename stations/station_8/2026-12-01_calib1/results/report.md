# Station 08 camera extrinsics

Solved 2026-12-01T18:19:55+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_90_20261201_174801 | 12d7b4f | L008, R008 | 226.638 s |
| center_handeye | ep_90_20261201_174801 | 12d7b4f | L008, R008 | 226.638 s |

Lens per camera (as recorded):

- handeye/left: fx 270.42 fy 270.30 cx 324.88 cy 244.79 (camera_mounts.json (solved_at 2026-11-26T09:17:00+08:00))
- handeye/right: fx 271.23 fy 271.21 cx 316.70 cy 247.40 (camera_mounts.json (solved_at 2026-11-26T09:17:00+08:00))
- center_handeye/center: fx 270.05 fy 269.97 cx 318.58 cy 251.29 (camera_mounts.json (solved_at 2026-11-26T09:17:00+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 22 (of 340 still frames) | 23 (of 386 still frames) |
| board reprojection median / max | 0.41 / 0.49 px | 0.36 / 0.48 px |
| controller turned vs mean, median / max | 36 / 72 deg | 39 / 106 deg |
| 5 methods vs PARK, worst | 2.9 mm / 0.13 deg | 1.9 mm / 0.08 deg |
| board stays put in the world (median / max) | 1.7 / 5.3 mm | 1.4 / 3.5 mm |
| ... with the numbers the episode carried | 3.0 / 5.5 mm | 6.7 / 20.9 mm |
| leave-one-out shift, max | 0.4 mm / 0.07 deg | 0.3 mm / 0.04 deg |
| vs the numbers the episode carried | 2.0 mm / 0.98 deg | 3.1 mm / 3.01 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.8, -24.4, -35.6] rotvec(deg)=[110.33, 21.94, 31.43]
- right: xyz(mm)=[-37.4, -28.7, -33.1] rotvec(deg)=[106.23, -22.22, -31.38]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.4, 0.9, 41.5] rotvec(deg)=[-75.17, 79.41, -67.43]; URDF camera_joint xyz [-0.010373, 0.000872, 0.041516] rpy [-0.014374, 0.176088, -0.069282]
- right: xyz(mm)=[-5.3, 7.8, 43.2] rotvec(deg)=[-77.73, 79.82, -67.64]; URDF camera_joint xyz [-0.005267, 0.007828, 0.043222] rpy [-0.043902, 0.205167, -0.070488]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 17 (of 285 still frames) |
| board reprojection median / max | 0.45 / 0.55 px |
| head turned vs mean, median / max | 18 / 39 deg |
| 5 methods vs PARK, worst | 19.3 mm / 0.17 deg |
| board stays put in the world (median / max) | 1.5 / 4.2 mm |
| ... with the numbers the episode carried | 9.8 / 22.0 mm |
| leave-one-out shift, max | 0.7 mm / 0.14 deg |

tracker_hmd -> center: **xyz(mm)=[0.0, 39.9, -108.3] rotvec(deg)=[118.19, -0.34, -0.07]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.8 mm / 0.54 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
