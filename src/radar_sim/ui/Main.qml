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

            Rectangle {
                anchors.fill: parent
                color: "#101820"

                Column {
                    anchors.centerIn: parent
                    spacing: 8

                    Text {
                        anchors.horizontalCenter: parent.horizontalCenter
                        text: "Scene View"
                        color: "#4a6078"
                        font.pixelSize: 22
                        font.weight: Font.Light
                    }

                    Text {
                        anchors.horizontalCenter: parent.horizontalCenter
                        text: "Use the menu to add objects and configure the radar"
                        color: "#3a5068"
                        font.pixelSize: 13
                    }
                }

                Rectangle {
                    anchors.fill: parent
                    anchors.margins: 1
                    color: "transparent"
                    border.color: "#1a2838"
                    border.width: 1
                }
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
