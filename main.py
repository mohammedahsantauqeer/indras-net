import argparse
import matplotlib.pyplot as plt
from graph_builder import build_graph
from engine import ReflectionEngine
from visualizer import visualize_graph, plot_metrics
from config import EPOCHS


def main():
    parser = argparse.ArgumentParser(description="Indra's Net: Multi-agent reflection simulation")
    parser.add_argument('--agents', type=int, default=None, help='Number of agents')
    parser.add_argument('--edge-prob', type=float, default=None, help='Edge connection probability (0-1)')
    parser.add_argument('--epochs', type=int, default=None, help='Maximum number of simulation steps')
    parser.add_argument('--seed', type=int, default=None, help='Random seed for reproducibility')
    parser.add_argument('--tolerance', type=float, default=0.01, help='Convergence tolerance')
    parser.add_argument('--no-animate', action='store_true', help='Skip real-time animation')
    parser.add_argument('--plot-metrics', action='store_true', help='Plot convergence metrics at end')
    parser.add_argument('--save-frames', action='store_true', help='Save animation frames to disk')
    
    args = parser.parse_args()
    
    # Use CLI args or defaults
    max_epochs = args.epochs if args.epochs is not None else EPOCHS
    
    print(f"🌐 Initializing Indra's Net...")
    print(f"   Agents: {args.agents or 'default'}")
    print(f"   Edge Probability: {args.edge_prob or 'default'}")
    print(f"   Max Epochs: {max_epochs}")
    print(f"   Seed: {args.seed or 'random'}")
    
    # Build graph
    G = build_graph(
        num_agents=args.agents,
        edge_probability=args.edge_prob,
        seed=args.seed
    )
    
    engine = ReflectionEngine(G)
    
    if not args.no_animate:
        plt.ion()
    
    print(f"\n🔄 Starting simulation...\n")
    
    try:
        for step in range(max_epochs):
            metrics = engine.reflect_once()
            
            # Print progress
            if step % 10 == 0:
                print(f"Step {step:3d} | Variance: {metrics['variance']:.6f} | "
                      f"Stable: {metrics['stable_agents']}/{len(G.nodes())} | "
                      f"Avg State: {metrics['avg_state']:.4f}")
            
            # Visualize
            if not args.no_animate:
                visualize_graph(G, step, save_frame=args.save_frames)
            
            # Check convergence
            if engine.is_converged(tolerance=args.tolerance):
                print(f"\n✅ CONVERGED at step {step}!")
                print(f"   Final Variance: {metrics['variance']:.8f}")
                print(f"   Stable Agents: {metrics['stable_agents']}/{len(G.nodes())}")
                break
    
    except KeyboardInterrupt:
        print("\n\n⏹️  Simulation interrupted by user")
    
    finally:
        if not args.no_animate:
            plt.ioff()
        
        print(f"\n📊 Simulation completed at step {engine.get_step_count()}")
        
        # Plot metrics if requested
        if args.plot_metrics and engine.metrics_history:
            print("📈 Generating metrics plots...")
            plot_metrics(engine.metrics_history)


if __name__ == "__main__":
    main()
