# Station 25 camera extrinsics

Solved 2026-12-01T11:58:52+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_97_20261201_114355 | 12d7b4f | L025, R025 | 263.892 s |
| center_handeye | ep_97_20261201_114355 | 12d7b4f | L025, R025 | 263.892 s |

Lens per camera (as recorded):

- handeye/left: fx 270.87 fy 270.66 cx 319.30 cy 234.58 (camera_mounts.json (solved_at 2026-12-01T11:18:13+08:00))
- handeye/right: fx 271.90 fy 271.91 cx 326.40 cy 251.73 (camera_mounts.json (solved_at 2026-12-01T11:18:13+08:00))
- center_handeye/center: fx 269.56 fy 269.54 cx 322.19 cy 217.15 (camera_mounts.json (solved_at 2026-12-01T11:30:22+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 25 (of 530 still frames) | 19 (of 335 still frames) |
| board reprojection median / max | 0.37 / 0.49 px | 0.38 / 0.51 px |
| controller turned vs mean, median / max | 34 / 100 deg | 40 / 95 deg |
| 5 methods vs PARK, worst | 0.3 mm / 0.04 deg | 0.9 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.3 / 2.7 mm | 1.2 / 4.5 mm |
| ... with the numbers the episode carried | 5.4 / 14.1 mm | 7.3 / 15.0 mm |
| leave-one-out shift, max | 0.2 mm / 0.03 deg | 0.4 mm / 0.05 deg |
| vs the numbers the episode carried | 2.0 mm / 2.18 deg | 3.0 mm / 2.59 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.7, -24.3, -35.6] rotvec(deg)=[108.76, 22.91, 31.74]
- right: xyz(mm)=[-37.5, -28.5, -33.6] rotvec(deg)=[106.42, -21.40, -31.58]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.4, 0.9, 41.6] rotvec(deg)=[-76.41, 80.43, -68.04]; URDF camera_joint xyz [-0.010442, 0.000927, 0.041567] rpy [-0.033087, 0.196354, -0.084255]
- right: xyz(mm)=[-5.1, 8.0, 43.7] rotvec(deg)=[-78.23, 79.70, -68.28]; URDF camera_joint xyz [-0.00507, 0.007975, 0.04372] rpy [-0.056748, 0.205886, -0.075398]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 23 (of 732 still frames) |
| board reprojection median / max | 0.37 / 0.48 px |
| head turned vs mean, median / max | 22 / 40 deg |
| 5 methods vs PARK, worst | 5.9 mm / 0.11 deg |
| board stays put in the world (median / max) | 0.9 / 3.6 mm |
| ... with the numbers the episode carried | 9.8 / 22.8 mm |
| leave-one-out shift, max | 1.0 mm / 0.11 deg |

tracker_hmd -> center: **xyz(mm)=[-1.7, 40.5, -110.3] rotvec(deg)=[118.08, 1.10, -0.82]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 57.9 mm / 1.89 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
