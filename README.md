# Teaching a Robot Arm to Play Go

## Installation

On Linux x86-64, install [uv](https://docs.astral.sh/uv/getting-started/installation/)
and GNU Make. Running KataGo also requires an OpenCL driver for your GPU.

```bash
git clone https://github.com/Sparkplug94/go-robot.git
cd go-robot
make setup
```

`make setup` installs the locked Python 3.12 environment and downloads about
230 MiB for KataGo into `.katago/`. Rerun it to replace missing or modified
files. The [installer](scripts/install_katago.py) checks SHA-256 digests against
the [pins in pyproject.toml](pyproject.toml) and skips verified files.
Keep custom configurations under a different filename.

For Python alone, run `uv sync --locked --python 3.12`. To add KataGo later,
run `uv run scripts/install_katago.py`.

Run the software tests without connecting the robot.

```bash
uv run python -m pytest -m "not hardware"
```

To check KataGo alone, run `uv run pytest -m katago`. The test asks the engine
to reply to Black at E5 on a 9×9 board. It skips when `.katago/` is absent.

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

<a id="katago"></a>
## Try a 9×9 move

Start [KataGo](https://github.com/lightvector/KataGo) from the repository root.
The first launch can take several minutes while the engine tunes OpenCL.

```bash
(
  cd .katago &&
  ./katago gtp -config gtp_human5k_example.cfg \
    -model model.bin.gz -human-model b18c384nbt-humanv0.bin.gz
)
```

Enter these [GTP commands](https://github.com/lightvector/KataGo/blob/master/docs/GTP_Extensions.md)
to request Black's first move with the 10 kyu profile. Look for a reply like
`= E5`. The coordinate can vary.

```text
boardsize 9
clear_board
kata-set-param humanSLProfile rank_10k
genmove B
quit
```
