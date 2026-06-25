import networkx as nx
import random
from agent import Agent


def build_graph(num_agents=None, edge_probability=None, seed=None):
    """Build Erdős-Rényi graph populated with agents
    
    Args:
        num_agents: Number of nodes (uses config if None)
        edge_probability: Connection probability (uses config if None)
        seed: Random seed for reproducibility
    """
    if seed is not None:
        random.seed(seed)
        nx.seed(seed)
    
    if num_agents is None:
        from config import NUM_AGENTS
        num_agents = NUM_AGENTS
    
    if edge_probability is None:
        from config import EDGE_PROBABILITY
        edge_probability = EDGE_PROBABILITY
    
    G = nx.erdos_renyi_graph(n=num_agents, p=edge_probability)

    for node in G.nodes():
        initial_state = random.uniform(0, 1)
        G.nodes[node]['agent'] = Agent(id=node, initial_state=initial_state)

    return G
