# Teaching a Robot Arm to Play Go

## Installation

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then clone the repository and install the locked dependencies with Python 3.12.

```bash
git clone https://github.com/Sparkplug94/go-robot.git
cd go-robot
uv sync --locked --python 3.12
```

Verify the installation without connecting hardware.

```bash
uv run python -m pytest -m "not hardware"
```

## Recording experiments

Append rough notes to [SCRATCHPAD.md](SCRATCHPAD.md) as you work. Paste commands,
measurements, failed attempts or questions in any format. For example, `C920 worked
on hub port 3. Is the lightning port power only?` The scratchpad is tracked, so
leave out secrets and private data.

When you finish, ask the repo agent to **process the scratchpad**. It groups related
notes into a dated [experimental log](EXPERIMENTAL-LOG.md) entry, checks the commands
and results, then clears only the notes it could verify. You can edit either file
directly. GitHub Actions flags pending notes on pushes and pull requests without
blocking the build or editing the log.

### Bench shortcuts

- [Run the suction cup controller](EXPERIMENTAL-LOG.md#log-000)
- [Calibrate and teleoperate the SO-101 arms](EXPERIMENTAL-LOG.md#log-001)
- [Capture a webcam image](EXPERIMENTAL-LOG.md#log-002)
- Run `uv run pytest -m hardware` with the bench connected to check the Arduino,
  both arms against their saved calibrations, and the camera.

## Robot Arm
The robot arm is the SO-101 arm, github repo at this link: [SO-101](https://github.com/TheRobotStudio/SO-ARM100). 

## Robot ML Model
We will use the HuggingFace LeRobot model for demonstration learning: [LeRobot on HuggingFace](https://huggingface.co/lerobot), [LeRobot Github](https://github.com/huggingface/lerobot)

## Go Model
We will use KataGo for the Go model: [KataGo](https://github.com/lightvector/KataGo)
