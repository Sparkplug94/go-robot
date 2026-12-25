import re
import subprocess
from pathlib import Path

import pytest

KATAGO = Path(__file__).resolve().parents[1] / ".katago"

COMMANDS = """\
boardsize 9
clear_board
kata-set-param humanSLProfile rank_10k
play B E5
genmove W
quit
"""


@pytest.mark.katago
def test_katago_generates_legal_reply(tmp_path):
    """Check that KataGo replies to Black's E5 with an empty point on a 9×9 board."""
    if not KATAGO.exists():
        pytest.skip("Run make setup to install KataGo and its models")

    output = subprocess.check_output(
        [
            KATAGO / "katago", "gtp",
            "-config", KATAGO / "gtp_human5k_example.cfg",
            "-model", KATAGO / "model.bin.gz",
            "-human-model", KATAGO / "b18c384nbt-humanv0.bin.gz",
        ],
        input=COMMANDS, text=True, cwd=tmp_path, timeout=300,
    )

    # Every successful command returns "=". Only genmove adds a value.
    move = output.replace("=", "").strip()
    assert re.fullmatch(r"[A-HJ][1-9]", move), output
    assert move != "E5"
