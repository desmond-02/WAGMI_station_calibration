# Station 35 camera extrinsics

Solved 2026-12-01T15:35:05+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_109_20261201_151555 | 12d7b4f | L035, R035 | 249.775 s |
| center_handeye | ep_109_20261201_151555 | 12d7b4f | L035, R035 | 249.775 s |

Lens per camera (as recorded):

- handeye/left: fx 269.28 fy 269.23 cx 319.06 cy 230.54 (camera_mounts.json (solved_at 2026-12-01T15:02:46+08:00))
- handeye/right: fx 271.56 fy 271.43 cx 312.82 cy 245.14 (camera_mounts.json (solved_at 2026-12-01T12:33:02+08:00))
- center_handeye/center: fx 269.68 fy 269.68 cx 333.66 cy 239.13 (camera_mounts.json (solved_at 2026-12-01T12:45:42+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 22 (of 417 still frames) | 21 (of 541 still frames) |
| board reprojection median / max | 0.34 / 0.46 px | 0.36 / 0.51 px |
| controller turned vs mean, median / max | 40 / 86 deg | 40 / 90 deg |
| 5 methods vs PARK, worst | 0.2 mm / 0.05 deg | 0.9 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.6 / 2.6 mm | 1.6 / 9.9 mm |
| ... with the numbers the episode carried | 6.6 / 9.7 mm | 14.3 / 30.9 mm |
| leave-one-out shift, max | 0.3 mm / 0.06 deg | 1.2 mm / 0.06 deg |
| vs the numbers the episode carried | 0.9 mm / 3.13 deg | 5.6 mm / 4.16 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[36.5, -25.0, -36.6] rotvec(deg)=[109.37, 24.54, 30.48]
- right: xyz(mm)=[-37.5, -31.7, -33.5] rotvec(deg)=[105.15, -21.51, -29.36]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.5, 1.6, 42.1] rotvec(deg)=[-76.99, 78.72, -69.46]; URDF camera_joint xyz [-0.009518, 0.001633, 0.042095] rpy [-0.058128, 0.177929, -0.080391]
- right: xyz(mm)=[-3.0, 6.2, 42.2] rotvec(deg)=[-77.13, 82.36, -67.75]; URDF camera_joint xyz [-0.002989, 0.00616, 0.042163] rpy [-0.035011, 0.225086, -0.100643]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 24 (of 645 still frames) |
| board reprojection median / max | 0.38 / 0.71 px |
| head turned vs mean, median / max | 24 / 48 deg |
| 5 methods vs PARK, worst | 4.8 mm / 0.06 deg |
| board stays put in the world (median / max) | 1.3 / 3.2 mm |
| ... with the numbers the episode carried | 9.9 / 24.5 mm |
| leave-one-out shift, max | 2.1 mm / 0.28 deg |

tracker_hmd -> center: **xyz(mm)=[1.2, 38.7, -108.2] rotvec(deg)=[116.95, -0.49, 0.05]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.2 mm / 1.33 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
