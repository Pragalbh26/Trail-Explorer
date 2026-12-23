import gymnasium as gym
from gymnasium import spaces
import numpy as np

class TrailRoutingEnv(gym.Env):
    """
    Custom RL Environment where the agent learns to traverse a trail segment
    without exhausting the user's stamina, adapting to CV hazard weights.
    """
    def __init__(self, trail_length=10.0, user_stamina=100.0, hazard_weight=1.0):
        super(TrailRoutingEnv, self).__init__()
        self.trail_length = trail_length
        self.initial_stamina = user_stamina
        self.hazard_weight = max(1.0, hazard_weight) # Minimum weight is 1.0 (clear path)
        
        # Action Space: 0 (Cautious), 1 (Normal), 2 (Fast)
        self.action_space = spaces.Discrete(3)
        
        # Observation Space: [Current Distance, Remaining Stamina]
        self.observation_space = spaces.Box(
            low=np.array([0.0, 0.0], dtype=np.float32), 
            high=np.array([500.0, 500.0], dtype=np.float32), 
            dtype=np.float32
        )
        
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.current_distance = 0.0
        self.stamina = self.initial_stamina
        return np.array([self.current_distance, self.stamina], dtype=np.float32), {}
        
    def step(self, action):
        # Calculate distance covered and stamina drained based on action & hazards
        if action == 0:   # Cautious (slow but saves energy on bad terrain)
            dist = 1.0
            stam_drain = 1.0 * (self.hazard_weight * 0.5)
        elif action == 1: # Normal
            dist = 2.0
            stam_drain = 2.5 * self.hazard_weight
        else:             # Fast (highly punishing on hazardous terrain)
            dist = 4.0
            stam_drain = 6.0 * (self.hazard_weight * 1.5)
            
        self.current_distance += dist
        self.stamina -= stam_drain
        
        # Reward Logic (The core of Reinforcement Learning)
        reward = 0
        terminated = False
        
        if self.stamina <= 0:
            reward = -100 # Massive penalty for exhausting the hiker
            terminated = True
        elif self.current_distance >= self.trail_length:
            reward = 50 + self.stamina # Bonus for finishing, scaled by remaining energy
            terminated = True
        else:
            reward = -1 # Small penalty per step to encourage finishing efficiently
            
        return np.array([self.current_distance, self.stamina], dtype=np.float32), reward, terminated, False, {}