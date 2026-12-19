import ctypes
import math
import random
import sys
from ctypes import wintypes

if sys.platform != "win32":
    raise SystemExit("Windows only")

try:
    ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
except Exception:
    pass

from PySide6.QtCore import Qt, QTimer, QPointF
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen, QAction, QIcon, QPixmap
from PySide6.QtWidgets import QApplication, QWidget, QSystemTrayIcon, QMenu, QMessageBox

user32 = ctypes.WinDLL("user32", use_last_error=True)

GetWindowLongPtr = getattr(user32, "GetWindowLongPtrW", user32.GetWindowLongW)
SetWindowLongPtr = getattr(user32, "SetWindowLongPtrW", user32.SetWindowLongW)

GetWindowLongPtr.argtypes = [wintypes.HWND, ctypes.c_int]
GetWindowLongPtr.restype = ctypes.c_ssize_t
SetWindowLongPtr.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_ssize_t]
SetWindowLongPtr.restype = ctypes.c_ssize_t

user32.FindWindowW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR]
user32.FindWindowW.restype = wintypes.HWND
user32.GetWindowRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowRect.restype = wintypes.BOOL
user32.SetWindowPos.argtypes = [
    wintypes.HWND,
    wintypes.HWND,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    wintypes.UINT,
]
user32.SetWindowPos.restype = wintypes.BOOL

GWL_EXSTYLE = -20
WS_EX_TRANSPARENT = 0x20
WS_EX_LAYERED = 0x80000
WS_EX_TOOLWINDOW = 0x80
WS_EX_NOACTIVATE = 0x08000000
SWP_NOACTIVATE = 0x10
SWP_SHOWWINDOW = 0x40
HWND_TOPMOST = wintypes.HWND(-1)


def get_taskbar():
    hwnd = user32.FindWindowW("Shell_TrayWnd", None)
    if not hwnd:
        raise RuntimeError("Windows taskbar was not found.")
    rect = wintypes.RECT()
    if not user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        scale = user32.GetDpiForWindow(hwnd) / 96.0
    except Exception:
        scale = 1.0
    return rect, scale


class SnowOverlay(QWidget):
    def __init__(self, rect, scale):
        super().__init__()
        self.scale = scale
        self.width_px = rect.right - rect.left
        self.height_logical = 48
        self.width_logical = max(1, round(self.width_px / scale))
        self.base_y = self.height_logical - 7
        self.paused = False

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.setAttribute(Qt.WidgetAttribute.WA_QuitOnClose, False)
        self.resize(self.width_logical, self.height_logical)

        self.ridge = []
        x = 0.0
        while x <= self.width_logical + 12:
            y = self.base_y - random.uniform(1, 5)
            if random.random() < 0.17:
                y -= random.uniform(2, 5)
            self.ridge.append(QPointF(x, y))
            x += random.uniform(7, 15)

        count = max(35, self.width_logical // 18)
        self.flakes = [
            self.new_flake(
                random.uniform(0, self.width_logical),
                random.uniform(-self.height_logical, self.base_y - 3),
            )
            for _ in range(count)
        ]

        self.show()
        QApplication.processEvents()

        native_hwnd = wintypes.HWND(int(self.winId()))
        style = GetWindowLongPtr(native_hwnd, GWL_EXSTYLE)
        style |= WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
        SetWindowLongPtr(native_hwnd, GWL_EXSTYLE, style)

        overlay_height_px = round(self.height_logical * scale)
        top_px = rect.top - overlay_height_px + round(3 * scale)

        if not user32.SetWindowPos(
            native_hwnd,
            HWND_TOPMOST,
            rect.left,
            top_px,
            self.width_px,
            overlay_height_px,
            SWP_NOACTIVATE | SWP_SHOWWINDOW,
        ):
            raise ctypes.WinError(ctypes.get_last_error())

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(33)

    def new_flake(self, x, y):
        return {
            "x": x,
            "y": y,
            "speed": random.uniform(0.7, 1.8),
            "drift": random.uniform(-0.35, 0.35),
            "radius": random.choice([0.65, 0.8, 1.0, 1.25, 1.5]),
            "alpha": random.randint(130, 240),
            "phase": random.uniform(0, math.tau),
        }

    def animate(self):
        if self.paused:
            return
        for flake in self.flakes:
            flake["phase"] += 0.05
            flake["x"] += flake["drift"] + math.sin(flake["phase"]) * 0.2
            flake["y"] += flake["speed"]
            if flake["x"] < 0:
                flake["x"] = self.width_logical
            elif flake["x"] > self.width_logical:
                flake["x"] = 0
            if flake["y"] >= self.base_y - 1:
                flake.update(
                    self.new_flake(
                        random.uniform(0, self.width_logical),
                        -random.uniform(2, 18),
                    )
                )
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        if self.ridge:
            snow = QPainterPath()
            snow.moveTo(0, self.base_y + 3)
            snow.lineTo(self.ridge[0])
            for index in range(1, len(self.ridge)):
                previous = self.ridge[index - 1]
                current = self.ridge[index]
                middle = QPointF(
                    (previous.x() + current.x()) / 2,
                    (previous.y() + current.y()) / 2,
                )
                snow.quadTo(previous, middle)
            snow.lineTo(self.width_logical, self.base_y + 3)
            snow.closeSubpath()

            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(239, 247, 255, 245))
            painter.drawPath(snow)

            edge = QPainterPath()
            edge.moveTo(self.ridge[0])
            for index in range(1, len(self.ridge)):
                previous = self.ridge[index - 1]
                current = self.ridge[index]
                middle = QPointF(
                    (previous.x() + current.x()) / 2,
                    (previous.y() + current.y()) / 2,
                )
                edge.quadTo(previous, middle)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor(255, 255, 255, 245), 1.2))
            painter.drawPath(edge)

        painter.setPen(Qt.PenStyle.NoPen)
        for flake in self.flakes:
            painter.setBrush(QColor(250, 252, 255, flake["alpha"]))
            painter.drawEllipse(
                QPointF(flake["x"], flake["y"]),
                flake["radius"],
                flake["radius"],
            )
        painter.end()


def make_icon():
    pixmap = QPixmap(32, 32)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(QPen(QColor(225, 245, 255), 2))
    painter.drawLine(16, 3, 16, 29)
    painter.drawLine(4, 10, 28, 22)
    painter.drawLine(4, 22, 28, 10)
    painter.drawLine(9, 5, 23, 27)
    painter.drawLine(9, 27, 23, 5)
    painter.end()
    return QIcon(pixmap)


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    try:
        rect, scale = get_taskbar()
        overlay = SnowOverlay(rect, scale)
    except Exception as error:
        QMessageBox.critical(None, "Taskbar Snow", str(error))
        return 1

    tray = QSystemTrayIcon(make_icon(), app)
    tray.setToolTip("Taskbar Snow")
    menu = QMenu()
    pause_action = QAction("Pause snowfall", menu)
    exit_action = QAction("Exit", menu)

    def toggle_pause():
        overlay.paused = not overlay.paused
        pause_action.setText(
            "Resume snowfall" if overlay.paused else "Pause snowfall"
        )

    pause_action.triggered.connect(toggle_pause)
    exit_action.triggered.connect(app.quit)
    menu.addAction(pause_action)
    menu.addSeparator()
    menu.addAction(exit_action)
    tray.setContextMenu(menu)
    tray.show()

    print("Taskbar Snow is running.")
    print("Right-click the snowflake icon in the system tray to pause or exit.")
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
