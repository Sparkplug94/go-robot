"""Move the SO-101 gripper over black, then white, and repeat."""
import time

import newton
import numpy as np
import warp as wp
from isaaclab_assets.robots.so101 import SO101_CFG
from isaaclab.utils.assets import retrieve_file_path


def at(x, y, z):
    """Return a transform at the given coordinates in metres with no rotation."""
    return wp.transform(wp.vec3(x, y, z), wp.quat_identity())


scene = newton.ModelBuilder()

# The arm faces the board's centre at (0, 0).
scene.add_usd(retrieve_file_path(SO101_CFG.spawn.usd_path), xform=at(0, 0.24, 0))

# Body -1 fixes a shape to the world. Box sizes are half-extents.
wood = (0.85, 0.48, 0.17)
black = (0.012, 0.012, 0.012)
white = (0.98, 0.98, 0.98)
scene.add_shape_box(-1, xform=at(0, 0, 0.01), hx=0.105, hy=0.105, hz=0.01, color=wood)

spacing = 0.023
for i in range(-4, 5):
    d = i * spacing
    scene.add_shape_box(-1, xform=at(d, 0, 0.02), hx=0.00065, hy=4 * spacing, hz=0.0002, color=black)
    scene.add_shape_box(-1, xform=at(0, d, 0.02), hx=4 * spacing, hy=0.00065, hz=0.0002, color=black)

# Two stones on opposite intersections.
for x, y, color in [(-2, 2, black), (2, -2, white)]:
    scene.add_shape_ellipsoid(-1, xform=at(x * spacing, y * spacing, 0.025), rx=0.011, ry=0.011, rz=0.005, color=color)

# Joint angles in radians: pan, shoulder, elbow, wrist bend, wrist roll, gripper.
home = np.array([0, -0.45, 0.35, 1.3, 0, 0.35])
over_black = np.array([0.371, -0.014, 0.474, 1.110, 0, 0.08])
over_white = np.array([-0.097, 0.724, -0.625, 1.471, 0, 0.08])
poses = [home, over_black, home, over_white, home]
seconds_per_move = 2.0

model = scene.finalize()
state = model.state()
viewer = newton.viewer.ViewerGL(width=1200, height=800, vsync=True)
viewer.set_model(model)
viewer.set_camera(wp.vec3(-0.45, -0.28, 0.49), pitch=-34, yaw=33)

start = time.monotonic()
while viewer.is_running():
    # Blend between consecutive poses, slowing down at each end.
    elapsed = time.monotonic() - start
    move = (elapsed / seconds_per_move) % (len(poses) - 1)
    i = int(move)
    t = move - i
    blend = (1 - np.cos(np.pi * t)) / 2
    angles = (1 - blend) * poses[i] + blend * poses[i + 1]

    # Forward kinematics turns joint angles into positions for each arm link.
    model.joint_q.assign(angles)
    newton.eval_fk(model, model.joint_q, model.joint_qd, state)

    viewer.begin_frame(elapsed)
    viewer.log_state(state)
    viewer.end_frame()
