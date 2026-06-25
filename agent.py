class Agent:
    def __init__(self, id, initial_state):
        self.id = id
        self.state = initial_state
        self.memory = [initial_state]  # stores past states

    def update_state(self, new_state):
        self.state = new_state
        self.memory.append(new_state)
        if len(self.memory) > 10:  # keep last 10
            self.memory.pop(0)

    def is_stable(self, tolerance=0.01):
        if len(self.memory) < 5:
            return False
        deltas = [abs(self.memory[i] - self.memory[i - 1]) for i in range(1, len(self.memory))]
        return all(d < tolerance for d in deltas[-3:])