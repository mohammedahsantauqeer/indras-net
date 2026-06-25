from collections import deque


class Agent:
    def __init__(self, id, initial_state):
        self.id = id
        self.state = initial_state
        self.memory = deque([initial_state], maxlen=10)  # Auto-evicts old entries

    def update_state(self, new_state):
        self.state = new_state
        self.memory.append(new_state)

    def is_stable(self, tolerance=0.01):
        if len(self.memory) < 5:
            return False
        deltas = [abs(self.memory[i] - self.memory[i - 1]) for i in range(1, len(self.memory))]
        return all(d < tolerance for d in deltas[-3:])

    def get_state_variance(self):
        """Calculate variance of recent states"""
        if len(self.memory) < 2:
            return 0
        avg = sum(self.memory) / len(self.memory)
        return sum((s - avg) ** 2 for s in self.memory) / len(self.memory)
