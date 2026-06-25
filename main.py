from graph_builder import build_graph
from engine import ReflectionEngine
from visualizer import visualize_graph
from config import EPOCHS

import matplotlib.pyplot as plt

def main():
    G = build_graph()
    engine = ReflectionEngine(G)

    plt.ion()
    for step in range(EPOCHS):
        engine.reflect_once()
        visualize_graph(G, step)
    plt.ioff()
    plt.show()

if __name__ == "__main__":
    main()