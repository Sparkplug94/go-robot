import scservo_sdk as sdk
from constants import FOLLOWER_ARM_PORT, LEADER_ARM_PORT

handler = sdk.PacketHandler(0)

for port in [FOLLOWER_ARM_PORT, LEADER_ARM_PORT]:
    bus = sdk.PortHandler(port)
    bus.setBaudRate(1_000_000)

    print(f"\n{port}")
    for motor_id in range(1, 7):
        model, result, error = handler.ping(bus, motor_id)
        print(f"ID {motor_id}: model={model}, result={result}, error={error}")

    for motor_id in range(1, 7):
        
        minimum, _, _ = handler.read2ByteTxRx(bus, motor_id, 9)
        maximum, _, _ = handler.read2ByteTxRx(bus, motor_id, 11)
        offset, _, _ = handler.read2ByteTxRx(bus, motor_id, 31)

        print(f"ID {motor_id}: min={minimum}, max={maximum}, offset={offset}")

    bus.closePort()

    