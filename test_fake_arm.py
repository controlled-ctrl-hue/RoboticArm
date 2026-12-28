from arm import FakeArm
from policy import scripted_policy, run

def steps_to_reach(gain, max_delta = 0.0005, tol = 0.01, max_steps = 2000):
    arm = FakeArm()
    target_q = [0.5] * 6
    for step in range(max_steps):
        q = arm.read_joints()
        delta = scripted_policy({"q": q, "target_q": target_q}, gain=gain, maxdelta=max_delta)
        arm.send_targets([x + d for x, d in zip(q, delta)])
        if all(abs(x - t) < tol for x, t in zip(q, target_q)):
            return step + 1
    return None

for gain in [10, 0.2, 0.3, 0.4, 1]:
    steps = steps_to_reach(gain)
    print(f"Gain {gain:.1f} reaches target in {steps} steps")


if __name__ == "__main__":
    Test1 = FakeArm(max_speed=1.0, dt=0.02)

    Target_q = [0.5, 0.5, 0.5, 0.5, 0.5, 0.5]

    run(Test1, scripted_policy, Target_q, 1000, 300)

    print("Final joint positions:", Test1.read_joints())