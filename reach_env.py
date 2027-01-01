import gymnasium as gym
import numpy as np
from gymnasium import spaces
import mujoco 
from pathlib import Path
from LoadURDF import fk

class ReachEnv(gym.Env):
    def __init__(self):
        path = Path(__file__).parent / "so101_new_calib.xml"   # use your actual filename
        self.model = mujoco.MjModel.from_xml_path(str(path))
        self.data = mujoco.MjData(model)
        MAX_DELTA = 0.05
        MAX_JOINTS = 5

        #copying max/min joint angles

        lower_limits = model.jnt_range[:5, 0].copy()
        upper_limits = model.jnt_range[:5,1].copy()

        self.observation_space = spaces.Box(low = lower_limits, high = upper_limits, shape = (13,) dtype = np.float32)
        self.action_space = spaces.Box()

            
            

    def reset(self, seed = None, options = None):
        pass

    def step(self, action):
        pass

    def _get_obs(self):