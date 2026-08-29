import numpy as np
from gymnasium import Env, spaces
import levels

class GameEnv(Env):
    # Consts: 
    V_X = 1
    V_Y_0 = 3
    G = 1.5  # g = 1.5 unit/s^2 -> i want jump len to be = 4 with max h = 3
    HEIGHT = 10
    VISION_WIDTH = 10

    def __init__(self):
        self.x = 0
        self.y = 0
        self.level = levels.level1()

        self.player_vel_y = 0

        self.obstacle_list = [] # list of dics, every value is : obstacle x; eight; width

        # 0: air, 1: player, 2: cube, 3: spikes, 4: win-> if the player touch a 4 it wins, so no fixed len for levels
        self.observation_space = spaces.Box(
            low=0,
            high=4,
            shape=(HEIGHT, VISION_WIDTH),
            dtype=np.int8
        )

        self.action_space = spaces.Discrete(2) # 0: don't jump, 1: jump
        # note: when you're in the middle of a jump (it lasts 4 secs) you basically 
        # have no control till you touch either the ground or the top of an obstacle

    def reset(self, seed = None, options = None):
        super().reset(seed=seed, options = options)

        self.x = 0
        self.y = 0

        return (self._get_obs(), {})

    def _get_obs(self):
        obs = self.level[self.x:VISION_WIDTH, self.y:HEIGHT]
        return obs
        

    def step(self):
        pass

    