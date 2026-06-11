from __future__ import annotations

from dataclasses import dataclass

# Fixed world unit for simulation, coordinates, and internal math.
INTERNAL_CELL_M = 1.0

MIN_GRID_SPACING_M = 0.1
MAX_GRID_SPACING_M = 1000.0
DEFAULT_GRID_SPACING_M = 10.0
DEFAULT_HALF_EXTENT_M = 500.0

GRID_SPACING_PRESETS_M: tuple[float, ...] = (10.0, 50.0, 100.0, 200.0)


@dataclass(frozen=True)
class GridDisplayConfig:
    """Visual-only grid spacing. Does not affect world/simulation math."""

    spacing_m: float = DEFAULT_GRID_SPACING_M

    def __post_init__(self) -> None:
        object.__setattr__(self, "spacing_m", validate_grid_spacing_m(self.spacing_m))


@dataclass(frozen=True)
class SceneBounds:
    half_extent_m: float = DEFAULT_HALF_EXTENT_M


def validate_grid_spacing_m(value_m: float) -> float:
    """Clamp display grid spacing in meters per square."""
    if value_m <= 0:
        raise ValueError(f"grid spacing must be positive, got {value_m}")
    return max(MIN_GRID_SPACING_M, min(MAX_GRID_SPACING_M, value_m))


def format_spacing_m(value_m: float) -> str:
    """Format grid spacing for UI labels."""
    if abs(value_m - round(value_m)) < 1e-6:
        return f"{int(round(value_m))} m"
    return f"{value_m:g} m"


def snap_to_cell(value_m: float, cell_size_m: float = INTERNAL_CELL_M) -> float:
    """Snap a world coordinate to the nearest internal meter cell."""
    if cell_size_m <= 0:
        return value_m
    return round(value_m / cell_size_m) * cell_size_m


def visible_cell_range(
    center_m: float,
    half_extent_m: float,
    cell_size_m: float = INTERNAL_CELL_M,
) -> tuple[int, int]:
    """Return inclusive cell index bounds visible around a view center."""
    if cell_size_m <= 0:
        return 0, 0
    min_m = center_m - half_extent_m
    max_m = center_m + half_extent_m
    start = int(min_m // cell_size_m)
    end = int(max_m // cell_size_m)
    return start, end
