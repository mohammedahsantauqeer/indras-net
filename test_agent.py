import pytest
from agent import Agent


class TestAgent:
    """Test suite for Agent class"""
    
    def test_agent_initialization(self):
        """Test that agent initializes with correct values"""
        agent = Agent(id=0, initial_state=0.5)
        assert agent.id == 0
        assert agent.state == 0.5
        assert len(agent.memory) == 1
        assert agent.memory[0] == 0.5
    
    def test_agent_update_state(self):
        """Test that state updates are recorded"""
        agent = Agent(id=0, initial_state=0.5)
        agent.update_state(0.6)
        
        assert agent.state == 0.6
        assert len(agent.memory) == 2
        assert agent.memory[-1] == 0.6
    
    def test_agent_memory_max_length(self):
        """Test that memory respects maxlen=10"""
        agent = Agent(id=0, initial_state=0.5)
        
        for i in range(15):
            agent.update_state(0.5 + i * 0.01)
        
        assert len(agent.memory) == 10
    
    def test_agent_stability_false_insufficient_history(self):
        """Test that agent not stable with < 5 states"""
        agent = Agent(id=0, initial_state=0.5)
        agent.update_state(0.501)
        agent.update_state(0.501)
        
        assert not agent.is_stable()
    
    def test_agent_stability_true_converged(self):
        """Test that agent is stable when converged"""
        agent = Agent(id=0, initial_state=0.5)
        
        # Update with tiny deltas
        for _ in range(5):
            agent.update_state(0.5005)
        
        assert agent.is_stable(tolerance=0.01)
    
    def test_agent_stability_false_diverging(self):
        """Test that agent not stable when diverging"""
        agent = Agent(id=0, initial_state=0.5)
        
        # Large state swings
        agent.update_state(0.2)
        agent.update_state(0.8)
        agent.update_state(0.3)
        agent.update_state(0.9)
        agent.update_state(0.4)
        
        assert not agent.is_stable(tolerance=0.01)
    
    def test_agent_state_variance(self):
        """Test state variance calculation"""
        agent = Agent(id=0, initial_state=0.5)
        agent.update_state(0.5)
        agent.update_state(0.5)
        
        variance = agent.get_state_variance()
        assert variance == 0.0  # All states identical
    
    def test_agent_state_variance_nonzero(self):
        """Test variance with varying states"""
        agent = Agent(id=0, initial_state=0.0)
        agent.update_state(1.0)
        agent.update_state(0.0)
        agent.update_state(1.0)
        
        variance = agent.get_state_variance()
        assert variance > 0
