import time

MAX_JOINTS = 6
JOINTS = ["Shoulder Pan", "Shoulder Pitch", "Elbow Pitch", "Wrist Pitch", "Wrist Roll", "Grabber"]
TICKS = 4096

def scripted_policy(obs, gain = 0.5, maxdelta = 0.005):
    deltas = []
    for x, t in zip(obs["q"], obs["target_q"]):
        d = gain * (t - x)
        deltas.append(max(-maxdelta, min(maxdelta, d)))
    return deltas
def run(arm, policy, target_q, hz, steps):
    for _ in range(steps):
        q = arm.read_joints()
        delta = policy({"q": q, "target_q": target_q})
        #print(len(q), len(delta))      # both should be 6
        arm.send_targets([x + d for x, d in zip(q, delta)])
        time.sleep(1.0 / hz)