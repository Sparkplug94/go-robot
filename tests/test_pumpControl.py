from unittest.mock import Mock, call

import pytest
import serial

from endEffector import pumpControl as pump


def test_no_reply():
    """Check that a silent Arduino causes a timeout."""
    nano = Mock(spec=serial.Serial)
    nano.readline.return_value = b""

    with pytest.raises(TimeoutError):
        pump.sendCommand(nano, "g")

@pytest.mark.parametrize(
    "key, expected_write, incoming, expected_reply",
    [
        ("g", b"g", b"OK grip\r\n", "OK grip"),
        ("r", b"r", b"OK release\r\n", "OK release"),
        ("i", b"i", b"Dylan's Arduino\r\n", "Dylan's Arduino"),
    ],
    ids=["grip", "release", "identify"],
)
def test_commands(key, expected_write, incoming, expected_reply):
    """Check each command byte and the decoded firmware reply."""
    nano = Mock(spec=serial.Serial)
    nano.readline.return_value = incoming

    assert pump.sendCommand(nano, key) == expected_reply
    assert nano.method_calls == [call.write(expected_write), call.readline()]


@pytest.mark.parametrize("command", ["", "x", "gr", "g\n"])
def test_invalid_command_never_reaches_arduino(command):
    """Verify that invalid input is rejected before any serial write."""
    nano = Mock(spec=serial.Serial)
    with pytest.raises(ValueError, match="Invalid pump command"):
        pump.sendCommand(nano, command)
    nano.write.assert_not_called()
