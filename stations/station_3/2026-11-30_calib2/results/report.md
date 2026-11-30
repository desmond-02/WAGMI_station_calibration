# Station 03 camera extrinsics

Solved 2026-11-30T10:28:34+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_74_20261130_100935 | 12d7b4f | L003, R003 | 300.437 s |
| center_wrist | ep_74_20261127_184508 | 773bd9a | L003, R003 | 293.735 s |
| center_handeye | ep_74_20261130_100935 | 12d7b4f | L003, R003 | 300.437 s |

Lens per camera (as recorded):

- handeye/left: fx 269.63 fy 269.52 cx 319.35 cy 218.27 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- handeye/right: fx 270.54 fy 270.34 cx 293.83 cy 232.16 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- center_wrist/center: fx 270.15 fy 270.02 cx 320.99 cy 249.42 (camera_mounts.json (solved_at 2026-11-24T19:39:56+08:00))
- center_wrist/left: fx 269.63 fy 269.52 cx 319.35 cy 218.27 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- center_wrist/right: fx 270.54 fy 270.34 cx 293.83 cy 232.16 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- center_handeye/center: fx 270.15 fy 270.02 cx 320.99 cy 249.42 (camera_mounts.json (solved_at 2026-11-24T19:39:56+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 23 (of 373 still frames) | 22 (of 307 still frames) |
| board reprojection median / max | 0.36 / 0.44 px | 0.38 / 0.51 px |
| controller turned vs mean, median / max | 48 / 80 deg | 49 / 99 deg |
| 5 methods vs PARK, worst | 2.2 mm / 0.05 deg | 0.7 mm / 0.04 deg |
| board stays put in the world (median / max) | 2.6 / 4.7 mm | 1.7 / 5.9 mm |
| ... with the numbers the episode carried | 13.7 / 20.7 mm | 10.4 / 34.8 mm |
| leave-one-out shift, max | 0.4 mm / 0.08 deg | 0.5 mm / 0.04 deg |
| vs the numbers the episode carried | 2.2 mm / 4.90 deg | 7.9 mm / 4.07 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.5, -26.6, -36.4] rotvec(deg)=[108.92, 26.35, 32.76]
- right: xyz(mm)=[-36.4, -33.4, -35.1] rotvec(deg)=[105.43, -21.58, -29.47]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-8.1, 1.4, 40.9] rotvec(deg)=[-75.97, 80.28, -71.67]; URDF camera_joint xyz [-0.008051, 0.001401, 0.040893] rpy [-0.068905, 0.173437, -0.12405]
- right: xyz(mm)=[-1.7, 4.0, 42.9] rotvec(deg)=[-77.06, 82.04, -67.89]; URDF camera_joint xyz [-0.001701, 0.004006, 0.04292] rpy [-0.036242, 0.2203, -0.098899]

## Center camera (used: hand-eye on the headset alone)

### Center + wrist on one board

| | poses | tracker_hmd -> center | scatter median / max |
|---|---|---|---|
| via left | 32 | xyz(mm)=[-5.1, 40.8, -105.9] rotvec(deg)=[117.37, 1.58, -0.04] | 8.3 / 68.1 mm, 0.79 deg |
| via right | 29 | xyz(mm)=[1.3, 44.4, -111.0] rotvec(deg)=[117.55, -1.45, 0.34] | 4.1 / 8.9 mm, 0.71 deg |
| **both** | 61 | **xyz(mm)=[-1.3, 43.4, -110.1] rotvec(deg)=[117.46, 0.14, 0.14]** | |

Left vs right estimate: 9.0 mm / 2.55 deg.

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 17 (of 277 still frames) |
| board reprojection median / max | 0.40 / 0.52 px |
| head turned vs mean, median / max | 22 / 74 deg |
| 5 methods vs PARK, worst | 5.4 mm / 0.25 deg |
| board stays put in the world (median / max) | 1.5 / 4.0 mm |
| ... with the numbers the episode carried | 8.0 / 22.2 mm |
| leave-one-out shift, max | 2.3 mm / 0.52 deg |

tracker_hmd -> center: **xyz(mm)=[-1.5, 40.5, -109.4] rotvec(deg)=[116.52, 0.58, -0.49]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.

Hand-eye vs center + wrist: 3.1 mm / 1.14 deg.
Vs the center numbers the episode carried: 57.0 mm / 2.19 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
