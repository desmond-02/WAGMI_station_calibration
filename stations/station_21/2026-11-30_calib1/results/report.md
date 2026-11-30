# Station 21 camera extrinsics

Solved 2026-11-30T18:38:11+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_84_20261130_182514 | 12d7b4f | L021, R021 | 214.739 s |
| center_handeye | ep_84_20261130_182514 | 12d7b4f | L021, R021 | 214.739 s |

Lens per camera (as recorded):

- handeye/left: fx 270.81 fy 270.73 cx 320.21 cy 255.07 (camera_mounts.json (solved_at 2026-11-30T18:18:30+08:00))
- handeye/right: fx 269.74 fy 269.57 cx 329.65 cy 241.62 (camera_mounts.json (solved_at 2026-11-30T18:18:30+08:00))
- center_handeye/center: fx 269.85 fy 269.75 cx 323.81 cy 235.88 (camera_mounts.json (solved_at 2026-11-30T18:18:30+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 17 (of 197 still frames) | 23 (of 277 still frames) |
| board reprojection median / max | 0.41 / 0.51 px | 0.44 / 0.55 px |
| controller turned vs mean, median / max | 34 / 99 deg | 44 / 153 deg |
| 5 methods vs PARK, worst | 2.5 mm / 0.03 deg | 0.5 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.8 / 8.4 mm | 1.7 / 5.6 mm |
| ... with the numbers the episode carried | 5.0 / 18.3 mm | 8.8 / 23.2 mm |
| leave-one-out shift, max | 0.3 mm / 0.14 deg | 0.2 mm / 0.08 deg |
| vs the numbers the episode carried | 3.1 mm / 2.25 deg | 3.9 mm / 2.74 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.4, -24.1, -34.6] rotvec(deg)=[109.85, 22.95, 32.67]
- right: xyz(mm)=[-36.6, -29.1, -32.9] rotvec(deg)=[106.06, -21.26, -31.13]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.8, 0.0, 40.8] rotvec(deg)=[-74.83, 80.41, -68.59]; URDF camera_joint xyz [-0.010789, 4.1e-05, 0.040777] rpy [-0.021935, 0.177964, -0.093766]
- right: xyz(mm)=[-5.5, 7.1, 42.9] rotvec(deg)=[-78.14, 80.36, -68.19]; URDF camera_joint xyz [-0.00551, 0.007051, 0.042947] rpy [-0.0539, 0.212214, -0.081867]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 16 (of 248 still frames) |
| board reprojection median / max | 0.39 / 0.49 px |
| head turned vs mean, median / max | 16 / 40 deg |
| 5 methods vs PARK, worst | 4.8 mm / 0.25 deg |
| board stays put in the world (median / max) | 1.4 / 2.6 mm |
| ... with the numbers the episode carried | 7.9 / 21.7 mm |
| leave-one-out shift, max | 1.5 mm / 0.31 deg |

tracker_hmd -> center: **xyz(mm)=[2.0, 38.6, -109.3] rotvec(deg)=[114.55, 1.64, 0.19]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 56.2 mm / 4.21 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
