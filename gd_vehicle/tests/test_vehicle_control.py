from src.vehicle_control import VehicleControlConfig, VehicleController


def test_default_config():
    cfg = VehicleControlConfig()
    assert cfg.max_steering_angle == 0.6
    assert cfg.max_speed == 10.0


def test_controller_emergency_stop():
    ctrl = VehicleController()
    ctrl.emergency_stop()


def test_get_odometry():
    ctrl = VehicleController()
    odom = ctrl.get_odometry()
    assert "x" in odom
    assert "yaw" in odom


def test_follow_trajectory():
    ctrl = VehicleController()
    ctrl.follow_trajectory([(0.0, 0.0), (10.0, 0.0)])
