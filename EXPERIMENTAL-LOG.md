# Experimental log

Append new experiments at the bottom. Entries 001–002 reconstruct the first bench
session from the [original setup notes](src/so101arm/SETUP_NOTES.md) and device
checks. Ports reflect that session.

<a id="log-001"></a>
## 001 — 2026-12-24 — SO-101 calibration and first teleoperation

**Question** — Did the assembled WowRobo arms need individual motor setup?

**Method** — Identified the controllers by disconnecting one USB cable at a time.
Both arms returned six STS3215 servos at IDs 1–6 and 1 Mbps. All limits read
0–4095 despite nonzero offsets. We skipped motor ID setup and calibrated both arms.

Confirm the [ports and IDs](src/so101arm/constants.py) before replaying these commands.
Calibration writes servo settings. Teleoperation moves the follower.

```bash
uv run lerobot-calibrate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM1 \
    --robot.id=go-master

uv run lerobot-calibrate \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM2 \
    --teleop.id=go-teacher
```

VS Code Flatpak saved the files under
`~/.var/app/com.visualstudio.code/cache/huggingface/lerobot/calibration/`.

- `robots/so101_follower/go-master.json`
- `teleoperators/so101_leader/go-teacher.json`

```bash
uv run lerobot-teleoperate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM1 \
    --robot.id=go-master \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM2 \
    --teleop.id=go-teacher
```

**Result** — Teleoperation worked. The [bench checks](tests/test_hardware.py)
confirmed that all 12 motors matched the saved offsets and limits. After reconnecting
the hub, temporary serial permissions disappeared. The checks used the host's
`dialout` group and the Flatpak calibration directory.

<a id="log-002"></a>
## 002 — 2026-12-24 — Logitech C920 through the USB hub

**Question** — Can the webcam share the hub with both arms and the Arduino?

**Method** — The camera and robot each failed on the lightning-marked port
according to the setup notes. We tested the camera directly and then on
hub port 3 with the three serial devices connected.

**Result** — Both paths delivered 45 frames at 1280 × 720 and about 23.3 FPS.
The [snapshot script](src/camera/capture_image.py) also displayed a 1920 × 1080
image from `/dev/video0` through the hub.

```bash
uv run python src/camera/capture_image.py
```

**Open question** — Is the lightning-marked port power-only?
