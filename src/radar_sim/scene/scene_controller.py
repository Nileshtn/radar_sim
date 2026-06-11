from __future__ import annotations

from PyQt6.QtCore import QObject, pyqtProperty, pyqtSignal, pyqtSlot

from radar_sim.scene.grid import (
    GridDisplayConfig,
    SceneBounds,
    format_spacing_m,
    validate_grid_spacing_m,
)

MIN_PIXELS_PER_METER = 0.01
MAX_PIXELS_PER_METER = 64.0
DEFAULT_PIXELS_PER_METER = 2.0


class SceneController(QObject):
    """Scene state and coordinate mapping for the 2D grid view."""

    gridDisplayChanged = pyqtSignal()
    viewChanged = pyqtSignal()
    cursorChanged = pyqtSignal()

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._display = GridDisplayConfig()
        self._bounds = SceneBounds()
        self._pixels_per_meter = DEFAULT_PIXELS_PER_METER
        self._pan_x_m = 0.0
        self._pan_y_m = 0.0
        self._cursor_x_m = 0.0
        self._cursor_y_m = 0.0
        self._cursor_active = False

    @pyqtProperty(float, notify=gridDisplayChanged)
    def gridSpacingM(self) -> float:
        """Meters per displayed grid square (visual only)."""
        return self._display.spacing_m

    @pyqtProperty(str, notify=gridDisplayChanged)
    def gridSpacingLabel(self) -> str:
        return format_spacing_m(self._display.spacing_m)

    @pyqtProperty(float, constant=True)
    def internalCellM(self) -> float:
        """Fixed internal meter step used by simulation math."""
        from radar_sim.scene.grid import INTERNAL_CELL_M

        return INTERNAL_CELL_M

    @pyqtProperty(float, notify=gridDisplayChanged)
    def halfExtentM(self) -> float:
        return self._bounds.half_extent_m

    @pyqtProperty(float, notify=viewChanged)
    def pixelsPerMeter(self) -> float:
        return self._pixels_per_meter

    @pyqtProperty(float, notify=viewChanged)
    def panXM(self) -> float:
        return self._pan_x_m

    @pyqtProperty(float, notify=viewChanged)
    def panYM(self) -> float:
        return self._pan_y_m

    @pyqtProperty(float, notify=cursorChanged)
    def cursorXM(self) -> float:
        return self._cursor_x_m

    @pyqtProperty(float, notify=cursorChanged)
    def cursorYM(self) -> float:
        return self._cursor_y_m

    @pyqtProperty(bool, notify=cursorChanged)
    def cursorActive(self) -> bool:
        return self._cursor_active

    @pyqtProperty(str, notify=cursorChanged)
    def cursorLabel(self) -> str:
        if not self._cursor_active:
            return "CPU mode"
        return f"x: {self._cursor_x_m:.1f} m  y: {self._cursor_y_m:.1f} m"

    @pyqtSlot(float, result=bool)
    def setGridSpacingM(self, spacing_m: float) -> bool:
        """Set visual grid spacing. World coordinates and simulation stay in fixed meters."""
        if spacing_m <= 0:
            return False
        size_m = validate_grid_spacing_m(spacing_m)
        if abs(size_m - self._display.spacing_m) < 1e-9:
            return True
        self._display = GridDisplayConfig(spacing_m=size_m)
        self.gridDisplayChanged.emit()
        return True

    @pyqtSlot(float, result=bool)
    def setCellSizeM(self, cell_size_m: float) -> bool:
        """Alias for QML; sets display spacing only."""
        return self.setGridSpacingM(cell_size_m)

    @pyqtSlot(float, float, float, float)
    def screenToWorld(self, screen_x: float, screen_y: float, view_w: float, view_h: float) -> None:
        world_x, world_y = self._screen_to_world(screen_x, screen_y, view_w, view_h)
        self._cursor_x_m = world_x
        self._cursor_y_m = world_y
        self._cursor_active = True
        self.cursorChanged.emit()

    @pyqtSlot()
    def clearCursor(self) -> None:
        if self._cursor_active:
            self._cursor_active = False
            self.cursorChanged.emit()

    @pyqtSlot(float, float, float, float, float)
    def panByScreenDelta(
        self,
        delta_x: float,
        delta_y: float,
        view_w: float,
        view_h: float,
        pixels_per_meter: float,
    ) -> None:
        if pixels_per_meter <= 0:
            return
        self._pan_x_m -= delta_x / pixels_per_meter
        self._pan_y_m += delta_y / pixels_per_meter
        self.viewChanged.emit()

    @pyqtSlot(float, float, float, float, float, float)
    def zoomAt(
        self,
        screen_x: float,
        screen_y: float,
        factor: float,
        view_w: float,
        view_h: float,
        pixels_per_meter: float,
    ) -> None:
        new_ppm = max(
            MIN_PIXELS_PER_METER,
            min(MAX_PIXELS_PER_METER, pixels_per_meter * factor),
        )
        if new_ppm == pixels_per_meter:
            return

        world_x, world_y = self._screen_to_world(
            screen_x, screen_y, view_w, view_h, pixels_per_meter
        )
        self._pixels_per_meter = new_ppm

        center_x = view_w / 2.0
        center_y = view_h / 2.0
        self._pan_x_m = world_x - (screen_x - center_x) / new_ppm
        self._pan_y_m = world_y + (screen_y - center_y) / new_ppm
        self.viewChanged.emit()

    @pyqtSlot()
    def resetView(self) -> None:
        self._pixels_per_meter = DEFAULT_PIXELS_PER_METER
        self._pan_x_m = 0.0
        self._pan_y_m = 0.0
        self.viewChanged.emit()

    def _screen_to_world(
        self,
        screen_x: float,
        screen_y: float,
        view_w: float,
        view_h: float,
        pixels_per_meter: float | None = None,
    ) -> tuple[float, float]:
        ppm = self._pixels_per_meter if pixels_per_meter is None else pixels_per_meter
        center_x = view_w / 2.0
        center_y = view_h / 2.0
        world_x = (screen_x - center_x) / ppm + self._pan_x_m
        world_y = (center_y - screen_y) / ppm + self._pan_y_m
        return world_x, world_y
