from __future__ import annotations

import math
from abc import abstractmethod
from dataclasses import dataclass

from radar_sim.scene.nodes.base import NodeCategory, SceneNode


def thermal_noise_power_w(
    temperature_k: float,
    bandwidth_hz: float,
    noise_figure_db: float = 0.0,
) -> float:
    """Johnson-Nyquist noise power with optional receiver noise figure."""
    k_boltzmann = 1.380649e-23
    noise_w = k_boltzmann * temperature_k * bandwidth_hz
    return noise_w * (10.0 ** (noise_figure_db / 10.0))


@dataclass
class EnvironmentNode(SceneNode):
    """Base class for environmental effects: noise, absorption, attenuation."""

    @property
    def category(self) -> NodeCategory:
        return NodeCategory.ENVIRONMENT

    @abstractmethod
    def noise_power_w(self) -> float:
        """Equivalent input noise power at the receiver (watts)."""

    @abstractmethod
    def path_loss_db(self, range_m: float) -> float:
        """Two-way or one-way path loss in dB at the given range."""

    @abstractmethod
    def absorption_db(self, range_m: float) -> float:
        """Medium absorption in dB (atmosphere, rain, etc.)."""


@dataclass
class FreeSpaceEnvironment(EnvironmentNode):
    """Default environment with thermal noise and free-space path loss."""

    temperature_k: float = 290.0
    bandwidth_hz: float = 1e6
    noise_figure_db: float = 0.0

    def noise_power_w(self) -> float:
        return thermal_noise_power_w(
            temperature_k=self.temperature_k,
            bandwidth_hz=self.bandwidth_hz,
            noise_figure_db=self.noise_figure_db,
        )

    def path_loss_db(self, range_m: float) -> float:
        if range_m <= 0:
            return 0.0
        # Placeholder range-only term; carrier frequency added in the radar module.
        return 20.0 * math.log10(max(range_m, 1.0))

    def absorption_db(self, range_m: float) -> float:
        return 0.0
