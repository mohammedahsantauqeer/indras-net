import networkx as nx
import random
from agent import Agent
from config import NUM_AGENTS, EDGE_PROBABILITY

def build_graph():
    G = nx.erdos_renyi_graph(n=NUM_AGENTS, p=EDGE_PROBABILITY)

    for node in G.nodes():
        initial_state = random.uniform(0, 1)
        G.nodes[node]['agent'] = Agent(id=node, initial_state=initial_state)

    return G