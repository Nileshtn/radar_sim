from __future__ import annotations

from dataclasses import dataclass, field

from radar_sim.scene.nodes.base import NodeCategory, SceneNode
from radar_sim.scene.nodes.radar import RxNode, TxNode
from radar_sim.scene.nodes.target import PointTarget


@dataclass
class SceneGraph:
    """In-memory registry of scene nodes keyed by node_id."""

    _nodes: dict[str, SceneNode] = field(default_factory=dict)

    def add(self, node: SceneNode) -> None:
        self._nodes[node.node_id] = node

    def get(self, node_id: str) -> SceneNode | None:
        return self._nodes.get(node_id)

    def remove(self, node_id: str) -> None:
        self._nodes.pop(node_id, None)

    def clear(self) -> None:
        self._nodes.clear()

    def all_nodes(self) -> list[SceneNode]:
        return list(self._nodes.values())

    def nodes_by_category(self, category: NodeCategory) -> list[SceneNode]:
        return [node for node in self._nodes.values() if node.category is category]

    @property
    def tx_nodes(self) -> list[TxNode]:
        return [n for n in self.nodes_by_category(NodeCategory.RADAR) if isinstance(n, TxNode)]

    @property
    def rx_nodes(self) -> list[RxNode]:
        return [n for n in self.nodes_by_category(NodeCategory.RADAR) if isinstance(n, RxNode)]

    @property
    def targets(self) -> list[PointTarget]:
        return [n for n in self.nodes_by_category(NodeCategory.TARGET) if isinstance(n, PointTarget)]
