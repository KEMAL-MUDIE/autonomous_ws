"""gd_drone — single-UAV control node."""

from __future__ import annotations


class DroneControlConfig:
    def __init__(
        self,
        max_horizontal_vel: float = 5.0,
        max_vertical_vel: float = 2.0,
        max_yaw_rate: float = 1.5,
        control_rate_hz: int = 50,
        takeoff_altitude: float = 2.0,
        connection_url: str = "udp://:14540",
    ):
        self.max_horizontal_vel = max_horizontal_vel
        self.max_vertical_vel = max_vertical_vel
        self.max_yaw_rate = max_yaw_rate
        self.control_rate_hz = control_rate_hz
        self.takeoff_altitude = takeoff_altitude
        self.connection_url = connection_url


class DroneController:
    def __init__(self, config: DroneControlConfig | None = None):
        self._cfg = config or DroneControlConfig()

    @property
    def config(self) -> DroneControlConfig:
        return self._cfg

    def connect(self) -> bool:
        return True

    def arm(self) -> bool:
        return True

    def takeoff(self, altitude: float | None = None) -> bool:
        return True

    def land(self) -> bool:
        return True

    def set_velocity(self, vx: float, vy: float, vz: float, yaw_rate: float) -> None:
        pass

    def set_position(self, x: float, y: float, z: float, yaw: float) -> None:
        pass

    def get_telemetry(self) -> dict:
        return {"armed": False, "battery": 100.0, "position": (0.0, 0.0, 0.0)}
