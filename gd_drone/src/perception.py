"""gd_drone — aerial perception pipeline."""

from __future__ import annotations


class AerialPerceptionConfig:
    def __init__(
        self,
        camera_topic: str = "/camera/down/image_raw",
        depth_topic: str = "/camera/down/depth",
        detection_range: float = 30.0,
        enable_downward: bool = True,
        enable_forward: bool = True,
    ):
        self.camera_topic = camera_topic
        self.depth_topic = depth_topic
        self.detection_range = detection_range
        self.enable_downward = enable_downward
        self.enable_forward = enable_forward


class AerialPerception:
    def __init__(self, config: AerialPerceptionConfig | None = None):
        self._cfg = config or AerialPerceptionConfig()

    @property
    def config(self) -> AerialPerceptionConfig:
        return self._cfg

    def detect_obstacles(self) -> list[dict]:
        return []

    def compute_depth(self) -> None:
        pass
