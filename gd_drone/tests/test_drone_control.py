from src.drone_control import DroneControlConfig, DroneController


def test_default_config():
    cfg = DroneControlConfig()
    assert cfg.max_horizontal_vel == 5.0
    assert cfg.control_rate_hz == 50


def test_controller_arm():
    ctrl = DroneController()
    assert ctrl.arm() is True


def test_controller_takeoff():
    ctrl = DroneController()
    assert ctrl.takeoff() is True


def test_connect():
    ctrl = DroneController()
    assert ctrl.connect() is True
