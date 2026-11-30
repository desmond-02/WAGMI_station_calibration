# Check of ep_74_20261130_144952

WAGMI 12d7b4f, grippers L003, R003, 12.086 s.

| check | result | detail |
|---|---|---|
| left camera_mounts.json | OK | method hand_eye, parent left_gripper_base, vs applied 0.000 mm / 0.000 deg |
| left bag /tf_static vs camera_mounts.json | OK | 0.000 mm / 0.000 deg |
| center camera_mounts.json | OK | method hand_eye, parent tracker_hmd, vs applied 0.000 mm / 0.000 deg |
| center bag /tf_static vs camera_mounts.json | OK | 0.000 mm / 0.000 deg |
| right camera_mounts.json | OK | method hand_eye, parent right_gripper_base, vs applied 0.000 mm / 0.000 deg |
| right bag /tf_static vs camera_mounts.json | OK | 0.000 mm / 0.000 deg |
| left controller -> camera (bag) vs hand-eye | OK | 0.00 mm / 0.00 deg |
| right controller -> camera (bag) vs hand-eye | OK | 0.00 mm / 0.00 deg |
| left controller -> gripper_base (bag) vs solved | OK | 0.00 mm / 0.00 deg |
| right controller -> gripper_base (bag) vs solved | OK | 0.00 mm / 0.00 deg |
| center tracker_hmd -> camera (bag) vs solved | OK | 0.00 mm / 0.00 deg |
| one parent per frame | OK | static none, tf none, both none |
| QC verdict | MISMATCH | warn |

QC findings:

- warn joint_state_rate: joint state runs at 199.9 Hz (measured from the bag) -- under this policy's 200 Hz floor, at ratios of center=2.02, left=2.02, right=2.05 against the cameras, w
- warn kinematics_changed: the kinematic description changed between ep_74_20261130_100935 and this episode: ccb4823b4195 became 794e85139e9f (pin None -> None). A recalibration or a refi

Sheets: confirm_wrist.jpg, confirm_center.jpg (as recorded).
