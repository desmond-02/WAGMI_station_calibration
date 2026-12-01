# Station 34 camera extrinsics

Solved 2026-12-01T14:59:42+08:00.

## Episodes

| | episode | WAGMI | grippers | length |
|---|---|---|---|---|
| handeye | ep_102_20261201_144408 | 12d7b4f | L034, R034 | 256.062 s |
| center_handeye | ep_102_20261201_144408 | 12d7b4f | L034, R034 | 256.062 s |

Lens per camera (as recorded):

- handeye/left: fx 270.86 fy 270.72 cx 321.29 cy 224.06 (camera_mounts.json (solved_at 2026-12-01T12:59:29+08:00))
- handeye/right: fx 270.45 fy 270.35 cx 329.34 cy 250.21 (camera_mounts.json (solved_at 2026-12-01T12:59:29+08:00))
- center_handeye/center: fx 269.42 fy 269.16 cx 331.90 cy 217.05 (camera_mounts.json (solved_at 2026-12-01T12:59:29+08:00))

## Gripper position (controller -> gripper_base)

| | used | vs WAGMI default | jaw tip moves |
|---|---|---|---|
| left | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |
| right | default: WAGMI default (station build v2026.11.25-1 (git 12d7b4f)) | 0.0 mm / 0.00 deg | 0.0 mm |

## Wrist cameras (hand-eye)

| | left | right |
|---|---|---|
| still views used | 23 (of 474 still frames) | 17 (of 356 still frames) |
| board reprojection median / max | 0.38 / 0.59 px | 0.36 / 0.61 px |
| controller turned vs mean, median / max | 42 / 85 deg | 43 / 96 deg |
| 5 methods vs PARK, worst | 0.5 mm / 0.03 deg | 0.9 mm / 0.06 deg |
| board stays put in the world (median / max) | 1.6 / 5.3 mm | 1.8 / 7.7 mm |
| ... with the numbers the episode carried | 6.3 / 14.1 mm | 5.9 / 12.3 mm |
| leave-one-out shift, max | 0.3 mm / 0.07 deg | 0.9 mm / 0.04 deg |
| vs the numbers the episode carried | 1.7 mm / 1.91 deg | 3.2 mm / 1.69 deg |

Controller -> camera optical (the measurement):

- left: xyz(mm)=[37.0, -23.4, -36.9] rotvec(deg)=[111.85, 21.40, 31.74]
- right: xyz(mm)=[-38.0, -29.4, -33.0] rotvec(deg)=[106.37, -21.11, -32.99]

Gripper_base -> camera optical (what goes on the station):

- left: xyz(mm)=[-10.3, 0.4, 43.1] rotvec(deg)=[-73.58, 78.79, -67.39]; URDF camera_joint xyz [-0.010304, 0.000449, 0.043111] rpy [0.002076, 0.153712, -0.066237]
- right: xyz(mm)=[-4.5, 8.0, 42.7] rotvec(deg)=[-79.40, 78.73, -68.09]; URDF camera_joint xyz [-0.004462, 0.007992, 0.042749] rpy [-0.069137, 0.208779, -0.060577]

## Center camera (used: hand-eye on the headset alone)

### Hand-eye on the headset alone

| | center |
|---|---|
| still views used | 18 (of 639 still frames) |
| board reprojection median / max | 0.35 / 0.54 px |
| head turned vs mean, median / max | 16 / 42 deg |
| 5 methods vs PARK, worst | 5.4 mm / 0.17 deg |
| board stays put in the world (median / max) | 1.5 / 3.3 mm |
| ... with the numbers the episode carried | 9.8 / 18.3 mm |
| leave-one-out shift, max | 1.6 mm / 0.15 deg |

tracker_hmd -> center: **xyz(mm)=[-1.7, 40.1, -109.6] rotvec(deg)=[118.24, 0.99, 0.09]**

Needs head rotation in every direction (nod, turn, tilt sideways): if the 5 methods disagree by more
than a few mm, the head did not turn enough.
Vs the center numbers the episode carried: 57.1 mm / 1.54 deg.

## Sheets

- preview_wrist.jpg: wrist cameras, as recorded vs NEW (fingers should sit on the real fingers)
- preview_center.jpg: head camera, as recorded vs NEW (gripper model on the real grippers)

Apply: `calib.py apply <this folder>` (add --dry-run first to see the change).
