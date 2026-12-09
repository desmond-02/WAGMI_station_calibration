# WAGMI station camera extrinsics

Measures where each camera sits, per station, and puts it on the station:

| camera | measured as | method |
|---|---|---|
| left / right wrist | controller -> wrist camera, by hand-eye against a fixed ChArUco board | `hand_eye` |
| center (head) | tracker_hmd -> center camera, through a wrist camera seeing the same board at the same moment (default), **or** by hand-eye on the headset alone (`solve --center handeye`) | `hand_eye` |

The lens (intrinsics) is **not** done here: save it on the station with the lens page
(`eastworlds/wholebody_calibration`) **before** recording. `solve` refuses recordings made with the
fleet-default lens, because every extrinsic depends on the lens.

Station 2 (2026-11-24) is the reference: `stations/station_2/2026-11-24_calib1` reproduces the values
applied that day (wrist 0.0 mm / 0.00 deg; center within 1 mm, which also averaged a Nov 23 take).

## Per station

1. **Lens**: lens page on the station, Save (writes `~/.wagmi/camera_intrinsics.yaml`), restart WAGMI.
2. **Record the hand-eye episode** (4-5 min). ChArUco board flat and fixed on the table. Move the
   LEFT gripper around it so its wrist camera sees the board from many angles, tilts and distances,
   and **hold still for about a second** every time (only still moments are used). Then the RIGHT gripper.
3. **Record the center + wrist episode** (5 min). Board fixed. Keep the board in the head camera's view
   while one wrist camera also sees it; move that wrist to different angles, holding still each time.
   Left, then right.
   **Or, instead of 3 (easier for the operator): record a head hand-eye episode.** Board fixed. Wear the
   headset and look at the board from many head angles: nod up/down, turn left/right **and tilt the head
   sideways**, closer and further, holding still about a second each time. No wrist camera needs to see
   the board. (It can also be the tail of the hand-eye episode: left gripper, right gripper, then the head.)
4. Copy both `ep_...` folders from the station to this PC:
   ```
   python calib.py new stations/station_N --name calib1      # creates stations/station_N/<date>_calib1/episodes/...
   ```
   hand-eye episode -> `episodes/handeye/`, center + wrist episode -> `episodes/center_wrist/`,
   head hand-eye episode -> `episodes/center_handeye/` (the same episode may sit in two folders).
5. **Solve** (about 4-5 min): `python calib.py solve stations/station_N/<date>_calib1`
   - center method: `--center auto` (default) uses center + wrist when that episode is there, else the head
     hand-eye; `--center handeye` / `--center wrist` to choose. With both episodes, both are solved and
     the report compares them; only the chosen one goes into camera_extrinsics.yaml.
   - `results/report.md`: numbers and quality
   - `results/preview_wrist.jpg`, `preview_center.jpg`: as recorded vs NEW, on your own recordings,
     before anything is applied. Wrist: green fingers should sit on the real fingers. Center: orange
     gripper model on the real grippers.
6. **Apply** (about 1-2 min): `python calib.py apply stations/station_N/<date>_calib1 --dry-run`, then without
   `--dry-run`. It checks the station first (station id, WAGMI build can take wrist mounts, its gripper
   default is the one the entries were split against, camera ports unchanged, not recording), shows the
   change, asks, backs up `~/.wagmi/camera_extrinsics.yaml` on the station, writes, restarts WAGMI and
   verifies the live tree (one parent per frame; cameras exactly where solved).
7. **Check**: let the station record any ordinary episode after apply, then
   `python calib.py check stations/station_N/<date>_calib1 --fetch-latest` (copies the station's newest
   finished episode into `episodes/test/`; or put one there yourself and drop the flag). Seconds:
   `results/check.md` + `confirm_wrist.jpg`, `confirm_center.jpg`.

**Only the grippers changed** (new left/right gripper, same headset): redo the wrist lenses on the lens
page, restart WAGMI, record only the wrist hand-eye episode (step 2), and solve with `--center keep`:

```
python calib.py solve stations/station_N/<date>_calib1 --center keep          # center from the newest earlier calibration
python calib.py solve stations/station_N/<date>_calib1 --center keep --center-from stations/station_N/<older>
```

The head camera's entry is copied unchanged from that earlier calibration (apply then moves it 0.0 mm). It
is refused if the head camera's USB port changed, or if the head lens in the new episode differs from the
lens that center was solved with: a new head lens needs a new head hand-eye recording.

**Solve on the station instead of here (`remote-solve`)**: when the link to a station is slow (a tailscale
relay moves ~0.5 MB/s; a hand-eye episode is 1.5-3 GB), solve where the episode already is:

```
python calib.py new stations/station_N --name calib1
python calib.py remote-solve stations/station_N/<date>_calib1 --episode ep_<pc>_<date>_<time>               # center kept
python calib.py remote-solve stations/station_N/<date>_calib1 --episode ep_... --center handeye --center-episode ep_...
```

It copies calib.py + tools/ (under 1 MB) to `~/wagmi_station_calibration` on the station, sets up a venv
there once (requirements.txt + an ffmpeg from imageio-ffmpeg; WAGMI, its container and the system python are
not touched), hard-links the episode out of `~/recordings` (no copy; the validator deleting the original
after upload does not remove the link), and runs `solve --on-station` through `tools/station_run.py`:
lowest CPU and disk priority, never started while an episode records, and **paused (SIGSTOP) while one
records** -- on these stations any CPU taken during a recording shows up as lost camera frames. It keeps
running if ssh drops. Only `results/` (+ the episode's small sidecars and `results/solve_on_station.log`)
come back. Then `apply` and `check` from here as usual. The episode must still be in `~/recordings`:
start it before the validator deletes it (it keeps the newest 10 after upload).
Station-side space: the hard links keep each episode's bytes until `~/wagmi_station_calibration/stations/.../episodes`
is removed.

**A station whose gripper sits differently on its controller** (wrist preview: green fingers clearly off
the real fingers, e.g. station 1's right): give it its own gripper from a fingers + jaw-tip pivot
measurement (`wrist_mount_<side>.json`), then solve again:
```
python calib.py gripper stations/station_N/<date>_calib1 --from <folder with wrist_mount_left/right.json> [--sides right]
```
The measured gripper_base -> camera is kept, controller -> gripper_base follows from today's hand-eye (the
camera stays exactly where measured), and `apply` also writes `T_controller_gripper_base` into the station's
`~/.wagmi/gripper_mounts.yaml` (needs WAGMI faf3fbc or later; apply refuses otherwise).

First time for a station: `python calib.py init stations/station_N --host <tailscale ip>` writes
`station.yaml` (station id, camera USB ports, WAGMI build) from the station itself.

## Layout

```
calib.py                 the one command (init / new / solve / remote-solve / apply / check)
tools/                   board, bag (reading episodes), geometry, handeye, center, entries,
                         station (ssh), check, overlay; meshes/ = gripper finger STLs from WAGMI;
                         remote (remote-solve, this PC side), station_run.py (remote-solve, station side)
stations/station_N/
  station.yaml           station facts (from init)
  applied.log            every apply: when, which calibration, which station backup, live check
  <date>_calibK/         one folder per calibration; a second calibration gets a new folder
    gripper.yaml         optional: this station's own measured gripper (from `calib.py gripper`)
    episodes/            handeye/, center_wrist/, test/   (not in git)
    work/                cached board detections           (not in git; safe to delete)
    results/             report.md, camera_extrinsics.yaml, [gripper_mounts.yaml], handeye_*.json, center.json, solve.json,
                         preview_*.jpg, check.md, confirm_*.jpg, applied/ (station file before/after)
```

## Things to know

- **The wrist entries depend on WAGMI's gripper default.** The board measures controller -> camera;
  the station file stores gripper_base -> camera, split against the controller -> gripper_base
  default of the WAGMI build (station 2's measured gripper since 5c282a9). `solve` reads that default
  from the station's running build and records it; `apply` refuses a station whose default differs.
  If the fleet default ever changes again, solve again (no new recording needed) and apply.
- **Wrist preview shows the gripper clamp.** If the green fingers are clearly off the real fingers, that
  station's gripper sits on its controller differently from station 2's (seen on station 1's right
  gripper, ~2.5 cm at the jaw tip). The camera is still right; the gripper drawing is not. Fix it with
  `calib.py gripper` (above); it needs a fingers + jaw-tip pivot measurement of that station.
- **OpenCV is pinned to 5.1.0.95** (requirements.txt): 4.8 misplaces ChArUco corners on the small
  head-camera board (2.7 px vs 0.55 px on station 2). Use the venv:
  `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`, then `.venv/bin/python calib.py ...`.
- **Needs WAGMI 9da0bf4 or later on the station** (wrist mounts go into the URDF). On older builds a
  wrist entry would give the camera two parents; `apply` refuses.
- The center label is `hand_eye` by decision (2026-11-24), for both center methods.
- **Head hand-eye (2026-11-30)**: tested on the center + wrist episodes of stations 1-3 (head turned only
  ~17 deg): within 2-6 mm / 0.2-1.1 deg of the center + wrist result, but the five methods disagreed by
  10-66 mm. That spread is the sign the head did not turn enough; a dedicated head recording with ~40 deg
  of nod, turn and sideways tilt should bring it to a few mm. Prove it once on a station with both
  episodes before relying on it alone. If the headset is taken off and moved by hand, the Pico may stop
  tracking (wear sensor): wearing it is safest.
