import serial
import pytest
from unittest.mock import Mock, call
from endEffector import pumpControl as pump

def test_noReply():
    """
    Test timeout error in sendCommand
    """
    nano = Mock(spec = serial.Serial)
    nano.readline.return_value = b"" # when pyserial times out, the serial object returns b""

    with pytest.raises(TimeoutError):
        pump.sendCommand(nano, 'g', verbose = True)

@pytest.mark.parametrize(# a nice way of making each separate command a separate pytest
    "key, expected_write, incoming, expected_reply",
    [ 
        ("g", b"g", b"OK grip\r\n", "OK grip"),
        ("r", b"r", b"OK release\r\n", "OK release"),
        ("i", b"i", b"Dylan's Arduino\r\n", "Dylan's Arduino"),
    ],
    ids=["grip", "release", "identify"],
) 
def test_commands(key, expected_write, incoming, expected_reply):
    """
    test all the commands to the arduino in sequence.
    """
    nano = Mock(spec = serial.Serial)
    nano.readline.return_value = incoming

    assert pump.sendCommand(nano, key, verbose = True) == expected_reply
    assert nano.method_calls == [call.write(expected_write), call.readline()]