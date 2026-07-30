"""gd_vehicle — driving perception pipeline."""

from __future__ import annotations


class DrivingPerceptionConfig:
    def __init__(
        self,
        front_camera: str = "/camera/front/image_raw",
        lidar_topic: str = "/lidar/points",
        detection_range: float = 50.0,
        enable_lane_detection: bool = True,
    ):
        self.front_camera = front_camera
        self.lidar_topic = lidar_topic
        self.detection_range = detection_range
        self.enable_lane_detection = enable_lane_detection


class DrivingPerception:
    def __init__(self, config: DrivingPerceptionConfig | None = None):
        self._cfg = config or DrivingPerceptionConfig()

    @property
    def config(self) -> DrivingPerceptionConfig:
        return self._cfg

    def detect_objects(self) -> list[dict]:
        return []

    def detect_lanes(self) -> list[dict]:
        return []

    def get_occupancy(self) -> None:
        pass
