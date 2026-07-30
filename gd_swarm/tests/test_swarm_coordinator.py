from src.swarm_coordinator import AgentState, SwarmConfig, SwarmCoordinator


def test_default_config():
    cfg = SwarmConfig()
    assert cfg.num_agents == 3


def test_register_agent():
    coord = SwarmCoordinator()
    agent = AgentState("drone_1", 0.0, 0.0, 1.0, 0.0)
    coord.register_agent(agent)
    assert "drone_1" in coord.agents


def test_unregister_agent():
    coord = SwarmCoordinator()
    agent = AgentState("drone_1", 0.0, 0.0, 1.0, 0.0)
    coord.register_agent(agent)
    coord.unregister_agent("drone_1")
    assert "drone_1" not in coord.agents


def test_formation_offsets():
    coord = SwarmCoordinator(SwarmConfig(num_agents=4))
    offsets = coord.formation_offsets()
    assert len(offsets) == 4
