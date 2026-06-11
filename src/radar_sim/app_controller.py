from __future__ import annotations

from PyQt6.QtCore import QObject, pyqtProperty, pyqtSignal, pyqtSlot

from radar_sim.scene.scene_controller import SceneController


class AppController(QObject):
    """Exposes app-level state and menu actions to QML."""

    statusChanged = pyqtSignal()
    infoChanged = pyqtSignal()

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._status_message = "Ready"
        self._info_left = "Grid: 10 m/cell"
        self._info_right = "CPU mode"
        self._scene = SceneController(self)
        self._scene.cursorChanged.connect(self._update_info_right)
        self._scene.gridDisplayChanged.connect(self._update_info_left)
        self._update_info_left()

    @pyqtProperty(QObject, constant=True)
    def scene(self) -> SceneController:
        return self._scene

    @pyqtProperty(str, notify=statusChanged)
    def statusMessage(self) -> str:
        return self._status_message

    @pyqtProperty(str, notify=infoChanged)
    def infoLeft(self) -> str:
        return self._info_left

    @pyqtProperty(str, notify=infoChanged)
    def infoRight(self) -> str:
        return self._info_right

    def _set_status(self, message: str) -> None:
        if self._status_message != message:
            self._status_message = message
            self.statusChanged.emit()

    def _update_info_right(self) -> None:
        self._info_right = self._scene.cursorLabel
        self.infoChanged.emit()

    def _update_info_left(self) -> None:
        self._info_left = f"Grid: {self._scene.gridSpacingLabel}/cell (1 m world)"
        self.infoChanged.emit()

    @pyqtSlot(str)
    def triggerMenuAction(self, action_id: str) -> None:
        labels = {
            "file.new": "New scene",
            "file.open": "Open scene",
            "file.save": "Save scene",
            "file.quit": "Quit",
            "scene.add_object": "Add object",
            "scene.add_radar": "Place radar",
            "sim.run": "Run simulation",
            "sim.stop": "Stop simulation",
            "view.reset": "Reset view",
            "help.about": "About",
        }
        label = labels.get(action_id, action_id)
        self._set_status(label)

        if action_id == "view.reset":
            self._scene.resetView()
        elif action_id == "file.quit":
            from PyQt6.QtWidgets import QApplication

            QApplication.quit()
