# Station 17 camera extrinsics

Solved 2026-11-30T17:00:14+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_11_20261130_164426 | 12d7b4f | L017, R017 | 271.061 s |
| center_handeye | ep_11_20261130_164426 | 12d7b4f | L017, R017 | 271.061 s |

Lens per camera (as recorded):

- handeye/left: fx 270.10 fy 270.03 cx 330.58 cy 246.62 (camera_mounts.json (solved_at 2026-11-30T16:37:10+08:00))
- handeye/right: fx 270.80 fy 270.69 cx 317.27 cy 226.98 (camera_mounts.json (solved_at 2026-11-30T16:37:10+08:00))
- center_handeye/center: fx 270.83 fy 270.70 cx 316.21 cy 229.31 (camera_mounts.json (solved_at 2026-11-30T16:37:10+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 25 (of 572 still frames) | 26 (of 735 still frames) |
| board reprojection median / max | 0.35 / 0.51 px | 0.37 / 0.52 px |
| controller turned vs mean, median / max | 36 / 70 deg | 47 / 112 deg |
| 5 methods vs PARK, worst | 0.4 mm / 0.04 deg | 0.3 mm / 0.03 deg |
| board stays put in the world (median / max) | 1.2 / 6.8 mm | 1.2 / 3.8 mm |
| ... with the numbers the episode carried | 5.4 / 16.6 mm | 9.0 / 23.2 mm |
| leave-one-out shift, max | 0.4 mm / 0.04 deg | 0.4 mm / 0.03 deg |
| vs the numbers the episode carried | 4.2 mm / 2.39 deg | 2.6 mm / 2.25 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[35.3, -28.6, -36.1] rotvec(deg)=[109.31, 22.10, 28.65]
- right: xyz(mm)=[-40.3, -26.0, -30.2] rotvec(deg)=[104.51, -21.31, -36.31]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-7.7, 4.1, 39.9] rotvec(deg)=[-77.99, 77.94, -66.62]; URDF camera_joint xyz [-0.007717, 0.004127, 0.039862] rpy [-0.038767, 0.192951, -0.038066]
- right: xyz(mm)=[-6.6, 12.2, 41.6] rotvec(deg)=[-82.48, 77.55, -65.69]; URDF camera_joint xyz [-0.006643, 0.012214, 0.041562] rpy [-0.077656, 0.240136, -0.016001]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 16 (of 513 still frames) |
| board reprojection median / max | 0.41 / 0.71 px |
| head turned vs mean, median / max | 17 / 40 deg |
| 5 methods vs PARK, worst | 7.6 mm / 0.11 deg |
| board stays put in the world (median / max) | 1.0 / 3.0 mm |
| ... with the numbers the episode carried | 8.4 / 14.6 mm |
| leave-one-out shift, max | 1.3 mm / 0.29 deg |

tracker_hmd -> center: **xyz(mm)=[-0.5, 40.4, -107.8] rotvec(deg)=[115.72, 0.18, 0.94]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.5 mm / 2.70 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
