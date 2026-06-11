from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from uuid import uuid4

from radar_sim.scene.nodes.types import NodePose


class NodeCategory(str, Enum):
    RADAR = "radar"
    ENVIRONMENT = "environment"
    TARGET = "target"


def new_node_id(prefix: str) -> str:
    return f"{prefix}-{uuid4().hex[:8]}"


@dataclass
class SceneNode(ABC):
    """Base class for every object placed in the simulation scene."""

    name: str
    pose: NodePose = field(default_factory=NodePose)
    enabled: bool = True
    node_id: str = field(default="")

    def __post_init__(self) -> None:
        if not self.node_id:
            self.node_id = new_node_id(self.category.value)

    @property
    @abstractmethod
    def category(self) -> NodeCategory:
        """Node category used for grouping and UI filters."""

    @property
    def display_name(self) -> str:
        return self.name or self.node_id
