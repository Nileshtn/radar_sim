from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Vec2M:
    """2D vector in world meters (+X east, +Y north)."""

    x_m: float = 0.0
    y_m: float = 0.0

    def distance_to(self, other: Vec2M) -> float:
        dx = other.x_m - self.x_m
        dy = other.y_m - self.y_m
        return (dx * dx + dy * dy) ** 0.5

    def radial_velocity_toward(self, observer: Vec2M, velocity: Vec2M) -> float:
        """Positive when moving away from the observer."""
        dx = self.x_m - observer.x_m
        dy = self.y_m - observer.y_m
        range_m = (dx * dx + dy * dy) ** 0.5
        if range_m <= 0:
            return 0.0
        ux = dx / range_m
        uy = dy / range_m
        return velocity.x_m * ux + velocity.y_m * uy


@dataclass
class NodePose:
    """Position and orientation of a scene node in world meters."""

    position_m: Vec2M = Vec2M()
    heading_rad: float = 0.0
