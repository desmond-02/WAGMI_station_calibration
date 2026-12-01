# Station 09 camera extrinsics

Solved 2026-12-01T18:33:40+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_96_20261201_175929 | 12d7b4f | L009, R009 | 239.197 s |
| center_handeye | ep_96_20261201_175929 | 12d7b4f | L009, R009 | 239.197 s |

Lens per camera (as recorded):

- handeye/left: fx 271.30 fy 271.34 cx 314.30 cy 245.31 (camera_mounts.json (solved_at 2026-12-01T16:51:32+08:00))
- handeye/right: fx 271.93 fy 271.79 cx 322.47 cy 253.21 (camera_mounts.json (solved_at 2026-12-01T16:51:32+08:00))
- center_handeye/center: fx 269.67 fy 269.57 cx 322.74 cy 249.38 (camera_mounts.json (solved_at 2026-12-01T16:51:32+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 21 (of 216 still frames) | 15 (of 130 still frames) |
| board reprojection median / max | 0.43 / 0.98 px | 0.35 / 0.79 px |
| controller turned vs mean, median / max | 49 / 109 deg | 39 / 130 deg |
| 5 methods vs PARK, worst | 4.0 mm / 0.09 deg | 13.8 mm / 0.39 deg |
| board stays put in the world (median / max) | 2.1 / 4.6 mm | 2.5 / 8.3 mm |
| ... with the numbers the episode carried | 11.2 / 17.9 mm | 13.2 / 30.4 mm |
| leave-one-out shift, max | 0.3 mm / 0.07 deg | 2.4 mm / 0.14 deg |
| vs the numbers the episode carried | 3.3 mm / 3.13 deg | 5.3 mm / 3.22 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.5, -28.1, -36.7] rotvec(deg)=[107.82, 23.58, 30.78]
- right: xyz(mm)=[-38.7, -29.4, -37.1] rotvec(deg)=[106.03, -19.02, -30.51]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-7.3, 3.0, 40.5] rotvec(deg)=[-77.98, 80.15, -68.20]; URDF camera_joint xyz [-0.007311, 0.002968, 0.040482] rpy [-0.052567, 0.208462, -0.080018]
- right: xyz(mm)=[-2.2, 7.8, 46.2] rotvec(deg)=[-78.90, 81.35, -69.81]; URDF camera_joint xyz [-0.00217, 0.007835, 0.046153] rpy [-0.079158, 0.222092, -0.109787]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 18 (of 280 still frames) |
| board reprojection median / max | 0.39 / 0.53 px |
| head turned vs mean, median / max | 20 / 44 deg |
| 5 methods vs PARK, worst | 28.3 mm / 0.18 deg |
| board stays put in the world (median / max) | 1.9 / 5.2 mm |
| ... with the numbers the episode carried | 7.5 / 19.2 mm |
| leave-one-out shift, max | 11.3 mm / 1.23 deg |

tracker_hmd -> center: **xyz(mm)=[-3.0, 37.9, -106.9] rotvec(deg)=[114.57, -0.09, 0.88]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 53.8 mm / 3.74 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
