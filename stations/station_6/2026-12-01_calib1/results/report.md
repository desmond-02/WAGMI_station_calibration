# Station 06 camera extrinsics

Solved 2026-12-01T17:37:25+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_83_20261201_165944 | 12d7b4f | L006, R006 | 220.924 s |
| center_handeye | ep_83_20261201_165944 | 12d7b4f | L006, R006 | 220.924 s |

Lens per camera (as recorded):

- handeye/left: fx 270.36 fy 270.27 cx 334.54 cy 246.78 (camera_mounts.json (solved_at 2026-11-25T10:03:01+08:00))
- handeye/right: fx 270.55 fy 270.54 cx 326.16 cy 255.52 (camera_mounts.json (solved_at 2026-11-25T10:03:01+08:00))
- center_handeye/center: fx 270.31 fy 270.15 cx 323.12 cy 220.91 (camera_mounts.json (solved_at 2026-11-25T10:03:01+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 21 (of 408 still frames) | 19 (of 458 still frames) |
| board reprojection median / max | 0.37 / 1.32 px | 0.35 / 0.48 px |
| controller turned vs mean, median / max | 39 / 105 deg | 39 / 67 deg |
| 5 methods vs PARK, worst | 9.8 mm / 0.21 deg | 0.3 mm / 0.04 deg |
| board stays put in the world (median / max) | 2.2 / 5.9 mm | 1.0 / 2.4 mm |
| ... with the numbers the episode carried | 3.9 / 9.6 mm | 11.3 / 25.4 mm |
| leave-one-out shift, max | 0.4 mm / 0.27 deg | 0.3 mm / 0.07 deg |
| vs the numbers the episode carried | 3.1 mm / 1.83 deg | 3.9 mm / 3.35 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.1, -26.4, -34.9] rotvec(deg)=[109.46, 22.96, 30.66]
- right: xyz(mm)=[-37.0, -29.3, -33.7] rotvec(deg)=[106.24, -18.83, -30.46]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.6, 2.3, 40.0] rotvec(deg)=[-76.59, 79.16, -68.00]; URDF camera_joint xyz [-0.009578, 0.002285, 0.03996] rpy [-0.036623, 0.185126, -0.069665]
- right: xyz(mm)=[-4.8, 7.1, 43.5] rotvec(deg)=[-78.86, 81.27, -70.12]; URDF camera_joint xyz [-0.004806, 0.007054, 0.043547] rpy [-0.082281, 0.219393, -0.112358]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 14 (of 202 still frames) |
| board reprojection median / max | 0.40 / 0.86 px |
| head turned vs mean, median / max | 20 / 41 deg |
| 5 methods vs PARK, worst | 19.2 mm / 0.14 deg |
| board stays put in the world (median / max) | 1.5 / 2.4 mm |
| ... with the numbers the episode carried | 9.4 / 21.5 mm |
| leave-one-out shift, max | 2.5 mm / 0.23 deg |

tracker_hmd -> center: **xyz(mm)=[-3.7, 40.0, -108.2] rotvec(deg)=[118.02, 1.76, -0.04]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.9 mm / 2.20 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
