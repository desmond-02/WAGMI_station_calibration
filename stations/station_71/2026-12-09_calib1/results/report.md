# Station 71 camera extrinsics

Solved 2026-12-09T10:42:38+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_66_20261209_103054 | 12d7b4f | L071, R071 | 191.378 s |

Lens per camera (as recorded):

- handeye/left: fx 271.50 fy 271.40 cx 305.59 cy 255.37 (camera_mounts.json (solved_at 2026-12-08T16:46:09+08:00))
- handeye/right: fx 268.49 fy 268.30 cx 321.07 cy 240.46 (camera_mounts.json (solved_at 2026-12-09T10:29:46+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 20 (of 449 still frames) | 19 (of 451 still frames) |
| board reprojection median / max | 0.36 / 0.49 px | 0.43 / 0.51 px |
| controller turned vs mean, median / max | 53 / 105 deg | 38 / 83 deg |
| 5 methods vs PARK, worst | 3.6 mm / 0.06 deg | 2.0 mm / 0.03 deg |
| board stays put in the world (median / max) | 2.2 / 4.5 mm | 2.5 / 16.7 mm |
| ... with the numbers the episode carried | 4.9 / 11.3 mm | 3.3 / 19.4 mm |
| leave-one-out shift, max | 0.5 mm / 0.04 deg | 1.2 mm / 0.04 deg |
| vs the numbers the episode carried | 7.9 mm / 0.34 deg | 3.0 mm / 0.71 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.4, -24.8, -36.0] rotvec(deg)=[110.08, 21.83, 33.11]
- right: xyz(mm)=[-38.7, -30.2, -32.7] rotvec(deg)=[106.51, -21.41, -32.74]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.6, 0.6, 41.6] rotvec(deg)=[-74.17, 80.83, -67.69]; URDF camera_joint xyz [-0.009597, 0.000617, 0.04163] rpy [-0.003936, 0.180081, -0.089825]
- right: xyz(mm)=[-3.7, 8.1, 42.0] rotvec(deg)=[-79.00, 78.74, -68.06]; URDF camera_joint xyz [-0.003682, 0.008084, 0.041974] rpy [-0.064367, 0.204944, -0.061158]

## Center camera (used: kept unchanged)

Only the grippers changed, so the head camera's entry is taken **unchanged** from `2026-12-08_calib1` (solved 2026-12-08T18:44:02+08:00, handeye). Checked: same USB port, same head lens in this episode (fx 270.28 cx 311.80 cy 212.72).

tracker_hmd -> center: **xyz(mm)=[0.1, 40.2, -107.4] rotvec(deg)=[118.30, 0.33, 0.44]**

Vs the center this episode carried (what the station runs now): 0.0 mm / 0.00 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
