import networkx as nx
import matplotlib.pyplot as plt


def visualize_graph(graph, step, highlight_unstable=False, save_frame=False):
    """Visualize the graph with node colors representing state or stability
    
    Args:
        graph: NetworkX graph with agents
        step: Current simulation step
        highlight_unstable: If True, color by stability (red=unstable, green=stable)
                           If False, color by state value
        save_frame: If True, save frame as image
    """
    plt.clf()
    
    pos = nx.spring_layout(graph, seed=42, k=0.5, iterations=20)
    states = [graph.nodes[n]['agent'].state for n in graph.nodes]
    
    if highlight_unstable:
        colors = [
            'red' if not graph.nodes[n]['agent'].is_stable() else 'green'
            for n in graph.nodes
        ]
        cmap = None
    else:
        colors = states
        cmap = plt.cm.viridis
    
    nx.draw_networkx_nodes(
        graph, pos,
        node_color=colors,
        node_size=100,
        cmap=cmap,
        vmin=0,
        vmax=1 if not highlight_unstable else None
    )
    nx.draw_networkx_edges(graph, pos, alpha=0.2, width=0.5)
    
    plt.title(f"Step {step} - Agent States")
    plt.axis('off')
    
    if save_frame:
        plt.savefig(f'frames/frame_{step:04d}.png', dpi=80, bbox_inches='tight')
    
    plt.pause(0.01)


def plot_metrics(metrics_history):
    """Plot convergence metrics over time
    
    Args:
        metrics_history: List of metric dicts from engine
    """
    steps = list(range(len(metrics_history)))
    variances = [m['variance'] for m in metrics_history]
    stability_ratios = [m['stability_ratio'] for m in metrics_history]
    avg_states = [m['avg_state'] for m in metrics_history]
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    
    # Variance plot
    axes[0].plot(steps, variances, 'b-', linewidth=2)
    axes[0].set_xlabel('Step')
    axes[0].set_ylabel('State Variance')
    axes[0].set_title('Variance Over Time')
    axes[0].grid(True, alpha=0.3)
    
    # Stability ratio plot
    axes[1].plot(steps, stability_ratios, 'g-', linewidth=2)
    axes[1].set_xlabel('Step')
    axes[1].set_ylabel('Stable Agents Ratio')
    axes[1].set_title('Stability Over Time')
    axes[1].set_ylim([0, 1])
    axes[1].grid(True, alpha=0.3)
    
    # Average state plot
    axes[2].plot(steps, avg_states, 'r-', linewidth=2)
    axes[2].set_xlabel('Step')
    axes[2].set_ylabel('Average State')
    axes[2].set_title('Average State Over Time')
    axes[2].set_ylim([0, 1])
    axes[2].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
