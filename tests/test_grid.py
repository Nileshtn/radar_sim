import pytest

from radar_sim.scene.grid import (
    INTERNAL_CELL_M,
    GridDisplayConfig,
    format_spacing_m,
    snap_to_cell,
    validate_grid_spacing_m,
    visible_cell_range,
)


def test_internal_cell_is_fixed() -> None:
    assert INTERNAL_CELL_M == 1.0


def test_validate_grid_spacing() -> None:
    assert validate_grid_spacing_m(5.0) == 5.0
    assert validate_grid_spacing_m(0.01) == 0.1
    assert validate_grid_spacing_m(2000.0) == 1000.0
    with pytest.raises(ValueError):
        validate_grid_spacing_m(0.0)


def test_display_config_rejects_invalid_spacing() -> None:
    with pytest.raises(ValueError):
        GridDisplayConfig(spacing_m=0.0)


def test_format_spacing_m() -> None:
    assert format_spacing_m(10.0) == "10 m"
    assert format_spacing_m(2.5) == "2.5 m"


def test_snap_uses_internal_meter() -> None:
    assert snap_to_cell(2.4) == 2.0
    assert snap_to_cell(2.6) == 3.0


def test_visible_cell_range_uses_internal_meter() -> None:
    start, end = visible_cell_range(center_m=0.0, half_extent_m=10.0)
    assert start == -10
    assert end == 10
