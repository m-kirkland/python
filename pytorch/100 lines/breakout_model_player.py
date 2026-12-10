"""Watch a trained DQN play Breakout.

Usage: python play.py best_model_42.0
"""
import random
import sys

import ale_py
import gymnasium as gym
import numpy as np
import torch
import torch.nn as nn
from stable_baselines3.common.atari_wrappers import MaxAndSkipEnv


# Must match the training class so torch.load can rebuild the model
class DQN(nn.Module):
    def __init__(self, nb_actions):
        super().__init__()
        self.network = nn.Sequential(
            nn.Conv2d(4, 32, 8, stride=4), nn.ReLU(),
            nn.Conv2d(32, 64, 4, stride=2), nn.ReLU(),
            nn.Conv2d(64, 64, 3, stride=1), nn.ReLU(),
            nn.Flatten(),
            nn.Linear(3136, 512), nn.ReLU(),
            nn.Linear(512, nb_actions),
        )

    def forward(self, x):
        return self.network(x / 255)


gym.register_envs(ale_py)

model = torch.load("/Users/micha/Python/pytorch/100 lines/best_model_102.0", map_location="cpu", weights_only=False)
model.eval()

env = gym.make("BreakoutNoFrameskip-v4", render_mode="human")
# Same order as the ORIGINAL notebook. If you trained with the fixed order,
# move the MaxAndSkipEnv line to just above ResizeObservation.
env = gym.wrappers.ResizeObservation(env, (84, 84))
env = gym.wrappers.GrayscaleObservation(env)
env = gym.wrappers.FrameStackObservation(env, 4)
env = MaxAndSkipEnv(env, skip=4)

for game in range(5):
    obs, info = env.reset()
    lives = info["lives"]
    obs, _, terminated, truncated, info = env.step(1)  # FIRE to serve
    score = 0

    while not (terminated or truncated):
        if info["lives"] < lives:  # lost a life, so serve again
            lives = info["lives"]
            action = 1
        elif random.random() < 0.01:  # a little randomness avoids loops
            action = env.action_space.sample()
        else:
            with torch.no_grad():
                x = torch.as_tensor(np.asarray(obs)).unsqueeze(0)
                action = model(x).argmax(dim=1).item()

        obs, reward, terminated, truncated, info = env.step(action)
        score += reward

    print(f"Game {game + 1}: {score:.0f}")

env.close()