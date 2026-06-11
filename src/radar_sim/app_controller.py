from __future__ import annotations

from PyQt6.QtCore import QObject, pyqtProperty, pyqtSignal, pyqtSlot


class AppController(QObject):
    """Exposes app-level state and menu actions to QML."""

    statusChanged = pyqtSignal()
    infoChanged = pyqtSignal()

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._status_message = "Ready"
        self._info_left = "Radar Sim v0.1"
        self._info_right = "CPU mode"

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

        if action_id == "file.quit":
            from PyQt6.QtWidgets import QApplication

            QApplication.quit()
