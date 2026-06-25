class ReflectionEngine:
    def __init__(self, graph):
        self.graph = graph
        self.state_history = []  # list of full snapshots

    def reflect_once(self):
        new_states = {}

        for node in self.graph.nodes:
            agent = self.graph.nodes[node]['agent']
            neighbors = list(self.graph.neighbors(node))
            neighbor_states = [self.graph.nodes[n]['agent'].state for n in neighbors]
            avg_state = (sum(neighbor_states) + agent.state) / (len(neighbor_states) + 1)
            new_states[node] = avg_state

        for node, new_state in new_states.items():
            self.graph.nodes[node]['agent'].update_state(new_state)

        # Store snapshot
        snapshot = {node: self.graph.nodes[node]['agent'].state for node in self.graph.nodes}
        self.state_history.append(snapshot)