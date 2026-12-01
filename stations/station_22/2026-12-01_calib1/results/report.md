# Station 22 camera extrinsics

Solved 2026-12-01T11:04:26+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_67_20261201_102623 | 12d7b4f | L022, R022 | 263.406 s |
| center_handeye | ep_67_20261201_102623 | 12d7b4f | L022, R022 | 263.406 s |

Lens per camera (as recorded):

- handeye/left: fx 270.61 fy 270.53 cx 325.51 cy 234.05 (camera_mounts.json (solved_at 2026-12-01T09:58:52+08:00))
- handeye/right: fx 271.59 fy 271.55 cx 316.48 cy 243.19 (camera_mounts.json (solved_at 2026-12-01T09:58:52+08:00))
- center_handeye/center: fx 270.27 fy 270.12 cx 311.66 cy 225.55 (camera_mounts.json (solved_at 2026-12-01T09:58:52+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 24 (of 505 still frames) | 21 (of 528 still frames) |
| board reprojection median / max | 0.35 / 0.48 px | 0.36 / 0.46 px |
| controller turned vs mean, median / max | 46 / 112 deg | 44 / 78 deg |
| 5 methods vs PARK, worst | 0.9 mm / 0.03 deg | 0.6 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.9 / 9.3 mm | 1.1 / 3.5 mm |
| ... with the numbers the episode carried | 9.0 / 21.8 mm | 6.8 / 14.6 mm |
| leave-one-out shift, max | 0.6 mm / 0.09 deg | 0.2 mm / 0.04 deg |
| vs the numbers the episode carried | 2.5 mm / 3.08 deg | 2.8 mm / 2.10 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[35.1, -25.6, -35.7] rotvec(deg)=[107.26, 22.24, 30.38]
- right: xyz(mm)=[-37.6, -26.9, -34.6] rotvec(deg)=[105.45, -18.49, -32.23]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.2, 2.9, 41.2] rotvec(deg)=[-78.55, 80.50, -66.64]; URDF camera_joint xyz [-0.010226, 0.002933, 0.041154] rpy [-0.040598, 0.225035, -0.065066]
- right: xyz(mm)=[-5.6, 8.8, 45.4] rotvec(deg)=[-80.70, 80.62, -69.29]; URDF camera_joint xyz [-0.005589, 0.008763, 0.045364] rpy [-0.094195, 0.235118, -0.093216]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 19 (of 863 still frames) |
| board reprojection median / max | 0.39 / 0.49 px |
| head turned vs mean, median / max | 15 / 41 deg |
| 5 methods vs PARK, worst | 6.0 mm / 0.11 deg |
| board stays put in the world (median / max) | 1.1 / 2.2 mm |
| ... with the numbers the episode carried | 11.5 / 19.0 mm |
| leave-one-out shift, max | 4.2 mm / 0.27 deg |

tracker_hmd -> center: **xyz(mm)=[-2.2, 40.8, -107.1] rotvec(deg)=[116.50, 0.24, 0.22]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.1 mm / 1.95 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
