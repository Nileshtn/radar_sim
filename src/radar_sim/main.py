from __future__ import annotations

import sys
from pathlib import Path

from PyQt6.QtCore import QUrl
from PyQt6.QtGui import QGuiApplication
from PyQt6.QtQml import QQmlApplicationEngine

from radar_sim.app_controller import AppController

UI_DIR = Path(__file__).resolve().parent / "ui"


def main() -> int:
    app = QGuiApplication(sys.argv)
    app.setApplicationName("Radar Sim")
    app.setOrganizationName("radar-sim")

    engine = QQmlApplicationEngine()
    controller = AppController()
    engine.rootContext().setContextProperty("App", controller)

    engine.load(QUrl.fromLocalFile(str(UI_DIR / "Main.qml")))
    if not engine.rootObjects():
        return 1

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
