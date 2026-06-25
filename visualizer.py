import networkx as nx
import matplotlib.pyplot as plt
def visualize_graph(graph, highlight_unstable=False):
    pos = nx.spring_layout(graph)
    states = [graph.nodes[n]['agent'].state for n in graph.nodes]
    
    if highlight_unstable:
        colors = [
            'red' if not graph.nodes[n]['agent'].is_stable() else 'green'
            for n in graph.nodes
        ]
    else:
        colors = states  # color by state

    nx.draw(graph, pos, node_color=colors, with_labels=False, node_size=100, cmap=plt.cm.viridis)
    plt.show()