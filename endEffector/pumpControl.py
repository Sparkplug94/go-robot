
import sys, select, termios, tty, time
import serial
from serial.tools import list_ports

# ARDUINO = '/dev/cu.usbmodem1101' #arduino address 

# commands are 'g': 'grip', 'r': 'release', 'i': 'identify
KEYS = {"g": "grip", "r": "release", "i": "identify"}

def detectArduino(device = 'Arduino Nano Every'):
    for port in list_ports.comports():
        print(f'{port.device} : {type(port.device)}, {port.description} : {type(port.description)}')
        if port.description == device:
            print(f'discovered {device}')
            return port.device
    raise Exception(f'No {device} found')

def sendCommand(device, command):
    print(f'Command: {command} -> {command.encode()}')
    device.write(command.encode()) # encodes command as UTF-8 bytes
    msg = device.readline().decode().strip()
    print(f'Reply: {msg}')
    return msg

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
            print("g = grip, r = release, s = status, q = quit")
            while True:
                # 1. key pressed? (wait at most 50 ms, then carry on)
                if select.select([sys.stdin], [], [], 0.05)[0]:
                    key = sys.stdin.read(1)
                    if key == "q":
                        break
                    if key in KEYS:
                        msg = sendCommand(nano, key)
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old)   # always restore the terminal



