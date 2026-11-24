# Station 01 camera extrinsics

Solved 2026-11-25T00:00:49+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_93_20261124_183546 | 5c282a9 | L001, R001 | 310.61 s |
| center_wrist | ep_93_20261124_182755 | 5c282a9 | L001, R001 | 333.147 s |

Lens per camera (as recorded):

- handeye/left: fx 270.01 fy 269.87 cx 319.10 cy 251.30 (camera_mounts.json (solved_at 2026-11-24T18:18:48+08:00))
- handeye/right: fx 270.62 fy 270.45 cx 322.51 cy 215.81 (camera_mounts.json (solved_at 2026-11-24T18:18:48+08:00))
- center_wrist/center: fx 267.16 fy 267.01 cx 324.24 cy 238.52 (camera_mounts.json (solved_at 2026-11-24T18:18:48+08:00))
- center_wrist/left: fx 270.01 fy 269.87 cx 319.10 cy 251.30 (camera_mounts.json (solved_at 2026-11-24T18:18:48+08:00))
- center_wrist/right: fx 270.62 fy 270.45 cx 322.51 cy 215.81 (camera_mounts.json (solved_at 2026-11-24T18:18:48+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | **own**: this station's own (fingers + jaw-tip pivot, mcap_dataset/desmond_charuchorboard_calibration_episode/Nov_18_station_1/results/wrist_mount_left.json) | 7.6 mm / 1.03 deg | 8.7 mm |
| right | **own**: this station's own (fingers + jaw-tip pivot, mcap_dataset/desmond_charuchorboard_calibration_episode/Nov_18_station_1/results/wrist_mount_right.json) | 17.5 mm / 9.44 deg | 29.2 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 25 (of 700 still frames) | 28 (of 641 still frames) |
| board reprojection median / max | 0.39 / 0.66 px | 0.40 / 0.47 px |
| controller turned vs mean, median / max | 53 / 81 deg | 42 / 151 deg |
| 5 methods vs PARK, worst | 0.9 mm / 0.05 deg | 2.4 mm / 0.13 deg |
| board stays put in the world (median / max) | 3.4 / 6.1 mm | 6.7 / 18.8 mm |
| ... with the numbers the episode carried | 14.6 / 24.2 mm | 35.5 / 98.3 mm |
| leave-one-out shift, max | 0.5 mm / 0.08 deg | 0.7 mm / 0.19 deg |
| vs the numbers the episode carried | 3.0 mm / 3.92 deg | 12.4 mm / 12.05 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.6, -22.5, -35.8] rotvec(deg)=[109.21, 24.95, 33.14]
- right: xyz(mm)=[-48.2, -17.7, -32.1] rotvec(deg)=[102.77, -22.18, -47.80]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-8.1, 7.1, 42.2] rotvec(deg)=[-76.20, 79.79, -70.44]; URDF camera_joint xyz [-0.008051, 0.007084, 0.042165] rpy [-0.058555, 0.176427, -0.104528]
- right: xyz(mm)=[-2.6, 2.9, 42.4] rotvec(deg)=[-82.55, 78.00, -61.92]; URDF camera_joint xyz [-0.002616, 0.002885, 0.042414] rpy [-0.034149, 0.262761, 0.022542]

## Center camera (center + wrist on one board)

| | poses | tracker_hmd -> center | scatter median / max |
|---|---|---|---|
| via left | 30 | xyz(mm)=[-7.9, 37.6, -107.9] rotvec(deg)=[117.29, 2.02, 0.94] | 12.3 / 156.9 mm, 0.42 deg |
| via right | 25 | xyz(mm)=[-5.9, 45.0, -109.6] rotvec(deg)=[117.31, 1.74, 0.61] | 2.8 / 95.3 mm, 0.34 deg |
| **both** | 55 | **xyz(mm)=[-6.3, 43.7, -108.8] rotvec(deg)=[117.30, 1.89, 0.79]** | |

Left vs right estimate: 7.9 mm / 0.36 deg.
Vs the center numbers the episode carried: 58.1 mm / 2.49 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
