import numpy
import gymnasium as gym
from scservo_sdk import PortHandler, sms_sts

MAX_JOINTS = 6

class Arm:
    Joints = ["Shoulder Pan", "Shoulder Pitch", "Elbow Pitch", "Wrist Pitch", "Wrist Roll", "Grabber"]

    def read_joints(self) -> list[float]:
        positions = []
        for i in range(MAX_JOINTS):
            pos, comm_result, error = packet.ReadPos(i + 1)
            if comm_result == 0:
                positions.append(pos * 360.0 / 4096.0)
        return positions
            

    def send_targets(self, q: list[float]):
        pass

class fakeArm(Arm):

    def fakeRead(self) -> list[float]:
        pass


port = PortHandler("/dev/ttyACM0")
packet = sms_sts(port)

port.openPort()
port.setBaudRate(1_000_000)

servo_id = 1
pos, comm_result, error = packet.ReadPos(servo_id)
if comm_result == 0:
    deg = pos * 360.0 / 4096.0



port.closePort()