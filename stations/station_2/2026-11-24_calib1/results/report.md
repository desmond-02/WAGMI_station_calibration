# Station 02 camera extrinsics

Solved 2026-11-24T23:59:29+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_64_20261124_093434 | 773bd9a | L002, R002 | 235.122 s |
| center_wrist | ep_64_20261124_092622 | 773bd9a | L002, R002 | 341.358 s |

Lens per camera (as recorded):

- handeye/left: fx 270.15 fy 270.09 cx 325.89 cy 247.07 (camera_mounts.json (solved_at 2026-11-23T16:51:10+08:00))
- handeye/right: fx 271.09 fy 271.02 cx 326.43 cy 242.60 (camera_mounts.json (solved_at 2026-11-23T16:51:10+08:00))
- center_wrist/center: fx 270.76 fy 270.62 cx 314.24 cy 236.48 (camera_mounts.json (solved_at 2026-11-23T16:51:10+08:00))
- center_wrist/left: fx 270.15 fy 270.09 cx 325.89 cy 247.07 (camera_mounts.json (solved_at 2026-11-23T16:51:10+08:00))
- center_wrist/right: fx 271.09 fy 271.02 cx 326.43 cy 242.60 (camera_mounts.json (solved_at 2026-11-23T16:51:10+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.24-2 (git 5c282a9)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.24-2 (git 5c282a9)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 22 (of 1176 still frames) | 18 (of 1185 still frames) |
| board reprojection median / max | 0.38 / 0.48 px | 0.39 / 0.46 px |
| controller turned vs mean, median / max | 44 / 75 deg | 37 / 85 deg |
| 5 methods vs PARK, worst | 0.3 mm / 0.13 deg | 2.0 mm / 0.01 deg |
| board stays put in the world (median / max) | 1.6 / 4.1 mm | 1.1 / 2.8 mm |
| ... with the numbers the episode carried | 4.5 / 12.4 mm | 5.6 / 12.4 mm |
| leave-one-out shift, max | 0.3 mm / 0.05 deg | 0.2 mm / 0.15 deg |
| vs the numbers the episode carried | 1.3 mm / 2.92 deg | 1.9 mm / 3.82 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.7, -24.9, -37.5] rotvec(deg)=[110.16, 20.92, 30.96]
- right: xyz(mm)=[-39.6, -26.6, -32.7] rotvec(deg)=[105.12, -20.14, -34.01]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.0, 1.5, 42.9] rotvec(deg)=[-75.49, 79.39, -66.30]; URDF camera_joint xyz [-0.009048, 0.001508, 0.042864] rpy [-0.005176, 0.184122, -0.055605]
- right: xyz(mm)=[-5.6, 10.9, 43.5] rotvec(deg)=[-81.23, 79.13, -67.50]; URDF camera_joint xyz [-0.005578, 0.010895, 0.043536] rpy [-0.08187, 0.234428, -0.055694]

## Center camera (center + wrist on one board)

| | poses | tracker_hmd -> center | scatter median / max |
|---|---|---|---|
| via left | 29 | xyz(mm)=[1.9, 41.5, -107.1] rotvec(deg)=[119.83, -1.95, -0.38] | 3.1 / 51.0 mm, 0.50 deg |
| via right | 28 | xyz(mm)=[-0.5, 41.9, -108.3] rotvec(deg)=[119.43, -1.24, -0.48] | 1.8 / 26.7 mm, 0.44 deg |
| **both** | 57 | **xyz(mm)=[0.2, 41.9, -107.9] rotvec(deg)=[119.63, -1.60, -0.43]** | |

Left vs right estimate: 2.7 mm / 0.72 deg.
Vs the center numbers the episode carried: 56.1 mm / 1.67 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
