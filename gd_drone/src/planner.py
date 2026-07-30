"""gd_drone — aerial path planner."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Waypoint:
    x: float
    y: float
    z: float
    yaw: float = 0.0
    speed: float = 1.0


class PlannerConfig:
    def __init__(
        self,
        max_waypoints: int = 50,
        replan_rate_hz: int = 5,
        collision_radius: float = 1.0,
    ):
        self.max_waypoints = max_waypoints
        self.replan_rate_hz = replan_rate_hz
        self.collision_radius = collision_radius


class Planner:
    def __init__(self, config: PlannerConfig | None = None):
        self._cfg = config or PlannerConfig()

    @property
    def config(self) -> PlannerConfig:
        return self._cfg

    def plan_path(self, start: tuple, goal: tuple) -> list[Waypoint]:
        return [Waypoint(*goal)]

    def replan(self, obstacles: list) -> list[Waypoint]:
        return []
