# Station 11 camera extrinsics

Solved 2026-12-01T18:57:08+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_103_20261201_182244 | 12d7b4f | L011, R011 | 236.223 s |
| center_handeye | ep_103_20261201_182244 | 12d7b4f | L011, R011 | 236.223 s |

Lens per camera (as recorded):

- handeye/left: fx 270.90 fy 270.77 cx 315.38 cy 232.67 (camera_mounts.json (solved_at 2026-11-27T09:20:40+08:00))
- handeye/right: fx 269.90 fy 269.74 cx 319.83 cy 225.24 (camera_mounts.json (solved_at 2026-11-27T09:20:40+08:00))
- center_handeye/center: fx 270.28 fy 270.25 cx 320.26 cy 228.53 (camera_mounts.json (solved_at 2026-11-27T09:20:40+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 15 (of 172 still frames) | 13 (of 104 still frames) |
| board reprojection median / max | 0.43 / 0.80 px | 0.36 / 0.66 px |
| controller turned vs mean, median / max | 51 / 89 deg | 63 / 107 deg |
| 5 methods vs PARK, worst | 2.0 mm / 0.13 deg | 0.9 mm / 0.07 deg |
| board stays put in the world (median / max) | 2.4 / 4.6 mm | 3.7 / 7.4 mm |
| ... with the numbers the episode carried | 4.9 / 8.8 mm | 13.5 / 33.6 mm |
| leave-one-out shift, max | 0.4 mm / 0.12 deg | 2.6 mm / 0.10 deg |
| vs the numbers the episode carried | 0.8 mm / 1.31 deg | 8.1 mm / 4.64 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.1, -24.2, -37.8] rotvec(deg)=[109.55, 21.85, 32.05]
- right: xyz(mm)=[-37.8, -31.8, -38.6] rotvec(deg)=[107.44, -22.50, -29.74]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.2, 0.9, 43.4] rotvec(deg)=[-75.38, 80.39, -67.30]; URDF camera_joint xyz [-0.009207, 0.000905, 0.043415] rpy [-0.013493, 0.189077, -0.077844]
- right: xyz(mm)=[-0.4, 5.4, 46.5] rotvec(deg)=[-75.84, 80.01, -68.79]; URDF camera_joint xyz [-0.000372, 0.005449, 0.046454] rpy [-0.035852, 0.182906, -0.089349]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 20 (of 306 still frames) |
| board reprojection median / max | 0.43 / 0.64 px |
| head turned vs mean, median / max | 20 / 45 deg |
| 5 methods vs PARK, worst | 32.1 mm / 0.09 deg |
| board stays put in the world (median / max) | 1.6 / 6.5 mm |
| ... with the numbers the episode carried | 7.8 / 14.3 mm |
| leave-one-out shift, max | 1.0 mm / 0.13 deg |

tracker_hmd -> center: **xyz(mm)=[1.3, 41.5, -110.0] rotvec(deg)=[117.37, -0.34, -0.08]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 57.9 mm / 1.01 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
