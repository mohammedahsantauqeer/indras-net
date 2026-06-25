class ReflectionEngine:
    def __init__(self, graph):
        self.graph = graph
        self.state_history = []  # list of full snapshots
        self.metrics_history = []  # track convergence metrics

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
        
        # Calculate metrics
        metrics = self._calculate_metrics()
        self.metrics_history.append(metrics)
        
        return metrics

    def _calculate_metrics(self):
        """Calculate system-wide convergence metrics"""
        states = [self.graph.nodes[n]['agent'].state for n in self.graph.nodes]
        avg_state = sum(states) / len(states) if states else 0
        state_variance = sum((s - avg_state) ** 2 for s in states) / len(states) if states else 0
        
        stable_count = sum(1 for n in self.graph.nodes if self.graph.nodes[n]['agent'].is_stable())
        stability_ratio = stable_count / len(self.graph.nodes) if self.graph.nodes else 0
        
        return {
            'avg_state': avg_state,
            'variance': state_variance,
            'stable_agents': stable_count,
            'stability_ratio': stability_ratio
        }

    def is_converged(self, tolerance=0.01):
        """Check if system has converged (all agents stable)"""
        if len(self.state_history) < 5:
            return False
        
        # All agents must be stable
        all_stable = all(
            self.graph.nodes[n]['agent'].is_stable(tolerance) 
            for n in self.graph.nodes
        )
        
        # Variance must be very low
        metrics = self.metrics_history[-1] if self.metrics_history else None
        low_variance = metrics and metrics['variance'] < tolerance if metrics else False
        
        return all_stable and low_variance

    def get_step_count(self):
        """Return current step number"""
        return len(self.state_history)
