# Station 36 camera extrinsics

Solved 2026-12-01T15:56:01+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_79_20261201_154203 | 12d7b4f | L036, R036 | 212.739 s |
| center_handeye | ep_79_20261201_154203 | 12d7b4f | L036, R036 | 212.739 s |

Lens per camera (as recorded):

- handeye/left: fx 270.81 fy 270.57 cx 323.48 cy 258.35 (camera_mounts.json (solved_at 2026-12-01T14:39:29+08:00))
- handeye/right: fx 270.21 fy 270.08 cx 318.81 cy 237.22 (camera_mounts.json (solved_at 2026-12-01T14:39:29+08:00))
- center_handeye/center: fx 271.37 fy 271.23 cx 325.09 cy 228.49 (camera_mounts.json (solved_at 2026-12-01T14:39:29+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 21 (of 270 still frames) | 22 (of 437 still frames) |
| board reprojection median / max | 0.39 / 0.55 px | 0.35 / 0.76 px |
| controller turned vs mean, median / max | 43 / 124 deg | 37 / 90 deg |
| 5 methods vs PARK, worst | 4.2 mm / 0.07 deg | 1.3 mm / 0.05 deg |
| board stays put in the world (median / max) | 2.2 / 6.7 mm | 1.2 / 2.7 mm |
| ... with the numbers the episode carried | 14.7 / 39.2 mm | 4.7 / 12.4 mm |
| leave-one-out shift, max | 0.3 mm / 0.10 deg | 0.3 mm / 0.03 deg |
| vs the numbers the episode carried | 3.0 mm / 4.15 deg | 2.6 mm / 4.83 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.6, -25.9, -34.8] rotvec(deg)=[106.19, 20.96, 33.11]
- right: xyz(mm)=[-38.2, -28.7, -32.2] rotvec(deg)=[103.76, -25.36, -32.25]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.4, 0.7, 39.9] rotvec(deg)=[-77.31, 83.51, -65.79]; URDF camera_joint xyz [-0.009354, 0.00072, 0.039949] rpy [-0.01344, 0.248127, -0.090505]
- right: xyz(mm)=[-5.2, 8.6, 42.3] rotvec(deg)=[-77.76, 80.32, -63.44]; URDF camera_joint xyz [-0.005196, 0.00861, 0.042338] rpy [0.004291, 0.229631, -0.02812]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 20 (of 483 still frames) |
| board reprojection median / max | 0.37 / 0.47 px |
| head turned vs mean, median / max | 28 / 41 deg |
| 5 methods vs PARK, worst | 4.9 mm / 0.16 deg |
| board stays put in the world (median / max) | 1.1 / 2.8 mm |
| ... with the numbers the episode carried | 12.5 / 29.0 mm |
| leave-one-out shift, max | 0.9 mm / 0.12 deg |

tracker_hmd -> center: **xyz(mm)=[0.3, 41.4, -108.3] rotvec(deg)=[118.67, 0.48, -0.08]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 56.3 mm / 1.24 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
