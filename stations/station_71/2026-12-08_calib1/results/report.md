# Station 71 camera extrinsics

Solved 2026-12-08T18:44:02+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_66_20261208_165038 | 12d7b4f | L071, R071 | 160.93 s |

Lens per camera (as recorded):

- handeye/left: fx 271.50 fy 271.40 cx 305.59 cy 255.37 (camera_mounts.json (solved_at 2026-12-08T16:46:09+08:00))
- handeye/right: fx 268.64 fy 268.49 cx 321.25 cy 239.89 (camera_mounts.json (solved_at 2026-12-08T16:46:09+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 17 (of 289 still frames) | 18 (of 238 still frames) |
| board reprojection median / max | 0.35 / 0.49 px | 0.40 / 0.52 px |
| controller turned vs mean, median / max | 56 / 119 deg | 58 / 108 deg |
| 5 methods vs PARK, worst | 5.3 mm / 0.05 deg | 1.5 mm / 0.04 deg |
| board stays put in the world (median / max) | 3.7 / 41.0 mm | 1.8 / 3.8 mm |
| ... with the numbers the episode carried | 2.5 / 49.4 mm | 9.1 / 15.5 mm |
| leave-one-out shift, max | 7.7 mm / 0.04 deg | 0.6 mm / 0.03 deg |
| vs the numbers the episode carried | 7.7 mm / 0.59 deg | 3.2 mm / 2.68 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[38.4, -32.3, -38.1] rotvec(deg)=[110.20, 21.70, 32.75]
- right: xyz(mm)=[-39.0, -27.9, -34.6] rotvec(deg)=[106.55, -22.07, -33.23]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-2.7, 3.4, 39.2] rotvec(deg)=[-74.31, 80.52, -67.50]; URDF camera_joint xyz [-0.002661, 0.003447, 0.039179] rpy [-0.003884, 0.179008, -0.084005]
- right: xyz(mm)=[-4.1, 9.3, 44.7] rotvec(deg)=[-78.97, 78.19, -67.53]; URDF camera_joint xyz [-0.004133, 0.009265, 0.044706] rpy [-0.059169, 0.20154, -0.049282]

## Center camera (used: kept unchanged)

Only the grippers changed, so the head camera's entry is taken **unchanged** from `2026-12-07_calib1` (solved 2026-12-07T13:25:57+08:00, handeye). Checked: same USB port, same head lens in this episode (fx 270.28 cx 311.80 cy 212.72).

tracker_hmd -> center: **xyz(mm)=[0.1, 40.2, -107.4] rotvec(deg)=[118.30, 0.33, 0.44]**

Vs the center this episode carried (what the station runs now): 0.0 mm / 0.00 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
