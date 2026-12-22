import pytest
from unittest.mock import Mock, call
from endEffector import pumpControl as pump

def test_gripCommand():
    """
    Test whether sendCommand first sends a b"g", and then reads the line. 
    """
    nano = Mock() # create Mock object for testing w/o arduino
    nano.readline.return_value = b'OK GRIP\r\n' # mock the response to the readline serial command

    msg = pump.sendCommand(nano, 'g', verbose = True) # send the 'g' command, read the reply

    assert nano.method_calls == [call.write(b'g'), call.readline()] # assert that exactly these two methods of nano were called in this order
    assert msg == 'OK GRIP'

def test_noReply():
    """
    Test timeout error in sendCommand
    """
    nano = Mock()
    nano.readline.return_value = b"" # when pyserial times out, the serial object returns b""

    with pytest.raises(TimeoutError):
        pump.sendCommand(nano, 'g')