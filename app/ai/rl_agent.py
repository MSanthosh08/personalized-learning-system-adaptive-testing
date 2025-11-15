# app/ai/rl_agent.py
import random

class RLAgent:
    def __init__(self):
        self.q_table = {}
        self.actions = ["easy", "medium", "hard"]

    def get_state(self, accuracy: float) -> str:
        if accuracy < 0.4:
            return "low"
        elif accuracy < 0.7:
            return "mid"
        return "high"

    def choose_action(self, state: str, epsilon: float = 0.2) -> str:
        if state not in self.q_table:
            self.q_table[state] = {a: 0 for a in self.actions}
        if random.random() < epsilon:
            return random.choice(self.actions)
        return max(self.q_table[state], key=self.q_table[state].get)

    def update(self, state: str, action: str, reward: float, next_state: str, alpha: float = 0.1, gamma: float = 0.9):
        if state not in self.q_table:
            self.q_table[state] = {a: 0 for a in self.actions}
        if next_state not in self.q_table:
            self.q_table[next_state] = {a: 0 for a in self.actions}
        old = self.q_table[state][action]
        next_max = max(self.q_table[next_state].values())
        self.q_table[state][action] = old + alpha * (reward + gamma * next_max - old)
    def get_q_table(self):
        return self.q_table