import pytest

from radar_sim.scene import build_test_scene, target_range_m
from radar_sim.scene.nodes import NodeCategory


def test_build_test_scene_has_tx_rx_and_target() -> None:
    scene = build_test_scene()

    assert scene.tx.name == "Test TX"
    assert scene.rx.name == "Test RX"
    assert scene.target.name == "Test Target"

    assert scene.tx.category is NodeCategory.RADAR
    assert scene.rx.category is NodeCategory.RADAR
    assert scene.target.category is NodeCategory.TARGET


def test_build_test_scene_graph_contents() -> None:
    scene = build_test_scene()
    graph = scene.graph

    assert len(graph.all_nodes()) == 3
    assert len(graph.tx_nodes) == 1
    assert len(graph.rx_nodes) == 1
    assert len(graph.targets) == 1
    assert graph.get(scene.tx.node_id) is scene.tx


def test_target_is_downrange_from_radar() -> None:
    scene = build_test_scene()
    range_m = target_range_m(scene)

    assert range_m == pytest.approx(510.0, rel=1e-3)
    assert scene.target.radial_velocity_m_s(scene.rx.pose.position_m) < 0


def test_target_heading_toward_radar_origin() -> None:
    scene = build_test_scene()
    # Target at (500, 100) moving (-15, 0) — closing component toward origin
    v_r = scene.target.radial_velocity_m_s(scene.rx.pose.position_m)
    assert v_r < 0
    assert abs(v_r) <= 15.0
