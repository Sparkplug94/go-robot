# SO-101 on a 9×9 Go board

[scene.py](scene.py) places the arm, board and two stones in Newton's 3D viewer.
[motion.py](motion.py) adds a loop that moves the gripper over each stone.
Both use Isaac Lab's SO-101 model. Neither connects to hardware.

## Run the demos

Use a Linux x86-64 desktop with Git, uv, Python 3.12 and an OpenGL display.
Allow about 8 GB for the environment and internet access for the initial install
and NVIDIA robot asset download.

From the repository root, enter this directory so uv uses the simulation's
own lockfile and creates a separate `.venv`.

```bash
cd isaaclab
uv sync --locked
uv run --locked scene.py
```

Check that you see a black stone and a white stone on opposite intersections.
Drag with the left mouse button to turn the camera and scroll to move closer.
Close the window, then start the moving arm in the same directory.

```bash
uv run --locked motion.py
```

The gripper hovers over black, returns home, hovers over white and returns
home again. The stones stay fixed. Each move takes two seconds.

## See how the motion works

In `motion.py`, change `seconds_per_move` from `2.0` to `4.0` and rerun it.
The cycle now takes 16 seconds. The arm still visits exactly the same places
because the `poses` list specifies joint angles and the loop controls timing.
Restore `2.0` when you're done.

## A path to a digital twin

The following milestones are proposals. The first useful result is a recording
of one real reach that you can replay in the viewer with the arm unplugged.

### 1. Mirror the real arm

Keep LeRobot in the parent project's environment and Newton in this one.
Start with **one joint**. Record timestamped `shoulder_pan.pos` readings to
a file, then use them in place of the first angle in `motion.py`. Keep
`model.joint_q.assign(angles)` and `newton.eval_fk(...)` as they are.
Check that the simulated shoulder turns the same way, by the same amount,
and returns to the same starting pose.

Repeat for shoulder lift, elbow flex, wrist flex and wrist roll. Map by
joint name and calibrate each zero and direction. The installed LeRobot
SO-101 follower defaults to normalized readings. Its `use_degrees=True`
option gives degrees for those five joints, while Newton expects radians.
The stock gripper has a separate 0–100 scale. Track the suction pump's grip
and release commands separately.

Once replay works, stream the same readings live. Keep this path one-way.
Verify the hardware's hand-guiding mode separately before manual demonstrations.
The installed follower's `connect()` configures the motors even if the
application only calls `get_observation()` afterward.

### 2. Match the board and suction cup

Measure the cup tip relative to the wrist and the board relative to the base.
Compare the real and simulated tip at the center and all four corners. Joint
angles can agree even when the tip misses a stone.

For the demo board, columns `ABCDEFGHJ` increase along X and rows 1–9 increase
along Y toward the arm. Each step is 23 mm. Use E5 (0, 0), black C7 (−46, 46)
and white G3 (46, −46) in millimeters to check the mapping. Measure the real
board's spacing before using it.

### 3. Record one demonstration

Start with one stone at a fixed pickup spot and one target, E5. Record the
approach, suction on, lift, placement, release and retreat on a common clock.
Save joint readings, camera frames, pump events, target and outcome. Check
that the replay matches the video at pickup and release.

For learning from demonstrations, pair what the robot observed with what
the demonstrator did next. For teleoperation, log the commands actually
sent alongside the measured positions. For hand-guiding, label the next
measured pose as a derived target. A hand-guided trace contains no motor
commands. Confirm a successful pickup from the video, since a pump command
alone cannot tell you whether the stone stuck.

### 4. Preview a move before executing it

Keep playback and hardware execution separate. Preview a proposed trajectory
in Newton and check joint limits, speed, tool clearance and the starting pose.
The viewer alone cannot establish that a physical move is safe.

Later, give a separate hardware controller explicit authority to execute
a reviewed trajectory. Feed measured angles back to the viewer and compare
them with the requested angles. Stop execution on stale readings or excessive
tracking error. Never echo incoming measurements back as commands.

Once a single placement works, vary the target intersection and reserve some
demonstrations for evaluation. A first imitation model can learn the placement
motion while KataGo supplies the target.
