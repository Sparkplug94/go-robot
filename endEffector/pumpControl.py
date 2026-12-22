
import sys, select, termios, tty, time
import serial
from serial.tools import list_ports

# ARDUINO = '/dev/cu.usbmodem1101' #arduino address 

# commands are 'g': 'grip', 'r': 'release', 'i': 'identify
VALID_COMMANDS = {"g": "grip", "r": "release", "i": "identify"}

def detectArduino(deviceName : str = 'Arduino Nano Every') -> str:
    """
    Detect whether an arduino is connected and return its port, raise exception if not found. 
    
    Args:
        deviceName: the name to be matched, in the case of this project, Arduino Nano Every

    Returns:
        The port that matches the device string

    """
    for port in list_ports.comports():
        print(f'{port.device} : {type(port.device)}, {port.description} : {type(port.description)}')
        if port.description == deviceName:
            print(f'discovered {deviceName}')
            return port.device
    raise Exception(f'No {deviceName} found')


def sendCommand(device : serial.Serial, command : str, verbose : bool = False) -> str:
    """
    Send a one-letter ASCII encoded command to the arduino over a serial link, reads the return line. valid commands defined in VALID_COMMANDS dict

    Args:
        device: PySerial device
        command: one character string to be sent, must match the arduino sketch definitions

    Returns:
        the returned message from the PySerial device

    """
    payload = command.encode()
    if verbose: print(f'Command: {command} -> {payload}')
    device.write(payload) # encodes command as UTF-8 bytes
    reply = device.readline() # reads return line
    if not reply:
        raise TimeoutError("No Response to Command.")
    else:
        replyString = reply.decode().strip()
        if verbose: print(f'Reply: {reply} -> {replyString}')
        return replyString

if __name__ == "__main__":

    ARDUINO = detectArduino() # detect arduino port

    with serial.Serial(ARDUINO, 115200, timeout = 1) as nano:

        # wait for startup
        print(f'{ARDUINO} connected, sleeping 2s...')
        time.sleep(2)
        nano.reset_input_buffer()
        print(f'Waking up.')

        # id command
        msg = sendCommand(nano, 'i')

    
        old = termios.tcgetattr(sys.stdin)                         # save original terminal settings
        try:
            tty.setcbreak(sys.stdin)                               # set terminal into specific mode where keys arrive instantly, no Enter
            print("g = grip, r = release, i = identify, q = quit")
            while True:
                # 1. key pressed? (wait at most 50 ms, then carry on)
                if select.select([sys.stdin], [], [], 0.05)[0]:
                    key = sys.stdin.read(1)
                    if key == "q":
                        break
                    if key in VALID_COMMANDS:
                        msg = sendCommand(nano, key)
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old)   # always restore the terminal



