import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "components"

ApplicationWindow {
    id: window

    width: 1280
    height: 800
    visible: true
    title: "Radar Sim"
    color: "#0c1018"

    ColumnLayout {
        anchors.fill: parent
        spacing: 0

        CustomMenuBar {
            id: menuBar
            Layout.fillWidth: true
            z: 100
            onMenuAction: function(actionId) {
                App.triggerMenuAction(actionId)
            }
        }

        Item {
            Layout.fillWidth: true
            Layout.fillHeight: true
            z: 0

            GridView {
                id: sceneGrid
                anchors.fill: parent
                gridSpacingM: App.scene.gridSpacingM
                halfExtentM: App.scene.halfExtentM
                pixelsPerMeter: App.scene.pixelsPerMeter
                panXM: App.scene.panXM
                panYM: App.scene.panYM

                Connections {
                    target: App.scene
                    function onViewChanged() {
                        sceneGrid.redraw()
                    }
                    function onGridDisplayChanged() {
                        sceneGrid.redraw()
                    }
                }

                onPointerMoved: function(x, y) {
                    App.scene.screenToWorld(x, y, sceneGrid.width, sceneGrid.height)
                }

                onPointerExited: App.scene.clearCursor()

                onPanRequested: function(deltaX, deltaY) {
                    App.scene.panByScreenDelta(
                        deltaX,
                        deltaY,
                        sceneGrid.width,
                        sceneGrid.height,
                        App.scene.pixelsPerMeter
                    )
                }

                onZoomRequested: function(x, y, factor) {
                    App.scene.zoomAt(
                        x,
                        y,
                        factor,
                        sceneGrid.width,
                        sceneGrid.height,
                        App.scene.pixelsPerMeter
                    )
                }
            }

            GridConfigDropdown {
                id: gridConfig
                anchors.top: parent.top
                anchors.horizontalCenter: parent.horizontalCenter
                anchors.topMargin: 12
                z: 30
                gridSpacingM: App.scene.gridSpacingM
                onCellSizeSelected: function(valueM) {
                    App.scene.setGridSpacingM(valueM)
                }
            }

            MouseArea {
                anchors.fill: parent
                visible: gridConfig.opened
                z: 25
                onClicked: gridConfig.close()
            }

            MouseArea {
                anchors.fill: parent
                visible: menuBar.menuOpen
                z: 50
                onClicked: menuBar.closeMenus()
            }
        }

        InfoBar {
            Layout.fillWidth: true
            message: App.statusMessage
            infoLeft: App.infoLeft
            infoRight: App.infoRight
        }
    }
}
