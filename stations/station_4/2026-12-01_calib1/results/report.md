# Station 04 camera extrinsics

Solved 2026-12-01T16:53:00+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_62_20261201_163021 | 12d7b4f | L004, R004 | 293.248 s |
| center_handeye | ep_62_20261201_163021 | 12d7b4f | L004, R004 | 293.248 s |

Lens per camera (as recorded):

- handeye/left: fx 268.76 fy 268.74 cx 316.83 cy 227.33 (camera_mounts.json (solved_at 2026-12-01T15:32:39+08:00))
- handeye/right: fx 269.32 fy 269.26 cx 325.64 cy 235.42 (camera_mounts.json (solved_at 2026-12-01T15:32:39+08:00))
- center_handeye/center: fx 270.99 fy 270.78 cx 316.62 cy 204.13 (camera_mounts.json (solved_at 2026-12-01T15:32:39+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 18 (of 191 still frames) | 18 (of 191 still frames) |
| board reprojection median / max | 0.41 / 0.89 px | 0.39 / 0.52 px |
| controller turned vs mean, median / max | 61 / 165 deg | 49 / 98 deg |
| 5 methods vs PARK, worst | 1.5 mm / 0.08 deg | 5.4 mm / 0.06 deg |
| board stays put in the world (median / max) | 2.6 / 10.8 mm | 1.2 / 4.8 mm |
| ... with the numbers the episode carried | 8.4 / 15.5 mm | 6.3 / 12.4 mm |
| leave-one-out shift, max | 0.7 mm / 0.08 deg | 0.4 mm / 0.07 deg |
| vs the numbers the episode carried | 1.5 mm / 2.49 deg | 0.3 mm / 2.06 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.8, -25.8, -38.0] rotvec(deg)=[110.97, 23.46, 31.87]
- right: xyz(mm)=[-39.3, -26.3, -32.7] rotvec(deg)=[106.54, -21.76, -34.32]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-7.7, 1.0, 42.7] rotvec(deg)=[-74.52, 78.99, -69.16]; URDF camera_joint xyz [-0.007685, 0.001029, 0.042673] rpy [-0.027332, 0.157313, -0.08559]
- right: xyz(mm)=[-5.9, 10.8, 43.7] rotvec(deg)=[-79.90, 77.42, -67.47]; URDF camera_joint xyz [-0.005871, 0.010833, 0.0437] rpy [-0.070066, 0.20368, -0.038522]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 17 (of 303 still frames) |
| board reprojection median / max | 0.44 / 0.50 px |
| head turned vs mean, median / max | 16 / 46 deg |
| 5 methods vs PARK, worst | 8.9 mm / 0.45 deg |
| board stays put in the world (median / max) | 1.5 / 4.2 mm |
| ... with the numbers the episode carried | 7.1 / 17.3 mm |
| leave-one-out shift, max | 2.8 mm / 0.34 deg |

tracker_hmd -> center: **xyz(mm)=[0.8, 40.5, -106.6] rotvec(deg)=[118.42, 0.36, 0.52]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 54.4 mm / 1.04 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
