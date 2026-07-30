"""gd_vehicle — path planning and navigation."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Waypoint:
    x: float
    y: float
    speed: float = 0.0
    lane: int = 0


class PlannerConfig:
    def __init__(
        self,
        horizon: int = 50,
        replan_rate_hz: int = 10,
        lane_width: float = 3.5,
    ):
        self.horizon = horizon
        self.replan_rate_hz = replan_rate_hz
        self.lane_width = lane_width


class Planner:
    def __init__(self, config: PlannerConfig | None = None):
        self._cfg = config or PlannerConfig()

    @property
    def config(self) -> PlannerConfig:
        return self._cfg

    def plan_route(self, start: tuple, goal: tuple) -> list[Waypoint]:
        return [Waypoint(*goal, 1.0)]

    def optimize_trajectory(self, waypoints: list[Waypoint]) -> list[Waypoint]:
        return waypoints
