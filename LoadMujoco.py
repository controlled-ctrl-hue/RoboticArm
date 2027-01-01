import mujoco
import numpy as np
from pathlib import Path

from LoadURDF import fk

path = Path(__file__).parent / "so101_new_calib.xml"   # use your actual filename
model = mujoco.MjModel.from_xml_path(str(path))
data = mujoco.MjData(model)

print("joints:", model.njnt, "actuators:", model.nu)
for i in range(model.njnt):
    print(i, mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, i))
for i in range(model.nu):
    print("actuator", i, mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_ACTUATOR, i))
print("sites:", [mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_SITE, i) for i in range(model.nsite)])
print("bodies:", [mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, i) for i in range(model.nbody)])


q5 = [0.0, 0.5, 0.0, 0.0, 0.0]
data.qpos[:5] = q5                 # joint order must match; check the printout
mujoco.mj_forward(model, data)     # computes positions without stepping physics
tip = data.body("gripper").xpos    # swap in the real body or site name
print(tip, fk(q5))

def mj_tip(q5):
    data.qpos[:5] = q5
    mujoco.mj_forward(model, data)
    return data.site("gripperframe").xpos - data.site("baseframe").xpos   # relative to the base

print(mj_tip([0, 0, 0, 0, 0]), fk([0, 0, 0, 0, 0]))
print(mj_tip([0, 0.5, 0, 0, 0]), fk([0, 0.5, 0, 0, 0]))
print(mj_tip([0, 0, 0.5, 0, 0]), fk([0, 0, 0.5, 0, 0]))