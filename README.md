# Teaching a Robot Arm to Play Go

## Installation

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then clone the repository and install the locked dependencies with Python 3.12.

```bash
git clone https://github.com/Sparkplug94/go-robot.git
cd go-robot
uv sync --locked --python 3.12
```

Verify the installation by running the tests.

```bash
uv run python -m pytest
```

## Robot Arm
The robot arm is the SO-101 arm, github repo at this link: [SO-101](https://github.com/TheRobotStudio/SO-ARM100). 

## Robot ML Model
We will use the HuggingFace LeRobot model for demonstration learning: [LeRobot on HuggingFace](https://huggingface.co/lerobot), [LeRobot Github](https://github.com/huggingface/lerobot)

## Go Model
We will use KataGo for the Go model: [KataGo](https://github.com/lightvector/KataGo)
