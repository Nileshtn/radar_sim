from __future__ import annotations

from abc import abstractmethod
from dataclasses import dataclass, field

from radar_sim.scene.nodes.base import NodeCategory, SceneNode
from radar_sim.scene.nodes.types import Vec2M


@dataclass
class TargetNode(SceneNode):
    """Base class for radar targets (vehicles, drones, clutter objects, etc.)."""

    rcs_m2: float = 1.0
    velocity_m_s: Vec2M = field(default_factory=Vec2M)

    @property
    def category(self) -> NodeCategory:
        return NodeCategory.TARGET

    @abstractmethod
    def radar_cross_section_m2(self, aspect_rad: float) -> float:
        """RCS at the given aspect angle relative to the node heading."""

    def radial_velocity_m_s(self, observer_position_m: Vec2M) -> float:
        """Radial velocity toward the observer (+ away, - toward)."""
        return self.pose.position_m.radial_velocity_toward(
            observer_position_m,
            self.velocity_m_s,
        )


@dataclass
class PointTarget(TargetNode):
    """Simple isotropic point target with constant RCS."""

    def radar_cross_section_m2(self, aspect_rad: float) -> float:
        return self.rcs_m2
