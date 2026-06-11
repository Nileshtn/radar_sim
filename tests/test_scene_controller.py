import pytest

from radar_sim.scene.scene_controller import (
    MIN_PIXELS_PER_METER,
    SceneController,
)


def test_grid_spacing_only_affects_display() -> None:
    scene = SceneController()
    scene.setGridSpacingM(50.0)

    assert scene.gridSpacingM == 50.0
    assert scene.internalCellM == 1.0
    assert scene.gridSpacingLabel == "50 m"


def test_world_coords_unaffected_by_grid_spacing() -> None:
    scene = SceneController()
    scene.setGridSpacingM(10.0)
    scene.screenToWorld(640.0, 400.0, 1280.0, 800.0)
    coords_at_10 = (scene.cursorXM, scene.cursorYM)

    scene.setGridSpacingM(200.0)
    scene.screenToWorld(640.0, 400.0, 1280.0, 800.0)
    coords_at_200 = (scene.cursorXM, scene.cursorYM)

    assert coords_at_10 == coords_at_200


def test_zoom_out_past_old_minimum() -> None:
    scene = SceneController()
    view_w, view_h = 1280.0, 800.0
    for _ in range(80):
        scene.zoomAt(
            view_w / 2,
            view_h / 2,
            0.5,
            view_w,
            view_h,
            scene.pixelsPerMeter,
        )
    assert scene.pixelsPerMeter == pytest.approx(MIN_PIXELS_PER_METER)


def test_set_grid_spacing_rejects_invalid() -> None:
    scene = SceneController()
    assert scene.setGridSpacingM(10.0) is True
    assert scene.setGridSpacingM(-1.0) is False
