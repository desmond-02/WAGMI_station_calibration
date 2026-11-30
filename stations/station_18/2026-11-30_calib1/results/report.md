# Station 18 camera extrinsics

Solved 2026-11-30T17:24:01+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_20_20261130_171039 | 12d7b4f | L018, R018 | 246.629 s |
| center_handeye | ep_20_20261130_171039 | 12d7b4f | L018, R018 | 246.629 s |

Lens per camera (as recorded):

- handeye/left: fx 270.24 fy 270.19 cx 320.63 cy 228.11 (camera_mounts.json (solved_at 2026-11-30T17:01:46+08:00))
- handeye/right: fx 270.87 fy 270.61 cx 322.54 cy 233.65 (camera_mounts.json (solved_at 2026-11-30T17:01:46+08:00))
- center_handeye/center: fx 270.05 fy 269.88 cx 323.74 cy 250.56 (camera_mounts.json (solved_at 2026-11-30T17:01:46+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 25 (of 534 still frames) | 22 (of 444 still frames) |
| board reprojection median / max | 0.39 / 0.74 px | 0.40 / 0.53 px |
| controller turned vs mean, median / max | 38 / 74 deg | 45 / 105 deg |
| 5 methods vs PARK, worst | 0.2 mm / 0.07 deg | 0.1 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.4 / 3.7 mm | 1.2 / 3.5 mm |
| ... with the numbers the episode carried | 13.7 / 33.8 mm | 5.8 / 15.2 mm |
| leave-one-out shift, max | 0.3 mm / 0.04 deg | 0.4 mm / 0.03 deg |
| vs the numbers the episode carried | 5.2 mm / 5.85 deg | 1.5 mm / 3.32 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[39.2, -20.8, -35.5] rotvec(deg)=[109.32, 26.18, 35.41]
- right: xyz(mm)=[-39.6, -28.1, -32.6] rotvec(deg)=[107.40, -17.15, -34.28]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-11.9, -2.8, 43.2] rotvec(deg)=[-73.67, 81.99, -72.27]; URDF camera_joint xyz [-0.011868, -0.002837, 0.043168] rpy [-0.047741, 0.166367, -0.154466]
- right: xyz(mm)=[-4.6, 10.0, 42.8] rotvec(deg)=[-81.93, 77.72, -71.20]; URDF camera_joint xyz [-0.004622, 0.010049, 0.042765] rpy [-0.133665, 0.209653, -0.08085]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 17 (of 455 still frames) |
| board reprojection median / max | 0.34 / 0.61 px |
| head turned vs mean, median / max | 18 / 49 deg |
| 5 methods vs PARK, worst | 2.0 mm / 0.22 deg |
| board stays put in the world (median / max) | 1.2 / 2.7 mm |
| ... with the numbers the episode carried | 11.0 / 26.1 mm |
| leave-one-out shift, max | 1.6 mm / 0.17 deg |

tracker_hmd -> center: **xyz(mm)=[2.1, 39.0, -109.0] rotvec(deg)=[116.71, -0.16, 0.07]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 56.0 mm / 1.63 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
