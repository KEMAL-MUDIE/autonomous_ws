"""gd_vehicle — autonomous driving control node."""

from __future__ import annotations


class VehicleControlConfig:
    def __init__(
        self,
        max_steering_angle: float = 0.6,
        max_speed: float = 10.0,
        control_rate_hz: int = 50,
        wheelbase: float = 2.5,
        ackermann: bool = True,
    ):
        self.max_steering_angle = max_steering_angle
        self.max_speed = max_speed
        self.control_rate_hz = control_rate_hz
        self.wheelbase = wheelbase
        self.ackermann = ackermann


class VehicleController:
    def __init__(self, config: VehicleControlConfig | None = None):
        self._cfg = config or VehicleControlConfig()

    @property
    def config(self) -> VehicleControlConfig:
        return self._cfg

    def set_velocity(self, speed: float, steering: float) -> None:
        pass

    def follow_trajectory(self, waypoints: list[tuple[float, float]]) -> None:
        pass

    def emergency_stop(self) -> None:
        pass

    def get_odometry(self) -> dict:
        return {"x": 0.0, "y": 0.0, "yaw": 0.0, "speed": 0.0}
