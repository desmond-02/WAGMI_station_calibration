# Station 03 camera extrinsics

Solved 2026-11-27T19:06:46+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_74_20261127_183509 | 773bd9a | L003, R003 | 190.51 s |
| center_wrist | ep_74_20261127_184508 | 773bd9a | L003, R003 | 293.735 s |

Lens per camera (as recorded):

- handeye/left: fx 269.63 fy 269.52 cx 319.35 cy 218.27 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- handeye/right: fx 270.54 fy 270.34 cx 293.83 cy 232.16 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- center_wrist/center: fx 270.15 fy 270.02 cx 320.99 cy 249.42 (camera_mounts.json (solved_at 2026-11-24T19:39:56+08:00))
- center_wrist/left: fx 269.63 fy 269.52 cx 319.35 cy 218.27 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))
- center_wrist/right: fx 270.54 fy 270.34 cx 293.83 cy 232.16 (camera_mounts.json (solved_at 2026-11-27T18:12:55+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (local checkout /home/robo/CodeSpace/eastworlds/WAGMI/src/tracker_device_description/urdf/tracker_hand.urdf.xacro) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (local checkout /home/robo/CodeSpace/eastworlds/WAGMI/src/tracker_device_description/urdf/tracker_hand.urdf.xacro) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 23 (of 429 still frames) | 21 (of 319 still frames) |
| board reprojection median / max | 0.38 / 0.48 px | 0.37 / 0.48 px |
| controller turned vs mean, median / max | 46 / 89 deg | 43 / 106 deg |
| 5 methods vs PARK, worst | 4.9 mm / 0.08 deg | 0.3 mm / 0.01 deg |
| board stays put in the world (median / max) | 3.1 / 6.2 mm | 1.3 / 3.3 mm |
| ... with the numbers the episode carried | 11.2 / 22.1 mm | 11.6 / 26.6 mm |
| leave-one-out shift, max | 0.4 mm / 0.14 deg | 0.2 mm / 0.05 deg |
| vs the numbers the episode carried | 6.2 mm / 3.39 deg | 3.8 mm / 6.23 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.3, -28.7, -34.1] rotvec(deg)=[107.61, 27.03, 32.78]
- right: xyz(mm)=[-38.3, -31.0, -33.2] rotvec(deg)=[104.71, -22.30, -32.19]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-7.8, 2.1, 37.9] rotvec(deg)=[-77.14, 80.96, -72.03]; URDF camera_joint xyz [-0.007812, 0.002075, 0.03787] rpy [-0.084902, 0.19008, -0.13314]
- right: xyz(mm)=[-3.1, 7.3, 42.1] rotvec(deg)=[-78.95, 80.38, -66.20]; URDF camera_joint xyz [-0.003147, 0.007294, 0.042098] rpy [-0.040114, 0.230002, -0.058058]

## Center camera (center + wrist on one board)

| | poses | tracker_hmd -> center | scatter median / max |
|---|---|---|---|
| via left | 32 | xyz(mm)=[-7.0, 38.0, -110.5] rotvec(deg)=[116.18, 2.00, 0.07] | 7.6 / 68.6 mm, 0.70 deg |
| via right | 29 | xyz(mm)=[-3.1, 39.3, -108.5] rotvec(deg)=[116.52, 1.05, -0.19] | 2.4 / 6.5 mm, 0.42 deg |
| **both** | 61 | **xyz(mm)=[-4.2, 39.0, -109.1] rotvec(deg)=[116.34, 1.55, -0.05]** | |

Left vs right estimate: 4.6 mm / 0.89 deg.
Vs the center numbers the episode carried: 56.3 mm / 2.76 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
