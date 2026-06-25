import pytest
import networkx as nx
from engine import ReflectionEngine
from agent import Agent


class TestReflectionEngine:
    """Test suite for ReflectionEngine class"""
    
    @pytest.fixture
    def simple_graph(self):
        """Create a simple test graph with 3 agents"""
        G = nx.Graph()
        G.add_edges_from([(0, 1), (1, 2)])
        
        G.nodes[0]['agent'] = Agent(id=0, initial_state=0.0)
        G.nodes[1]['agent'] = Agent(id=1, initial_state=0.5)
        G.nodes[2]['agent'] = Agent(id=2, initial_state=1.0)
        
        return G
    
    def test_engine_initialization(self, simple_graph):
        """Test engine initializes correctly"""
        engine = ReflectionEngine(simple_graph)
        
        assert engine.graph is simple_graph
        assert len(engine.state_history) == 0
        assert len(engine.metrics_history) == 0
    
    def test_engine_reflect_once(self, simple_graph):
        """Test single reflection step"""
        engine = ReflectionEngine(simple_graph)
        metrics = engine.reflect_once()
        
        assert len(engine.state_history) == 1
        assert len(engine.metrics_history) == 1
        assert 'avg_state' in metrics
        assert 'variance' in metrics
        assert 'stable_agents' in metrics
        assert 'stability_ratio' in metrics
    
    def test_engine_metrics_calculation(self, simple_graph):
        """Test that metrics are calculated correctly"""
        engine = ReflectionEngine(simple_graph)
        
        # Initial states: [0.0, 0.5, 1.0]
        # Expected avg: 0.5
        engine.reflect_once()
        metrics = engine.metrics_history[0]
        
        assert 0.4 < metrics['avg_state'] < 0.6
        assert metrics['variance'] >= 0
        assert 0 <= metrics['stability_ratio'] <= 1
    
    def test_engine_not_converged_early(self, simple_graph):
        """Test that system not converged too early"""
        engine = ReflectionEngine(simple_graph)
        
        assert not engine.is_converged()
        engine.reflect_once()
        assert not engine.is_converged()
    
    def test_engine_step_count(self, simple_graph):
        """Test step counting"""
        engine = ReflectionEngine(simple_graph)
        
        assert engine.get_step_count() == 0
        engine.reflect_once()
        assert engine.get_step_count() == 1
        engine.reflect_once()
        assert engine.get_step_count() == 2
    
    def test_engine_convergence_eventually(self, simple_graph):
        """Test that system eventually converges"""
        engine = ReflectionEngine(simple_graph)
        
        # Run many steps
        for _ in range(100):
            engine.reflect_once()
            if engine.is_converged(tolerance=0.01):
                break
        
        # Should converge within 100 steps for this small graph
        assert engine.is_converged(tolerance=0.01)
