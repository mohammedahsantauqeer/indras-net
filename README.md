# Indra's Net 🌐

A multi-agent simulation system where agents (nodes in a network graph) influence each other over time. Named after the Buddhist concept of Indra's Net (a metaphor for infinite interconnection), this system models how influence propagates through interconnected systems using a reflection-based consensus algorithm.

## What It Does

Agents are placed on a random Erdős-Rényi network graph. Each iteration, every agent's state becomes the average of its neighbors' states and its own state. Over time, agents synchronize toward similar values—demonstrating consensus dynamics and collective convergence.

```
Initial States: [0.1, 0.8, 0.3, 0.9, ...]
         ↓
   Reflection Engine
         ↓
Converged States: [0.5, 0.5, 0.5, 0.5, ...]
```

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

### Run with defaults (50 agents, 100 epochs)
```bash
python main.py
```

### Run with custom parameters
```bash
python main.py --agents 100 --edge-prob 0.15 --epochs 200 --seed 42
```

### Run without animation (faster)
```bash
python main.py --no-animate
```

### View convergence metrics
```bash
python main.py --plot-metrics
```

### Run tests
```bash
pytest test_agent.py test_engine.py -v
```

## CLI Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--agents` | int | config.py | Number of agents in the network |
| `--edge-prob` | float | config.py | Edge connection probability (0-1) |
| `--epochs` | int | config.py | Max simulation steps |
| `--seed` | int | None | Random seed (for reproducibility) |
| `--tolerance` | float | 0.01 | Convergence threshold |
| `--no-animate` | flag | False | Skip real-time visualization |
| `--plot-metrics` | flag | False | Show convergence plots at end |
| `--save-frames` | flag | False | Save frames to `frames/` directory |

## Architecture

```
agent.py           Agent class with state memory & stability detection
graph_builder.py   Constructs Erdős-Rényi graph, populates with agents
engine.py          ReflectionEngine: consensus algorithm & convergence tracking
visualizer.py      Real-time graph visualization & metrics plotting
config.py          Configuration defaults
main.py            CLI entry point with argument parsing
test_agent.py      Unit tests for Agent class
test_engine.py     Unit tests for ReflectionEngine
```

## How It Works

### 1. Graph Construction (`graph_builder.py`)
- Creates a random graph using Erdős-Rényi model
- Assigns each node an Agent with random initial state (0-1)

### 2. Reflection Engine (`engine.py`)
- Each iteration:
  - For each agent: `new_state = avg(neighbors' states + own state)`
  - Update all agents simultaneously
  - Track metrics (variance, stability ratio)
- Detects convergence when:
  - All agents are "stable" (state changes < tolerance)
  - System variance drops below threshold

### 3. Visualization (`visualizer.py`)
- Real-time network graph with node colors representing state
- Convergence metrics: variance, stability ratio, average state
- Optional frame saving for video generation

### 4. Agent Stability (`agent.py`)
- Agents track their last 10 states in a deque
- Stable if last 3 state changes < tolerance
- Useful for detecting when individual agents have converged

## Key Improvements (v2)

✅ **Convergence Detection** — Stops simulation early when system stabilizes  
✅ **Real-time Metrics** — Track variance, stability ratio, average state  
✅ **Fixed Visualization** — Proper animation without blocking  
✅ **CLI Arguments** — Experiment with different parameters  
✅ **Memory Efficiency** — Use deque for bounded agent history  
✅ **Comprehensive Tests** — Unit tests for Agent and Engine  
✅ **Better Logging** — Progress output every 10 steps  

## Example Runs

### Small network (quick convergence)
```bash
python main.py --agents 20 --edge-prob 0.3 --seed 123
```

### Large sparse network (slow convergence)
```bash
python main.py --agents 200 --edge-prob 0.05 --plot-metrics
```

### Reproducible experiment
```bash
python main.py --agents 50 --edge-prob 0.1 --seed 42 --no-animate --plot-metrics
```

## Observations

- **Denser networks** converge faster (high `edge-prob`)
- **Sparse networks** take longer (low `edge-prob`)
- **Initial diversity** in states extends convergence time
- **All agents converge toward weighted average** of initial states
- **Stable detection threshold** affects when simulation exits

## Future Ideas

- [ ] Weighted edges (variable influence strength)
- [ ] Multiple consensus states (clustering)
- [ ] Adversarial agents (resistant to influence)
- [ ] Time-varying network topology
- [ ] Different update rules (median, weighted avg, etc.)
- [ ] Export simulation data for analysis

## References

- Indra's Net (Buddhist philosophy): https://en.wikipedia.org/wiki/Indra%27s_net
- Consensus Dynamics: https://en.wikipedia.org/wiki/Consensus_(computer_science)
- Erdős-Rényi Graphs: https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93R%C3%A9nyi_model
