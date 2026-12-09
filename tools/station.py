"""Talking to a WAGMI station over ssh (tailscale IP, user robo, passwordless sudo).

Reads: station id, camera roles (USB port per role), WAGMI build, the build's own URDF defaults,
whether it is recording. Writes: ~/.wagmi/camera_extrinsics.yaml (always with a timestamped
backup next to it), then restarts wagmi.service and verifies the live /tf_static.
"""
import datetime
import json
import subprocess
import time

import yaml

XACRO_IN_IMAGE = "/opt/wagmi/ws/install/share/tracker_device_description/urdf/tracker_hand.urdf.xacro"
BRINGUP_IN_IMAGE = "/opt/wagmi/ws/install/share/tracker_device_bringup/launch/bringup.launch.py"
EXTRINSICS = "/home/robo/.wagmi/camera_extrinsics.yaml"
GRIPPER_MOUNTS = "/home/robo/.wagmi/gripper_mounts.yaml"
INTRINSICS = "/home/robo/.wagmi/camera_intrinsics.yaml"

# Runs inside the wagmi container: every /tf_static edge, then the chains that matter.
_LIVE_TF = r'''
import json, time, numpy as np, rclpy
from rclpy.qos import QoSProfile, DurabilityPolicy, ReliabilityPolicy
from tf2_msgs.msg import TFMessage
rclpy.init(); n = rclpy.create_node("wagmi_calib_tf_check")
par, M = {}, {}
def q2m(q):
    x, y, z, w = q.x, q.y, q.z, q.w
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
                     [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def cb(m):
    for t in m.transforms:
        par.setdefault(t.child_frame_id, set()).add(t.header.frame_id)
        T = np.eye(4); T[:3, :3] = q2m(t.transform.rotation); tr = t.transform.translation; T[:3, 3] = [tr.x, tr.y, tr.z]
        M[t.child_frame_id] = (t.header.frame_id, T)
qos = QoSProfile(depth=100, durability=DurabilityPolicy.TRANSIENT_LOCAL, reliability=ReliabilityPolicy.RELIABLE)
n.create_subscription(TFMessage, "/tf_static", cb, qos)
end = time.time() + 4
while time.time() < end: rclpy.spin_once(n, timeout_sec=0.2)
def chain(frame, base):
    T, f = np.eye(4), frame
    while f != base:
        if f not in M: return None
        p, Tp = M[f]; T = Tp @ T; f = p
    return T.tolist()
print(json.dumps({"double_parents": {k: sorted(v) for k, v in par.items() if len(v) > 1},
                  "left_gripper_base": chain("left_gripper_base", "tracker_left_controller"),
                  "right_gripper_base": chain("right_gripper_base", "tracker_right_controller"),
                  "left": chain("left_camera_optical_frame", "tracker_left_controller"),
                  "right": chain("right_camera_optical_frame", "tracker_right_controller"),
                  "center": chain("center_camera_optical_frame", "tracker_hmd")}))
'''


class Station:
    """host "local": this process runs ON the station (calib.py solve --on-station), so commands run
    here with bash instead of over ssh."""

    def __init__(self, host, user="robo"):
        self.local = host == "local"
        self.target = "local" if self.local else f"{user}@{host}"

    def run(self, cmd, input=None, timeout=120, check=True):
        argv = ["bash", "-c", cmd] if self.local else \
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", self.target, cmd]
        p = subprocess.run(argv, input=input, capture_output=True, text=True, timeout=timeout)
        if check and p.returncode != 0:
            raise SystemExit(f"{'bash' if self.local else 'ssh ' + self.target} failed ({p.returncode}): {cmd}\n{p.stderr.strip()}")
        return p.stdout

    def station_id(self):
        return self.run("cat ~/.wagmi/station_id").strip()

    def camera_roles(self):
        d = yaml.safe_load(self.run("cat ~/.wagmi/camera_roles.yaml")) or {}
        return {role: port for port, role in (d.get("camera_roles") or {}).items()}

    def version(self):
        out = {}
        for line in self.run("wagmi version").splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip()
        return out

    def build_xacro(self):
        return self.run(f"docker exec wagmi cat {XACRO_IN_IMAGE}")

    def supports_wrist_mounts(self):
        return self.run(f"docker exec wagmi grep -c _wrist_camera_mappings {BRINGUP_IN_IMAGE}", check=False).strip() not in ("", "0")

    def recording_now(self):
        n = self.run('find ~/recordings ~/wagmi_recordings -name "*.mcap*" -mmin -2 2>/dev/null | wc -l').strip()
        return int(n or 0) > 0

    def supports_station_gripper_base(self):
        return self.run(f"docker exec wagmi grep -c T_controller_gripper_base {BRINGUP_IN_IMAGE}", check=False).strip() not in ("", "0")

    def read_file(self, path):
        return self.run(f"cat {path} 2>/dev/null", check=False)

    def read_extrinsics(self):
        return self.read_file(EXTRINSICS)

    def write_file(self, path, text):
        """Back up the current file (if any) next to it as <name>_old_<time>.yaml, then install text
        (root-owned, like the files WAGMI writes). Returns the backup name, or None if there was no file."""
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        name = path.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        backup = f"{name}_old_{ts}.yaml"
        self.run("cat > /tmp/wagmi_calib_upload.yaml", input=text)
        out = self.run(f"set -e; if [ -f {path} ]; then sudo cp -p {path} ~/.wagmi/{backup}; echo had; fi; "
                       f"sudo install -o root -g root -m 644 /tmp/wagmi_calib_upload.yaml {path}; "
                       f"rm -f /tmp/wagmi_calib_upload.yaml")
        return backup if "had" in out else None

    def write_extrinsics(self, text):
        return self.write_file(EXTRINSICS, text)

    def restart_and_wait(self, timeout_s=150):
        """Restart WAGMI; return bringup's camera lines from AFTER the restart (never older logs)."""
        since = self.run("date -u +%Y-%m-%dT%H:%M:%SZ").strip()
        self.run("sudo systemctl restart wagmi.service")
        t0 = time.time()
        while time.time() - t0 < timeout_s:
            time.sleep(4)
            log = self.run(f"docker logs --since {since} wagmi 2>&1 | grep 'wagmi_bringup\\]'", check=False)
            lines = [l for l in log.splitlines()
                     if any(k in l for k in ("wrist camera", "camera extrinsic", "static TF", "IGNORING"))]
            if any("-> center_camera_optical_frame" in l for l in lines):
                time.sleep(3)   # robot_state_publisher comes up alongside; give /tf_static a moment
                return lines
        raise SystemExit("WAGMI did not come back with its camera transforms within the timeout")

    def live_tf(self):
        out = self.run("docker exec -i wagmi bash -lc 'source /opt/ros/humble/setup.bash; python3 -'",
                       input=_LIVE_TF, timeout=60)
        return json.loads(out.strip().splitlines()[-1])
