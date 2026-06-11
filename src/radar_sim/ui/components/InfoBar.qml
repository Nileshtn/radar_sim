import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root

    property string message: "Ready"
    property string infoLeft: ""
    property string infoRight: ""

    height: 28
    color: "#0f1520"
    border.color: "#2a3848"
    border.width: 1

    RowLayout {
        anchors.fill: parent
        anchors.leftMargin: 12
        anchors.rightMargin: 12
        spacing: 12

        Rectangle {
            Layout.preferredWidth: 6
            Layout.preferredHeight: 6
            Layout.alignment: Qt.AlignVCenter
            radius: 3
            color: "#4caf7a"
        }

        Text {
            Layout.fillWidth: true
            text: root.message
            color: "#c8d8e8"
            font.pixelSize: 12
            elide: Text.ElideRight
        }

        Rectangle {
            Layout.preferredWidth: 1
            Layout.preferredHeight: 14
            Layout.alignment: Qt.AlignVCenter
            color: "#2a3848"
        }

        Text {
            text: root.infoLeft
            color: "#6a8498"
            font.pixelSize: 11
        }

        Text {
            text: root.infoRight
            color: "#6a8498"
            font.pixelSize: 11
        }
    }
}
