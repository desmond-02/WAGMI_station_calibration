# Station 19 camera extrinsics

Solved 2026-11-30T17:50:30+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_39_20261130_173513 | 12d7b4f | L019, R019 | 220.559 s |
| center_handeye | ep_39_20261130_173513 | 12d7b4f | L019, R019 | 220.559 s |

Lens per camera (as recorded):

- handeye/left: fx 270.75 fy 270.66 cx 319.83 cy 232.92 (camera_mounts.json (solved_at 2026-11-30T17:26:51+08:00))
- handeye/right: fx 272.15 fy 272.00 cx 324.12 cy 225.73 (camera_mounts.json (solved_at 2026-11-30T17:26:51+08:00))
- center_handeye/center: fx 270.25 fy 270.06 cx 320.59 cy 228.05 (camera_mounts.json (solved_at 2026-11-30T17:26:51+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 19 (of 235 still frames) | 16 (of 207 still frames) |
| board reprojection median / max | 0.45 / 0.52 px | 0.37 / 0.50 px |
| controller turned vs mean, median / max | 51 / 86 deg | 37 / 101 deg |
| 5 methods vs PARK, worst | 0.1 mm / 0.08 deg | 0.1 mm / 0.04 deg |
| board stays put in the world (median / max) | 1.4 / 3.4 mm | 1.1 / 2.0 mm |
| ... with the numbers the episode carried | 6.0 / 11.3 mm | 11.1 / 30.8 mm |
| leave-one-out shift, max | 0.2 mm / 0.07 deg | 0.1 mm / 0.06 deg |
| vs the numbers the episode carried | 1.7 mm / 2.17 deg | 4.3 mm / 3.54 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[35.6, -25.9, -36.7] rotvec(deg)=[108.81, 22.09, 29.37]
- right: xyz(mm)=[-37.0, -30.0, -32.9] rotvec(deg)=[106.36, -19.84, -30.04]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-9.3, 2.8, 41.8] rotvec(deg)=[-77.92, 78.79, -66.66]; URDF camera_joint xyz [-0.009279, 0.002753, 0.041755] rpy [-0.036764, 0.20085, -0.047929]
- right: xyz(mm)=[-4.7, 6.9, 42.5] rotvec(deg)=[-77.96, 81.27, -69.64]; URDF camera_joint xyz [-0.004682, 0.006857, 0.042468] rpy [-0.066915, 0.212883, -0.108447]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 18 (of 478 still frames) |
| board reprojection median / max | 0.42 / 0.48 px |
| head turned vs mean, median / max | 18 / 43 deg |
| 5 methods vs PARK, worst | 3.1 mm / 0.26 deg |
| board stays put in the world (median / max) | 0.8 / 2.3 mm |
| ... with the numbers the episode carried | 7.6 / 17.1 mm |
| leave-one-out shift, max | 1.3 mm / 0.33 deg |

tracker_hmd -> center: **xyz(mm)=[-0.7, 40.7, -107.4] rotvec(deg)=[116.75, -0.63, 0.36]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 55.2 mm / 1.48 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
