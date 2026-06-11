from __future__ import annotations

from abc import abstractmethod
from dataclasses import dataclass, field

from radar_sim.scene.nodes.base import NodeCategory, SceneNode


@dataclass
class RadarNode(SceneNode):
    """Base class for radar hardware nodes (TX/RX antennas)."""

    @property
    def category(self) -> NodeCategory:
        return NodeCategory.RADAR

    @abstractmethod
    def effective_gain_db(self) -> float:
        """Antenna gain in dBi used by link-budget calculations."""


@dataclass
class TxNode(RadarNode):
    """Transmit-side radar node (horn, chirp source)."""

    tx_power_dbm: float = 30.0
    antenna_gain_db: float = 20.0

    def effective_gain_db(self) -> float:
        return self.antenna_gain_db


@dataclass
class RxNode(RadarNode):
    """Receive-side radar node (horn, ADC input)."""

    noise_figure_db: float = 3.0
    antenna_gain_db: float = 20.0

    def effective_gain_db(self) -> float:
        return self.antenna_gain_db
