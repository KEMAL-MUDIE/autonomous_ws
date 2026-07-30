"""gd_swarm — multi-agent coordination."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentState:
    agent_id: str
    x: float
    y: float
    z: float
    yaw: float
    battery: float = 100.0


class SwarmConfig:
    def __init__(
        self,
        num_agents: int = 3,
        formation: str = "line",
        comms_topic: str = "/swarm/state",
        heartbeat_timeout: float = 2.0,
    ):
        self.num_agents = num_agents
        self.formation = formation
        self.comms_topic = comms_topic
        self.heartbeat_timeout = heartbeat_timeout


class SwarmCoordinator:
    def __init__(self, config: SwarmConfig | None = None):
        self._cfg = config or SwarmConfig()
        self._agents: dict[str, AgentState] = {}

    @property
    def config(self) -> SwarmConfig:
        return self._cfg

    @property
    def agents(self) -> dict[str, AgentState]:
        return dict(self._agents)

    def register_agent(self, state: AgentState) -> None:
        self._agents[state.agent_id] = state

    def unregister_agent(self, agent_id: str) -> None:
        self._agents.pop(agent_id, None)

    def consensus(self) -> dict[str, float]:
        return {}

    def allocate_tasks(self, tasks: list[str]) -> dict[str, str]:
        return {}

    def formation_offsets(self) -> list[tuple[float, float, float]]:
        return [(0.0, 0.0, 0.0)] * self._cfg.num_agents
