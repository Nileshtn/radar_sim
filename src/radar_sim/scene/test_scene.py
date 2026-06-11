from __future__ import annotations

from dataclasses import dataclass

from radar_sim.scene.nodes.radar import RxNode, TxNode
from radar_sim.scene.nodes.target import PointTarget
from radar_sim.scene.nodes.types import NodePose, Vec2M
from radar_sim.scene.scene_graph import SceneGraph


@dataclass(frozen=True)
class RadarTestLayout:
    """Default TX / RX / target layout for development and unit tests."""

    graph: SceneGraph
    tx: TxNode
    rx: RxNode
    target: PointTarget


def build_test_scene() -> RadarTestLayout:
    """Create a radar at the origin and one target downrange."""
    tx = TxNode(
        name="Test TX",
        pose=NodePose(position_m=Vec2M(0.0, 0.0)),
        tx_power_dbm=30.0,
        antenna_gain_db=20.0,
    )
    rx = RxNode(
        name="Test RX",
        pose=NodePose(position_m=Vec2M(0.0, 0.0)),
        noise_figure_db=3.0,
        antenna_gain_db=20.0,
    )
    target = PointTarget(
        name="Test Target",
        pose=NodePose(position_m=Vec2M(500.0, 100.0)),
        velocity_m_s=Vec2M(-15.0, 0.0),
        rcs_m2=1.0,
    )

    graph = SceneGraph()
    graph.add(tx)
    graph.add(rx)
    graph.add(target)

    return RadarTestLayout(graph=graph, tx=tx, rx=rx, target=target)


def target_range_m(scene: RadarTestLayout) -> float:
    """Slant range from the RX node to the test target."""
    return scene.rx.pose.position_m.distance_to(scene.target.pose.position_m)
