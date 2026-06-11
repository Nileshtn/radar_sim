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

    implicitWidth: labelItem.implicitWidth + 16
    implicitHeight: 26

    Rectangle {
        id: hitTarget
        anchors.fill: parent
        radius: 3
        color: root.opened ? "#243548" : (mouseArea.containsMouse ? "#1c2838" : "transparent")

        Text {
            id: labelItem
            anchors.centerIn: parent
            text: root.label
            color: root.opened || mouseArea.containsMouse ? "#e8f0ff" : "#9cb0c4"
            font.pixelSize: 11
            font.weight: Font.Normal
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
        y: parent.height + 1
        width: Math.max(root.width, 148)
        implicitHeight: menuColumn.implicitHeight + 6
        height: implicitHeight
        color: "#1a2332"
        border.color: "#354858"
        border.width: 1
        radius: 3

        Column {
            id: menuColumn
            anchors.fill: parent
            anchors.margins: 3
            spacing: 1

            Repeater {
                model: root.menuItems

                Rectangle {
                    width: dropdown.width - 6
                    height: 24
                    radius: 2
                    color: itemMouse.containsMouse ? "#263648" : "transparent"

                    Text {
                        anchors.verticalCenter: parent.verticalCenter
                        anchors.left: parent.left
                        anchors.leftMargin: 8
                        text: modelData.label
                        color: modelData.enabled === false ? "#5a6a7a" : "#d0dce8"
                        font.pixelSize: 11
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
