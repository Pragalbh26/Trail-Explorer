import gymnasium as gym
from gymnasium import spaces
import numpy as np
from stable_baselines3 import PPO

class TrailEnv(gym.Env):
    """Custom Environment that simulates hiking pacing and stamina drain."""
    def __init__(self, initial_stamina, hazard_weight, total_segments=10):
        super(TrailEnv, self).__init__()
        
        self.initial_stamina = initial_stamina
        self.hazard_weight = hazard_weight
        self.total_segments = total_segments
        
        # Action Space: 0 = Rest, 1 = Walk Slow, 2 = Normal Pace, 3 = Push Hard
        self.action_space = spaces.Discrete(4)
        
        # Observation Space: [Remaining Segments, Current Stamina, Hazard Weight]
        self.observation_space = spaces.Box(
            low=np.array([0, 0, 1.0]), 
            high=np.array([self.total_segments, 100.0, 5.0]), 
            dtype=np.float32
        )

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.current_segment = self.total_segments
        self.current_stamina = self.initial_stamina
        
        observation = np.array([self.current_segment, self.current_stamina, self.hazard_weight], dtype=np.float32)
        return observation, {}

    def step(self, action):
        # Base stats for actions [Stamina Cost, Time Taken]
        # High hazard_weight multiplies the stamina drain
        if action == 0:   # Rest
            stamina_change = 20.0
            time_taken = 15.0
            progress = 0
        elif action == 1: # Walk Slow
            stamina_change = -2.0 * self.hazard_weight
            time_taken = 10.0
            progress = 1
        elif action == 2: # Normal Pace
            stamina_change = -5.0 * self.hazard_weight
            time_taken = 5.0
            progress = 1
        elif action == 3: # Push Hard
            stamina_change = -10.0 * self.hazard_weight
            time_taken = 2.0
            progress = 1

        # Apply updates
        self.current_stamina = np.clip(self.current_stamina + stamina_change, 0, 100)
        self.current_segment -= progress

        terminated = False
        truncated = False
        
        # Default reward: Penalize taking too much time to encourage speed
        reward = -time_taken 

        # Crash condition: Agent collapsed from exhaustion
        if self.current_stamina <= 0:
            terminated = True
            reward = -100.0
        
        # Win condition: Agent finished the trail
        elif self.current_segment <= 0:
            terminated = True
            reward += 100.0

        observation = np.array([self.current_segment, self.current_stamina, self.hazard_weight], dtype=np.float32)
        return observation, reward, terminated, truncated, {}

def generate_route_strategy(user_profile, trail):
    """
    Spins up the PPO Agent, trains it briefly on the specific trail dynamics, 
    and returns the optimized step-by-step pacing plan.
    """
    # Get user's base stamina (defaulting to 100 if the profile is new/empty)
    initial_stamina = getattr(user_profile, 'base_stamina', 100.0)
    hazard_weight = trail.cv_hazard_weight

    # 1. Initialize the custom environment
    env = TrailEnv(initial_stamina=initial_stamina, hazard_weight=hazard_weight)

    # 2. Instantiate the Proximal Policy Optimization (PPO) model
    model = PPO("MlpPolicy", env, verbose=0)
    
    # 3. Train on the fly (1000 timesteps is fast enough for a real-time web API response)
    model.learn(total_timesteps=1000)

    # 4. Simulate one final deterministic run to extract the learned strategy
    obs, _ = env.reset()
    terminated = False
    strategy = []
    
    action_map = {0: "Rest", 1: "Walk Slow", 2: "Pace Normally", 3: "Push Hard"}
    
    while not terminated:
        # The agent predicts the best move based on current stamina and hazard level
        action, _states = model.predict(obs, deterministic=True)
        strategy.append(action_map[int(action)])
        
        obs, reward, terminated, truncated, _ = env.step(action)
        
        # Fail-safe to prevent infinite loops if the agent decides to rest endlessly
        if len(strategy) > 50:
            break

    # Determine if the agent survived the final simulation without stamina hitting 0
    survival_predicted = obs[1] > 0

    return survival_predicted, strategy