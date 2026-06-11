import QtQuick
import QtQuick.Controls

Item {
    id: root

    // Visual-only spacing; world coordinates stay in fixed meters.
    property real gridSpacingM: 10
    property real halfExtentM: 500.0
    property real pixelsPerMeter: 2.0
    property real panXM: 0.0
    property real panYM: 0.0

    signal viewResized()
    signal pointerMoved(real x, real y)
    signal pointerExited()
    signal panRequested(real deltaX, real deltaY)
    signal zoomRequested(real x, real y, real factor)

    readonly property real centerX: width / 2
    readonly property real centerY: height / 2

    function worldToScreenX(worldXM) {
        return centerX + (worldXM - panXM) * pixelsPerMeter
    }

    function worldToScreenY(worldYM) {
        return centerY - (worldYM - panYM) * pixelsPerMeter
    }

    function redraw() {
        gridCanvas.requestPaint()
    }

    onWidthChanged: redraw()
    onHeightChanged: redraw()
    onGridSpacingMChanged: redraw()
    onHalfExtentMChanged: redraw()
    onPixelsPerMeterChanged: redraw()
    onPanXMChanged: redraw()
    onPanYMChanged: redraw()

    Rectangle {
        anchors.fill: parent
        color: "#101820"
    }

    Canvas {
        id: gridCanvas
        anchors.fill: parent

        onPaint: {
            var ctx = getContext("2d")
            ctx.reset()
            ctx.clearRect(0, 0, width, height)

            if (width <= 0 || height <= 0 || gridSpacingM <= 0 || pixelsPerMeter <= 0) {
                return
            }

            var ppm = pixelsPerMeter
            var spacingM = gridSpacingM
            var spacingPx = spacingM * ppm

            var worldLeft = panXM - (centerX / ppm)
            var worldRight = panXM + ((width - centerX) / ppm)
            var worldBottom = panYM - (centerY / ppm)
            var worldTop = panYM + ((height - centerY) / ppm)

            var indexStartX = Math.floor(worldLeft / spacingM)
            var indexEndX = Math.ceil(worldRight / spacingM)
            var indexStartY = Math.floor(worldBottom / spacingM)
            var indexEndY = Math.ceil(worldTop / spacingM)

            function formatGridLabel(index) {
                var valueM = index * spacingM
                if (Math.abs(valueM) < 0.001) {
                    return "0"
                }
                if (Math.abs(valueM) >= 100) {
                    return Math.round(valueM).toString()
                }
                if (Math.abs(valueM - Math.round(valueM)) < 0.001) {
                    return Math.round(valueM).toString()
                }
                return valueM.toFixed(1)
            }

            ctx.lineWidth = 1

            for (var ix = indexStartX; ix <= indexEndX; ix++) {
                var sx = worldToScreenX(ix * spacingM)
                if (sx < -1 || sx > width + 1) {
                    continue
                }
                ctx.strokeStyle = "#3c5870"
                ctx.beginPath()
                ctx.moveTo(sx, 0)
                ctx.lineTo(sx, height)
                ctx.stroke()
            }

            for (var iy = indexStartY; iy <= indexEndY; iy++) {
                var sy = worldToScreenY(iy * spacingM)
                if (sy < -1 || sy > height + 1) {
                    continue
                }
                ctx.strokeStyle = "#3c5870"
                ctx.beginPath()
                ctx.moveTo(0, sy)
                ctx.lineTo(width, sy)
                ctx.stroke()
            }

            var axisX = worldToScreenX(0)
            if (axisX >= 0 && axisX <= width) {
                ctx.strokeStyle = "#3d9eff"
                ctx.lineWidth = 1.5
                ctx.beginPath()
                ctx.moveTo(axisX, 0)
                ctx.lineTo(axisX, height)
                ctx.stroke()
            }

            var axisY = worldToScreenY(0)
            if (axisY >= 0 && axisY <= height) {
                ctx.strokeStyle = "#3d9eff"
                ctx.lineWidth = 1.5
                ctx.beginPath()
                ctx.moveTo(0, axisY)
                ctx.lineTo(width, axisY)
                ctx.stroke()
            }

            if (spacingPx >= 36) {
                ctx.fillStyle = "#6a8aa4"
                ctx.font = "10px sans-serif"

                for (var lx = indexStartX; lx <= indexEndX; lx++) {
                    if (lx === 0) {
                        continue
                    }
                    var labelScreenX = worldToScreenX(lx * spacingM)
                    if (labelScreenX < 18 || labelScreenX > width - 18) {
                        continue
                    }
                    ctx.textAlign = "center"
                    ctx.textBaseline = "bottom"
                    ctx.fillText(formatGridLabel(lx) + " m", labelScreenX, height - 5)
                }

                for (var ly = indexStartY; ly <= indexEndY; ly++) {
                    if (ly === 0) {
                        continue
                    }
                    var labelScreenY = worldToScreenY(ly * spacingM)
                    if (labelScreenY < 10 || labelScreenY > height - 14) {
                        continue
                    }
                    ctx.textAlign = "left"
                    ctx.textBaseline = "middle"
                    ctx.fillText(formatGridLabel(ly) + " m", 6, labelScreenY)
                }

                if (axisX >= 20 && axisX <= width - 20 && axisY >= 10 && axisY <= height - 14) {
                    ctx.textAlign = "left"
                    ctx.textBaseline = "bottom"
                    ctx.fillStyle = "#3d9eff"
                    ctx.fillText("0", axisX + 4, axisY - 4)
                }
            }
        }
    }

    Rectangle {
        anchors.fill: parent
        color: "transparent"
        border.color: "#1a2838"
        border.width: 1
    }

    MouseArea {
        id: sceneMouse
        anchors.fill: parent
        hoverEnabled: true
        acceptedButtons: Qt.LeftButton | Qt.RightButton | Qt.MiddleButton

        property real lastX: 0
        property real lastY: 0
        property bool panning: false

        onPositionChanged: function(mouse) {
            root.pointerMoved(mouse.x, mouse.y)
            if (panning) {
                root.panRequested(mouse.x - lastX, mouse.y - lastY)
            }
            lastX = mouse.x
            lastY = mouse.y
        }

        onPressed: function(mouse) {
            lastX = mouse.x
            lastY = mouse.y
            panning = mouse.button === Qt.RightButton || mouse.button === Qt.MiddleButton
        }

        onReleased: function(mouse) {
            panning = false
        }

        onExited: root.pointerExited()

        onWheel: function(wheel) {
            var factor = wheel.angleDelta.y > 0 ? 1.12 : 1 / 1.12
            root.zoomRequested(wheel.x, wheel.y, factor)
        }
    }
}
