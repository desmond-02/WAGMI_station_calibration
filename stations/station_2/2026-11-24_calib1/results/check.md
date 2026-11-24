# Check of ep_64_20261124_164635

WAGMI 5c282a9, grippers L002, R002, 13.812 s.

| check | result | detail |
|---|---|---|
| center camera_mounts.json | MISMATCH | method hand_eye, parent tracker_hmd, vs applied 1.010 mm / 0.339 deg |
| center bag /tf_static vs camera_mounts.json | OK | 0.000 mm / 0.000 deg |
| right camera_mounts.json | OK | method hand_eye, parent right_gripper_base, vs applied 0.000 mm / 0.000 deg |
| right bag /tf_static vs camera_mounts.json | OK | 0.000 mm / 0.000 deg |
| left camera_mounts.json | OK | method hand_eye, parent left_gripper_base, vs applied 0.001 mm / 0.000 deg |
| left bag /tf_static vs camera_mounts.json | OK | 0.000 mm / 0.000 deg |
| left controller -> camera (bag) vs hand-eye | OK | 0.00 mm / 0.00 deg |
| right controller -> camera (bag) vs hand-eye | OK | 0.00 mm / 0.00 deg |
| left controller -> gripper_base (bag) vs solved | OK | 0.00 mm / 0.00 deg |
| right controller -> gripper_base (bag) vs solved | OK | 0.00 mm / 0.00 deg |
| center tracker_hmd -> camera (bag) vs solved | MISMATCH | 1.01 mm / 0.34 deg |
| one parent per frame | OK | static none, tf none, both none |
| QC verdict | OK | pass |

QC findings:

- warn joint_state_rate: joint state runs at 199.9 Hz (measured from the bag) -- under this policy's 200 Hz floor, at ratios of center=2.01, left=2.02, right=2.02 against the cameras, w
- warn never_repeats: /tracker/body/pose_raw held an unchanged payload for 0.01s at the END of the episode, from 13.33s in to the final message at 13.34s of 13.35s. That run ended wi

Sheets: confirm_wrist.jpg, confirm_center.jpg (as recorded).
