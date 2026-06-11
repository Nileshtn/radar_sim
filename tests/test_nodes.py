import pytest

from radar_sim.scene.nodes import (
    FreeSpaceEnvironment,
    NodeCategory,
    NodePose,
    PointTarget,
    RxNode,
    TxNode,
    Vec2M,
    thermal_noise_power_w,
)


def test_tx_and_rx_are_radar_category() -> None:
    tx = TxNode(name="TX")
    rx = RxNode(name="RX")
    assert tx.category is NodeCategory.RADAR
    assert rx.category is NodeCategory.RADAR
    assert tx.effective_gain_db() == 20.0


def test_environment_noise_and_loss() -> None:
    env = FreeSpaceEnvironment(name="Env", bandwidth_hz=1e6)
    assert env.category is NodeCategory.ENVIRONMENT
    assert env.noise_power_w() > 0
    assert env.path_loss_db(1000.0) > env.path_loss_db(100.0)
    assert env.absorption_db(500.0) == 0.0


def test_target_radial_velocity() -> None:
    target = PointTarget(
        name="Car",
        pose=NodePose(position_m=Vec2M(100.0, 0.0)),
        velocity_m_s=Vec2M(-10.0, 0.0),
    )
    assert target.category is NodeCategory.TARGET
    assert target.radar_cross_section_m2(0.0) == 1.0
    # Moving toward observer at origin
    assert target.radial_velocity_m_s(Vec2M()) < 0


def test_thermal_noise_power() -> None:
    noise = thermal_noise_power_w(temperature_k=290.0, bandwidth_hz=1e6)
    assert noise > 0
    with_nf = thermal_noise_power_w(temperature_k=290.0, bandwidth_hz=1e6, noise_figure_db=3.0)
    assert with_nf > noise
