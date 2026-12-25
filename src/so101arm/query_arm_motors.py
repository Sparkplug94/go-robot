import json
from dataclasses import dataclass
from pathlib import Path

import scservo_sdk as sdk

if __package__:
    from .constants import FOLLOWER_ARM_PORT, LEADER_ARM_PORT
else:
    from constants import FOLLOWER_ARM_PORT, LEADER_ARM_PORT


JOINTS = ("shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper")
STS3215_MODEL = 777
MIN_POSITION = 9
MAX_POSITION = 11
HOMING_OFFSET = 31


@dataclass(frozen=True)
class Calibration:
    id: int
    range_min: int
    range_max: int
    homing_offset: int

    def __post_init__(self):
        """Check the joint limits and signed offset against the STS3215 encoder range."""
        if not 0 <= self.range_min < self.range_max <= 4095:
            raise ValueError(f"Motor {self.id}: invalid range {self.range_min}..{self.range_max}")
        if not -2047 <= self.homing_offset <= 2047:
            raise ValueError(f"Motor {self.id}: invalid offset {self.homing_offset}")


def load_calibration(path: Path) -> dict[str, Calibration]:
    """Load a LeRobot calibration file and verify the six SO-101 joint assignments."""
    data = json.loads(path.read_text())
    if set(data) != set(JOINTS):
        raise ValueError(f"{path}: unexpected or missing joints {set(data) ^ set(JOINTS)}")

    calibration = {}
    for motor_id, joint in enumerate(JOINTS, start=1):
        entry = data[joint]
        if entry["id"] != motor_id:
            raise ValueError(f"{path}: expected ID {motor_id} for {joint}")
        calibration[joint] = Calibration(
            motor_id, entry["range_min"], entry["range_max"], entry["homing_offset"]
        )
    return calibration


def checked_value(response, operation: str) -> int:
    """Return the SDK value or raise OSError on a communication or servo error."""
    value, result, error = response
    if result != sdk.COMM_SUCCESS or error:
        raise OSError(f"{operation} failed: communication={result}, servo={error}")
    return value


def read_motor(handler, bus, motor_id: int, joint: str) -> Calibration:
    """Verify the servo model and read its limits and signed homing offset."""
    label = f"{bus.getPortName()} {joint} (ID {motor_id})"
    model = checked_value(handler.ping(bus, motor_id), f"{label} ping")
    if model != STS3215_MODEL:
        raise ValueError(f"{label}: expected STS3215, got model {model}")

    def read(address: int) -> int:
        """Read one 16-bit register and check the servo response."""
        response = handler.read2ByteTxRx(bus, motor_id, address)
        return checked_value(response, f"{label} register {address}")

    minimum = read(MIN_POSITION)
    maximum = read(MAX_POSITION)
    raw = read(HOMING_OFFSET)
    # Feetech encodes the sign in bit 11 and the magnitude in bits 0–10.
    offset = -(raw & 0x7FF) if raw & 0x800 else raw
    return Calibration(motor_id, minimum, maximum, offset)


def query_arm(port: str) -> dict[str, Calibration]:
    """Read all six joint calibrations and close the serial port even on failure."""
    handler = sdk.PacketHandler(0)
    bus = sdk.PortHandler(port)
    calibration = {}
    try:
        if not bus.setBaudRate(1_000_000):
            raise OSError(f"{port}: cannot set baud rate")
        for motor_id, joint in enumerate(JOINTS, start=1):
            calibration[joint] = read_motor(handler, bus, motor_id, joint)
        return calibration
    finally:
        if bus.is_open:
            bus.closePort()


if __name__ == "__main__":
    for port in (FOLLOWER_ARM_PORT, LEADER_ARM_PORT):
        print(f"\n{port}")
        for joint, calibration in query_arm(port).items():
            print(f"{joint} (STS3215): {calibration}")
