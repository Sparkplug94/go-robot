"""A still SO-101 and a 9×9 Go board. All distances are in metres."""
import newton
import warp as wp
from isaaclab_assets.robots.so101 import SO101_CFG
from isaaclab.utils.assets import retrieve_file_path


def at(x, y, z):
    """Return a transform at the given coordinates in metres with no rotation."""
    return wp.transform(wp.vec3(x, y, z), wp.quat_identity())


scene = newton.ModelBuilder()

# The arm faces the board's centre at (0, 0).
scene.add_usd(retrieve_file_path(SO101_CFG.spawn.usd_path), xform=at(0, 0.24, 0))
# Joint angles in radians: pan, shoulder, elbow, wrist bend, wrist roll, gripper.
scene.joint_q[:] = [0, -0.45, 0.35, 1.3, 0, 0.35]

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

# Compute the pose once, then just draw it.
model = scene.finalize()
state = model.state()
newton.eval_fk(model, model.joint_q, model.joint_qd, state)

viewer = newton.viewer.ViewerGL(width=1200, height=800, vsync=True)
viewer.set_model(model)
viewer.set_camera(wp.vec3(-0.45, -0.28, 0.49), pitch=-34, yaw=33)
while viewer.is_running():
    viewer.begin_frame(0.0)
    viewer.log_state(state)
    viewer.end_frame()
