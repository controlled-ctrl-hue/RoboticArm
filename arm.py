import math
from abc import ABC, abstractmethod

MAX_JOINTS = 6
JOINTS = ["Shoulder Pan", "Shoulder Pitch", "Elbow Pitch", "Wrist Pitch", "Wrist Roll", "Grabber"]
TICKS = 4096



class Arm(ABC):
    @abstractmethod
    def read_joints(self) -> list[float]:       # radians, in JOINTS order
        ...

    @abstractmethod
    def send_targets(self, q: list[float]) -> None:   # radians
        ...

    def close(self) -> None:
        pass

class FakeArm(ABC):

    def __init__(self, max_speed=1.0, dt=0.02):
        self.q = [0.0] * len(JOINTS)
        self.target = [0.0] * len(JOINTS)
        self.step = max_speed * dt

    def send_targets(self, q):
        self.target = list(q)

    def read_joints(self):
        for i in range(len(self.q)):
            delta = self.target[i] - self.q[i]
            self.q[i]+= max(-self.step, min(self.step, delta))
        return list(self.q)

class RealArm(Arm):
    def __init__(self, port_name, ids=(1, 2, 3, 4, 5, 6),
                signs=(1, 1, 1, 1, 1, 1), offsets=(2048,) * 6,
                limits=((-math.pi, math.pi),) * 6, speed=300, acc=20):
        from scservo_sdk import PortHandler, sms_sts
        self.port = PortHandler(port_name)
        if not self.port.openPort():
            raise RuntimeError(f"could not open {port_name}")
        self.port.setBaudRate(1_000_000)
        self.packet = sms_sts(self.port)
        self.ids, self.signs, self.offsets = ids, signs, offsets
        self.limits, self.speed, self.acc = limits, speed, acc

    def read_joints(self) -> list[float]:
        positions = []
        for i in range(MAX_JOINTS):
            pos, comm_result, error = packet.ReadPos(i + 1)
            if comm_result == 0:
                positions.append(pos * 360.0 / 4096.0)
            else: print(f"Error reading joint {i + 1}: comm_result={comm_result}, error={error}")
        return positions
            

    def send_targets(self, q: list[float]):
        for i in range(MAX_JOINTS):
            packet.WritePos(i + 1, int(q[i] * 4096.0 / 360.0))

    def close(self) -> None:
        self.port.closePort()