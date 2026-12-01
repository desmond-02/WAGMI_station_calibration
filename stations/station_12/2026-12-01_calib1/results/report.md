# Station 12 camera extrinsics

Solved 2026-12-01T19:03:14+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_88_20261201_183503 | 12d7b4f | L012, R012 | 193.783 s |
| center_handeye | ep_88_20261201_183503 | 12d7b4f | L012, R012 | 193.783 s |

Lens per camera (as recorded):

- handeye/left: fx 270.61 fy 270.57 cx 320.95 cy 244.93 (camera_mounts.json (solved_at 2026-11-27T09:37:22+08:00))
- handeye/right: fx 269.46 fy 269.35 cx 319.36 cy 241.78 (camera_mounts.json (solved_at 2026-11-27T09:37:22+08:00))
- center_handeye/center: fx 269.81 fy 269.72 cx 314.03 cy 230.60 (camera_mounts.json (solved_at 2026-11-27T09:37:22+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 20 (of 261 still frames) | 23 (of 444 still frames) |
| board reprojection median / max | 0.37 / 0.52 px | 0.34 / 0.53 px |
| controller turned vs mean, median / max | 44 / 66 deg | 45 / 128 deg |
| 5 methods vs PARK, worst | 3.0 mm / 0.02 deg | 1.7 mm / 0.06 deg |
| board stays put in the world (median / max) | 1.3 / 3.7 mm | 1.4 / 5.3 mm |
| ... with the numbers the episode carried | 5.7 / 14.6 mm | 13.0 / 25.1 mm |
| leave-one-out shift, max | 0.5 mm / 0.08 deg | 0.3 mm / 0.04 deg |
| vs the numbers the episode carried | 3.8 mm / 2.29 deg | 3.7 mm / 4.54 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.4, -21.6, -35.7] rotvec(deg)=[111.59, 21.65, 32.78]
- right: xyz(mm)=[-36.2, -27.6, -31.6] rotvec(deg)=[107.51, -24.16, -31.82]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-12.5, -0.0, 43.2] rotvec(deg)=[-73.11, 79.66, -67.81]; URDF camera_joint xyz [-0.012484, -3.7e-05, 0.043191] rpy [0.004129, 0.156521, -0.081501]
- right: xyz(mm)=[-7.4, 7.8, 42.6] rotvec(deg)=[-76.42, 78.01, -67.26]; URDF camera_joint xyz [-0.007376, 0.007751, 0.042632] rpy [-0.028674, 0.174773, -0.049336]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 17 (of 309 still frames) |
| board reprojection median / max | 0.39 / 0.53 px |
| head turned vs mean, median / max | 20 / 52 deg |
| 5 methods vs PARK, worst | 19.0 mm / 0.08 deg |
| board stays put in the world (median / max) | 1.0 / 2.5 mm |
| ... with the numbers the episode carried | 10.6 / 16.0 mm |
| leave-one-out shift, max | 1.5 mm / 0.16 deg |

tracker_hmd -> center: **xyz(mm)=[-2.2, 40.5, -107.4] rotvec(deg)=[117.90, 0.48, 1.02]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.2 mm / 1.29 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
