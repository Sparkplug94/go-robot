
import sys, select, termios, tty, time
import serial
from serial.tools import list_ports


# commands are 'g': 'grip', 'r': 'release', 'i': 'identify
VALID_COMMANDS = {"g": "grip", "r": "release", "i": "identify"}

def detectArduino(deviceName : str = 'Arduino Nano Every') -> str:
    """Return the serial port of the only device matching the requested description."""
    matches = [port.device for port in list_ports.comports() if port.description == deviceName]
    if not matches:
        raise FileNotFoundError(f"No {deviceName} found")
    if len(matches) > 1:
        raise RuntimeError(f"Multiple {deviceName} devices found: {matches}")
    return matches[0]


def sendCommand(device : serial.Serial, command : str, verbose : bool = False) -> str:
    """Send g, r or i and return the stripped reply, raising TimeoutError on silence."""
    if command not in VALID_COMMANDS:
        raise ValueError(f"Invalid pump command: {command!r}")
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



