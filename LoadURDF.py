from ikpy.chain import Chain
import numpy as np

chain = Chain.from_urdf_file("so101_new_calib.urdf", tip="gripper_frame_link")
for i, joints in enumerate(chain.joints):
    print(i, joints.name, getattr(joints, "joint_type", "origin"))



q = np.zeros(len(chain.joints))
T = chain.forward_kinematics(q)
print(np.round(T[:3, 3], 4))      # tip position in meters

for i, j in enumerate(chain.joints):
    print(i, j.name, getattr(j, "link_type", "origin"))

def fk(q5):
        full = np.zeros(len(chain.joints))
        full[1:6] = q5
        return chain.forward_kinematics(full)[:3, 3]

print(fk([0, 0, 0, 0, 0]))
print(fk([0.5, 0.5, 0.5, 0.5, 0.5]))
print(fk([1, 1, 1, 1, 1]))


target = [0.25, 0.0, 0.15]

sol = chain.inverse_kinematics(target, initial_position=[0] * len(chain.joints))
back = chain.forward_kinematics(sol)[:3, 3]
print("Target:", target)
print("Solution:", sol[1:6])
print("Back:", back)


