import QtQuick
import QtQuick.Controls

Item {
    id: root

    property string label: ""
    property var menuItems: []
    property bool opened: false

    signal actionTriggered(string actionId)
    signal requestOpen()
    signal requestClose()

    implicitWidth: labelItem.implicitWidth + 24
    implicitHeight: 36

    Rectangle {
        id: hitTarget
        anchors.fill: parent
        radius: 4
        color: root.opened ? "#2a4a6a" : (mouseArea.containsMouse ? "#243548" : "transparent")

        Text {
            id: labelItem
            anchors.centerIn: parent
            text: root.label
            color: root.opened || mouseArea.containsMouse ? "#e8f0ff" : "#b8c8dc"
            font.pixelSize: 13
            font.weight: Font.Medium
        }

        MouseArea {
            id: mouseArea
            anchors.fill: parent
            hoverEnabled: true
            onClicked: {
                if (root.opened) {
                    root.requestClose()
                } else {
                    root.requestOpen()
                }
            }
        }
    }

    Rectangle {
        id: dropdown
        visible: root.opened
        z: 100
        x: 0
        y: parent.height + 2
        width: Math.max(root.width, 160)
        implicitHeight: menuColumn.implicitHeight + 8
        height: implicitHeight
        color: "#1a2332"
        border.color: "#3d5166"
        border.width: 1
        radius: 4

        Column {
            id: menuColumn
            anchors.fill: parent
            anchors.margins: 4
            spacing: 2

            Repeater {
                model: root.menuItems

                Rectangle {
                    width: dropdown.width - 8
                    height: 28
                    radius: 3
                    color: itemMouse.containsMouse ? "#2a4058" : "transparent"

                    Text {
                        anchors.verticalCenter: parent.verticalCenter
                        anchors.left: parent.left
                        anchors.leftMargin: 10
                        text: modelData.label
                        color: modelData.enabled === false ? "#5a6a7a" : "#dce6f2"
                        font.pixelSize: 12
                    }

                    MouseArea {
                        id: itemMouse
                        anchors.fill: parent
                        hoverEnabled: true
                        enabled: modelData.enabled !== false
                        onClicked: root.actionTriggered(modelData.actionId)
                    }
                }
            }
        }
    }
}
