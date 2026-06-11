import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Rectangle {
    id: root

    signal menuAction(string actionId)

    property int activeMenu: -1
    readonly property bool menuOpen: activeMenu >= 0

    height: 40
    color: "#141c28"
    border.color: "#2a3848"
    border.width: 1

    function closeMenus() {
        root.activeMenu = -1
    }

    Row {
        id: menuRow
        anchors.left: parent.left
        anchors.leftMargin: 8
        anchors.verticalCenter: parent.verticalCenter
        spacing: 2
        z: 2

        MenuButton {
            id: fileMenu
            label: "File"
            opened: root.activeMenu === 0
            onRequestOpen: root.activeMenu = 0
            onRequestClose: if (root.activeMenu === 0) root.activeMenu = -1
            menuItems: [
                { label: "New Scene", actionId: "file.new" },
                { label: "Open…", actionId: "file.open" },
                { label: "Save", actionId: "file.save" },
                { label: "Quit", actionId: "file.quit" }
            ]
            onActionTriggered: {
                root.closeMenus()
                root.menuAction(actionId)
            }
        }

        MenuButton {
            id: sceneMenu
            label: "Scene"
            opened: root.activeMenu === 1
            onRequestOpen: root.activeMenu = 1
            onRequestClose: if (root.activeMenu === 1) root.activeMenu = -1
            menuItems: [
                { label: "Add Object", actionId: "scene.add_object" },
                { label: "Place Radar", actionId: "scene.add_radar" }
            ]
            onActionTriggered: {
                root.closeMenus()
                root.menuAction(actionId)
            }
        }

        MenuButton {
            id: simMenu
            label: "Simulation"
            opened: root.activeMenu === 2
            onRequestOpen: root.activeMenu = 2
            onRequestClose: if (root.activeMenu === 2) root.activeMenu = -1
            menuItems: [
                { label: "Run", actionId: "sim.run" },
                { label: "Stop", actionId: "sim.stop", enabled: false }
            ]
            onActionTriggered: {
                root.closeMenus()
                root.menuAction(actionId)
            }
        }

        MenuButton {
            id: viewMenu
            label: "View"
            opened: root.activeMenu === 3
            onRequestOpen: root.activeMenu = 3
            onRequestClose: if (root.activeMenu === 3) root.activeMenu = -1
            menuItems: [
                { label: "Reset Camera", actionId: "view.reset" }
            ]
            onActionTriggered: {
                root.closeMenus()
                root.menuAction(actionId)
            }
        }

        MenuButton {
            id: helpMenu
            label: "Help"
            opened: root.activeMenu === 4
            onRequestOpen: root.activeMenu = 4
            onRequestClose: if (root.activeMenu === 4) root.activeMenu = -1
            menuItems: [
                { label: "About Radar Sim", actionId: "help.about" }
            ]
            onActionTriggered: {
                root.closeMenus()
                root.menuAction(actionId)
            }
        }
    }

    Rectangle {
        anchors.right: parent.right
        anchors.rightMargin: 12
        anchors.verticalCenter: parent.verticalCenter
        width: titleRow.implicitWidth + 16
        height: 24
        radius: 4
        color: "#1e2a3a"
        border.color: "#334858"
        border.width: 1

        Row {
            id: titleRow
            anchors.centerIn: parent
            spacing: 6

            Rectangle {
                width: 8
                height: 8
                radius: 4
                anchors.verticalCenter: parent.verticalCenter
                color: "#3d9eff"
            }

            Text {
                text: "FMCW Radar Simulator"
                color: "#8aa8c8"
                font.pixelSize: 11
                font.letterSpacing: 0.5
            }
        }
    }
}
