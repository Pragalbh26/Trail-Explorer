from stable_baselines3 import PPO
from core.rl_env import TrailRoutingEnv

print("Initializing Trail Environment...")
# Create the environment with randomized, difficult parameters to train robustness
env = TrailRoutingEnv(trail_length=20.0, user_stamina=100.0, hazard_weight=2.5)

print("Building the PPO Agent...")
# MlpPolicy uses a standard neural network for the agent's brain
model = PPO("MlpPolicy", env, verbose=1, learning_rate=0.0003)

print("Training for 10,000 timesteps. Please wait...")
model.learn(total_timesteps=10000)

print("Training complete. Saving weights...")
model.save("ppo_trail_agent")
print("Saved as pppo_trail_agent.zip!")