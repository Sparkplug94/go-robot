# Experimental log, Go-Playing Robot. Gobot?

<a id="log-000"></a>
## 000 — Around 2026-12-17 — Suction cup end effector

I built a suction cup end effector and collected the [component datasheets](src/endEffector/datasheets/).
The [Python controller](src/endEffector/pumpControl.py) sends single characters
to the [Arduino Nano Every sketch](src/endEffector/arduinoSketches/gripAndRelease.ino)
at 115200 baud. `g` turns on the pump to grip, `r` stops the pump and opens the
valve to release, and `i` asks the Arduino to identify itself.

Current command from the repo root

```bash
uv run python src/endEffector/pumpControl.py
```

As of December 24, we were still waiting for the clamp to test pickup with the arm.

<a id="log-001"></a>
## 001 — 2026-12-24 — SO-101 calibration and first teleoperation

The SO-101 arms we bought from WowRobo already had motor IDs assigned.
On each arm, all six servos responded at IDs 1–6 at 1 Mbps, so we skipped
[motor setup](https://huggingface.co/docs/lerobot/main/en/assemble_so101#configure-motors)
and went straight to [calibration](https://huggingface.co/docs/lerobot/main/en/assemble_so101#calibrate).
If the motors had all shared ID 1 (as they do from the factory), we'd have had to connect them one at a time to the motor control board
to assign unique IDs before daisy-chaining them.

We unplugged one controller at a time to identify the [ports](src/so101arm/constants.py).
The follower was `/dev/ttyACM1` and the leader was `/dev/ttyACM2`.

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

**Files saved at:**

```text
~/.var/app/com.visualstudio.code/cache/huggingface/lerobot/calibration/robots/so101_follower/go-master.json
~/.var/app/com.visualstudio.code/cache/huggingface/lerobot/calibration/teleoperators/so101_leader/go-teacher.json
```

Teleoperation worked with the same arm IDs we used for calibration.

```bash
uv run lerobot-teleoperate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM1 \
    --robot.id=go-master \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM2 \
    --teleop.id=go-teacher
```

Each servo stores its own homing offset and position limits. The
[bench checks](tests/test_hardware.py) confirmed that all 12 matched the saved
files. Reconnecting the hub cleared our temporary serial
permissions, so we ran the checks with the `dialout` group.

<a id="log-002"></a>
## 002 — 2026-12-24 — Logitech C920 Webcam through the USB-C hub

Neither the C920 nor the robot worked on the hub’s lightning-marked port.
It might be power-only. The webcam worked on port 3 with both arms and the
Arduino plugged in.

We got about 23.3 FPS at 1280 × 720 over 45 frames both directly and through
the hub. The [snapshot script](src/camera/capture_image.py) displayed a
1920 × 1080 image from `/dev/video0` through the hub.

```bash
uv run python src/camera/capture_image.py
```
