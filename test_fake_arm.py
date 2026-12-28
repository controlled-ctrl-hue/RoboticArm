from arm import FakeArm
from policy import scripted_policy, run

if __name__ == "__main__":
    Test1 = FakeArm(max_speed=1.0, dt=0.02)

    Target_q = [0.5, 0.5, 0.5, 0.5, 0.5, 0.5]

    run(Test1, scripted_policy, Target_q, 1000, 300)

    print ("Final joint positions:", Test1.read_joints())