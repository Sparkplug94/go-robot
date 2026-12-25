# Setup notes

1. located arm port in /dev/ by plugging/unplugging usb-c from motor control board

2. each motor on the arm ships with id = 1 by default, so when motors are daisy chained, all motors have the same id and cant be controlled by the board -> need to configure motors. plug each motor controller into the control board one at a time and assign ids (lerobot-setup-motors, see documentation). wowrobo did this for us, though, so we didnt have to do that

3. calibrated motors using lerobot-calibrate. interestingly, the motors store the calibration/limits directly on the board--they're trying to make the python easy for us by hiding the position feedback, homing offsets, position limits and PID control on the firmware. 

uv run lerobot-calibrate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM1 \
    --robot.id=go-master

    Calibration saved to /home/dylan/.var/app/com.visualstudio.code/cache/huggingface/lerobot/calibration/robots/so101_follower/go-master.json

uv run lerobot-calibrate \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM2 \
    --teleop.id=go-teacher

    Calibration saved to /home/dylan/.var/app/com.visualstudio.code/cache/huggingface/lerobot/calibration/teleoperators/so101_leader/go-teacher.json

4. Test teleoperation

uv run lerobot-teleoperate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM1 \
    --robot.id=go-master \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM2 \
    --teleop.id=go-teacher

worked!

5. cameras. connected camera through usb hub. it *didnt* work on the powered port (?) but worked on a normal port. weird. probably should check why that happened. the powered port actually didnt work for the robot either. the port with the lightning bolt on the usb-c hub. anyway

webcam port is /dev/video0