import time

import pytest
import serial
from lerobot.constants import HF_LEROBOT_CALIBRATION

from camera.capture_image import capture_image
from endEffector.pumpControl import detectArduino, sendCommand
from so101arm.constants import FOLLOWER_ARM_ID, FOLLOWER_ARM_PORT, LEADER_ARM_ID, LEADER_ARM_PORT
from so101arm.query_arm_motors import load_calibration, query_arm

pytestmark = pytest.mark.hardware # special module level mark that makes all of these tests mark.hardware

def test_arduino_identity():
    """Identify the connected Nano without sending grip or release commands."""
    with serial.Serial(detectArduino(), 115200, timeout=1) as nano:
        time.sleep(2)
        nano.reset_input_buffer()
        assert sendCommand(nano, "i") == "Dylan's Arduino"


@pytest.mark.parametrize(
    "port, directory, arm_id",
    [
        (FOLLOWER_ARM_PORT, "robots/so101_follower", FOLLOWER_ARM_ID),
        (LEADER_ARM_PORT, "teleoperators/so101_leader", LEADER_ARM_ID),
    ],
    ids=["follower", "leader"],
)
def test_arm_motors_and_calibration(port, directory, arm_id):
    """Verify all six servo models and compare their registers with LeRobot’s saved calibration."""
    actual = query_arm(port)
    saved = load_calibration(HF_LEROBOT_CALIBRATION / directory / f"{arm_id}.json")
    assert actual == saved


def test_camera_frame():
    """Verify that the connected webcam delivers a 1080p three-channel frame."""
    image = capture_image()
    assert image.dtype == "uint8"
    assert image.shape == (1080, 1920, 3)
