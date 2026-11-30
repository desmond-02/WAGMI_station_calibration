# Station 15 camera extrinsics

Solved 2026-11-30T16:10:27+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_24_20261130_155352 | 12d7b4f | L015, R015 | 252.699 s |
| center_handeye | ep_24_20261130_155352 | 12d7b4f | L015, R015 | 252.699 s |

Lens per camera (as recorded):

- handeye/left: fx 270.95 fy 270.79 cx 316.87 cy 235.34 (camera_mounts.json (solved_at 2026-11-30T15:46:18+08:00))
- handeye/right: fx 270.67 fy 270.44 cx 328.86 cy 237.59 (camera_mounts.json (solved_at 2026-11-30T15:46:18+08:00))
- center_handeye/center: fx 268.83 fy 268.67 cx 317.67 cy 239.38 (camera_mounts.json (solved_at 2026-11-30T15:46:18+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 22 (of 652 still frames) | 20 (of 492 still frames) |
| board reprojection median / max | 0.36 / 0.47 px | 0.39 / 0.58 px |
| controller turned vs mean, median / max | 50 / 91 deg | 46 / 123 deg |
| 5 methods vs PARK, worst | 0.3 mm / 0.02 deg | 0.8 mm / 0.02 deg |
| board stays put in the world (median / max) | 1.0 / 3.8 mm | 1.1 / 5.1 mm |
| ... with the numbers the episode carried | 5.2 / 8.7 mm | 4.8 / 15.4 mm |
| leave-one-out shift, max | 0.3 mm / 0.04 deg | 0.3 mm / 0.03 deg |
| vs the numbers the episode carried | 1.9 mm / 1.73 deg | 1.4 mm / 1.54 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.8, -23.4, -36.3] rotvec(deg)=[109.81, 22.79, 31.75]
- right: xyz(mm)=[-39.1, -27.6, -33.6] rotvec(deg)=[106.38, -19.96, -32.82]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.7, 0.5, 42.6] rotvec(deg)=[-75.50, 79.79, -68.20]; URDF camera_joint xyz [-0.01072, 0.000545, 0.042627] rpy [-0.025909, 0.179851, -0.081122]
- right: xyz(mm)=[-4.8, 9.8, 43.9] rotvec(deg)=[-79.90, 79.10, -68.90]; URDF camera_joint xyz [-0.004792, 0.009752, 0.043906] rpy [-0.083081, 0.213776, -0.073087]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 20 (of 399 still frames) |
| board reprojection median / max | 0.39 / 0.61 px |
| head turned vs mean, median / max | 15 / 35 deg |
| 5 methods vs PARK, worst | 8.9 mm / 0.21 deg |
| board stays put in the world (median / max) | 0.9 / 3.8 mm |
| ... with the numbers the episode carried | 7.0 / 18.0 mm |
| leave-one-out shift, max | 1.2 mm / 0.26 deg |

tracker_hmd -> center: **xyz(mm)=[1.2, 41.2, -107.3] rotvec(deg)=[117.43, -1.10, 0.51]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.3 mm / 0.83 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
