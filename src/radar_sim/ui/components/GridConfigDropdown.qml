import QtQuick
import QtQuick.Controls

Item {
    id: root

    property real gridSpacingM: 10
    property var presets: [10, 50, 100, 200]
    property bool opened: false
    property bool customMode: false
    property string customError: ""

    signal cellSizeSelected(real valueM)

    readonly property bool isPreset: presets.indexOf(gridSpacingM) !== -1
    readonly property string displayLabel: isPreset
        ? (gridSpacingM + " m")
        : (gridSpacingM + " m (custom)")

    implicitWidth: triggerRow.implicitWidth + 24
    implicitHeight: trigger.height

    function close() {
        root.opened = false
        root.customMode = false
        root.customError = ""
        customField.focus = false
    }

    function selectPreset(valueM) {
        root.cellSizeSelected(valueM)
        root.close()
    }

    function applyCustom() {
        var value = parseFloat(customField.text)
        if (isNaN(value)) {
            root.customError = "Enter a valid number"
            return
        }
        if (!App.scene.setGridSpacingM(value)) {
            root.customError = "Use 0.1 – 1000 m"
            return
        }
        root.close()
    }

    function openCustomEditor() {
        root.customMode = true
        root.customError = ""
        customField.text = root.gridSpacingM.toString()
        customField.forceActiveFocus()
        customField.selectAll()
    }

    Rectangle {
        id: trigger
        width: root.width
        height: 32
        radius: 6
        color: root.opened ? "#243548" : "#1a2332"
        border.color: root.opened ? "#3d9eff" : "#3d5166"
        border.width: 1

        Row {
            id: triggerRow
            anchors.centerIn: parent
            spacing: 8

            Text {
                text: "Grid"
                color: "#8aa8c8"
                font.pixelSize: 12
                font.weight: Font.Medium
                anchors.verticalCenter: parent.verticalCenter
            }

            Rectangle {
                width: 1
                height: 14
                color: "#3d5166"
                anchors.verticalCenter: parent.verticalCenter
            }

            Text {
                text: root.displayLabel
                color: "#e8f0ff"
                font.pixelSize: 12
                anchors.verticalCenter: parent.verticalCenter
            }

            Text {
                text: root.opened ? "▴" : "▾"
                color: "#8aa8c8"
                font.pixelSize: 9
                anchors.verticalCenter: parent.verticalCenter
            }
        }

        MouseArea {
            anchors.fill: parent
            hoverEnabled: true
            onClicked: {
                if (root.opened) {
                    root.close()
                } else {
                    root.opened = true
                    root.customMode = false
                    root.customError = ""
                }
            }
        }
    }

    Rectangle {
        id: dropdown
        visible: root.opened
        anchors.top: trigger.bottom
        anchors.topMargin: 6
        anchors.horizontalCenter: trigger.horizontalCenter
        width: 200
        implicitHeight: dropdownColumn.implicitHeight + 8
        height: implicitHeight
        radius: 6
        color: "#1a2332"
        border.color: "#3d5166"
        border.width: 1
        z: 100

        Column {
            id: dropdownColumn
            anchors.fill: parent
            anchors.margins: 4
            spacing: 2

            Repeater {
                model: root.presets

                Rectangle {
                    width: dropdown.width - 8
                    height: 30
                    radius: 4
                    color: itemMouse.containsMouse ? "#2a4058" : "transparent"

                    Row {
                        anchors.fill: parent
                        anchors.leftMargin: 10
                        anchors.rightMargin: 10

                        Text {
                            text: modelData + " m"
                            color: "#dce6f2"
                            font.pixelSize: 12
                            anchors.verticalCenter: parent.verticalCenter
                        }

                        Item {
                            width: parent.width - 80
                            height: 1
                        }

                        Text {
                            visible: Math.abs(modelData - root.gridSpacingM) < 0.001
                            text: "✓"
                            color: "#3d9eff"
                            font.pixelSize: 12
                            anchors.verticalCenter: parent.vertical$IFn
                            anchors.right: parent.right
                        }
                    }

                    MouseArea {
                        id: itemMouse
                        anchors.fill: parent
                        hoverEnabled: true
                        onClicked: root.selectPreset(modelData)
                    }
                }
            }

            Rectangle {
                width: dropdown.width - 8
                height: 1
                color: "#2a3848"
                anchors.horizontalCenter: parent.horizontalCenter
            }

            Rectangle {
                width: dropdown.width - 8
                height: root.customMode ? customPanel.implicitHeight : 30
                radius: 4
                color: root.customMode ? "#1e2a3a" : (customRowMouse.containsMouse ? "#2a4058" : "transparent")

                Row {
                    visible: !root.customMode
                    anchors.fill: parent
                    anchors.leftMargin: 10
                    anchors.rightMargin: 10

                    Text {
                        text: "Custom…"
                        color: "#dce6f2"
                        font.pixelSize: 12
                        anchors.verticalCenter: parent.verticalCenter
                    }

                    Item { width: parent.width - 80; height: 1 }

                    Text {
                        visible: !root.isPreset
                        text: "✓"
                        color: "#3d9eff"
                        font.pixelSize: 12
                        anchors.verticalCenter: parent.verticalCenter
                    }
                }

                MouseArea {
                    id: customRowMouse
                    anchors.fill: parent
                    hoverEnabled: true
                    visible: !root.customMode
                    onClicked: root.openCustomEditor()
                }

                Column {
                    id: customPanel
                    visible: root.customMode
                    anchors.fill: parent
                    anchors.margins: 8
                    spacing: 6

                    Text {
                        text: "Meters per cell"
                        color: "#8aa8c8"
                        font.pixelSize: 11
                    }

                    Rectangle {
                        width: parent.width
                        height: 30
                        radius: 4
                        color: "#141c28"
                        border.color: customField.focus ? "#3d9eff" : "#3d5166"
                        border.width: 1

                        TextInput {
                            id: customField
                            anchors.fill: parent
                            anchors.leftMargin: 8
                            anchors.rightMargin: 8
                            verticalAlignment: TextInput.AlignVCenter
                            color: "#e8f0ff"
                            font.pixelSize: 12
                            selectByMouse: true
                            validator: DoubleValidator {
                                bottom: 0.1
                                top: 1000
                                decimals: 2
                            }
                            Keys.onReturnPressed: root.applyCustom()
                            Keys.onEscapePressed: root.close()
                        }
                    }

                    Text {
                        visible: root.customError.length > 0
                        text: root.customError
                        color: "#e07070"
                        font.pixelSize: 10
                    }

                    Row {
                        spacing: 6
                        width: parent.width

                        Rectangle {
                            width: (parent.width - 6) / 2
                            height: 28
                            radius: 4
                            color: applyMouse.containsMouse ? "#2a5080" : "#2a4060"

                            Text {
                                anchors.centerIn: parent
                                text: "Apply"
                                color: "#e8f0ff"
                                font.pixelSize: 11
                            }

                            MouseArea {
                                id: applyMouse
                                anchors.fill: parent
                                hoverEnabled: true
                                onClicked: root.applyCustom()
                            }
                        }

                        Rectangle {
                            width: (parent.width - 6) / 2
                            height: 28
                            radius: 4
                            color: cancelMouse.containsMouse ? "#2a3848" : "#1e2838"

                            Text {
                                anchors.centerIn: parent
                                text: "Cancel"
                                color: "#b8c8dc"
                                font.pixelSize: 11
                            }

                            MouseArea {
                                id: cancelMouse
                                anchors.fill: parent
                                hoverEnabled: true
                                onClicked: root.close()
                            }
                        }
                    }
                }
            }
        }
    }
}
