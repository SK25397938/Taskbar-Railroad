import ctypes
import importlib.util
import math
import random
import sys
import time
from pathlib import Path
from ctypes import wintypes

if sys.platform != "win32":
    raise SystemExit("Windows only")

try:
    ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
except Exception:
    pass

from PySide6.QtCore import Qt, QTimer, QPointF, QRectF
from PySide6.QtGui import QColor, QPainter, QPainterPath, QPen, QAction, QIcon, QPixmap, QImage, QRadialGradient, QLinearGradient
from PySide6.QtGui import QPolygonF
from PySide6.QtWidgets import QApplication, QWidget, QSystemTrayIcon, QMenu, QMessageBox
from PIL import Image, ImageDraw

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
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetSystemMetrics.argtypes = [ctypes.c_int]
user32.GetSystemMetrics.restype = ctypes.c_int
user32.IsWindowVisible.argtypes = [wintypes.HWND]
user32.IsWindowVisible.restype = wintypes.BOOL
user32.GetAncestor.argtypes = [wintypes.HWND, wintypes.UINT]
user32.GetAncestor.restype = wintypes.HWND
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, wintypes.UINT]
user32.SetWindowPos.restype = wintypes.BOOL

GWL_EXSTYLE = -20
WS_EX_TRANSPARENT = 0x20
WS_EX_LAYERED = 0x80000
WS_EX_TOOLWINDOW = 0x80
WS_EX_NOACTIVATE = 0x08000000
SWP_NOACTIVATE = 0x10
SWP_SHOWWINDOW = 0x40
HWND_TOPMOST = wintypes.HWND(-1)
GA_ROOT = 2

ASSET_DIR = Path(__file__).parent / "assets"
BIG_BOY_MODULE_PATH = ASSET_DIR / "Big Boy" / "bigboy_v8.py"
BIG_BOY_NAME = "up_bigboy_4014_animated"
TRAIN_FILES = [
    "csx_7317.png",
    "up_es44ac_2679.png",
    "up_dda40x_6936.png",
]
SPECIAL_TRAIN_DIR = ASSET_DIR / "up_988_consist"
SPECIAL_TRAIN_FILES = ["1.png", "2.png", "3.png", "4.png", "5.png", "6.png", "7.png"]
SPECIAL_TRAIN_CHANCE = 0.080
AUTORACK_TRAIN_CHANCE = 0.035
FREIGHT_FORMATIONS = (
    ("mix_consist", "Mix", 32, (1, 2)),
    ("hopper_consist", "Hopper", 21, (1, 2)),
    ("centerbeam_csx_consist", "Centerbeam Flatcar and CSX Boxcar", 33, (1, 2, 3)),
    ("autorack_consist", "Autorack", 47, (1, 2, 3, 4, 25, 26)),
    ("scb_consist", "SCB", 33, (1, 2, 3)),
    ("sf_boxcar_consist", "SF BOXCAR", 32, (1, 2)),
    ("sf_coal_consist", "SF COAL", 22, (1, 2)),
)
UP_FREIGHT_FORMATIONS = (
    ("up_autorack_consist", "UP autotrack", 21, (1,)),
    ("up_boxcar_consist", "Union Pacific Boxcar", 32, (1, 2)),
    ("up_double_stack_consist", "Double-stack Well Car", 33, (1, 2, 3)),
)
TRAIN_COUPLING_GAPS = {
    "up_988_complete_consist": -1.5,
    "amtrak_162_complete_consist": -1.5,
    "amtrak_phase_v_24_complete_consist": -1.5,
    "mix_consist": -1.5,
    "hopper_consist": -1.5,
    "centerbeam_csx_consist": -1.5,
    "autorack_consist": -1.5,
    "up_autorack_consist": -1.5,
    "up_boxcar_consist": -1.5,
    "up_double_stack_consist": -1.5,
    "scb_consist": -1.8,
    "sf_boxcar_consist": -1.5,
    "sf_coal_consist": -1.5,
}
TRAIN_EXHAUST_POINTS = {
    BIG_BOY_NAME: ((0, 0.15),),
    "csx_7317.png": ((0, 0.68),),
    "up_es44ac_2679.png": ((0, 0.68),),
    "up_dda40x_6936.png": ((0, 0.37), (0, 0.68)),
    "up_988_complete_consist": ((0, 0.68),),
    "amtrak_162_complete_consist": ((0, 0.68), (1, 0.32)),
    "amtrak_phase_v_24_complete_consist": ((0, 0.68), (1, 0.32)),
    "mix_consist": ((0, 0.68), (1, 0.68)),
    "hopper_consist": ((0, 0.68), (1, 0.68)),
    "centerbeam_csx_consist": ((0, 0.68), (1, 0.68), (2, 0.68)),
    "autorack_consist": ((0, 0.68), (1, 0.68), (2, 0.68), (3, 0.68), (4, 0.68), (5, 0.68)),
    "up_autorack_consist": ((0, 0.68),),
    "up_boxcar_consist": ((0, 0.68), (1, 0.68)),
    "up_double_stack_consist": ((0, 0.68), (1, 0.68), (2, 0.68)),
    "scb_consist": ((0, 0.68), (1, 0.68), (2, 0.68)),
    "sf_boxcar_consist": ((0, 0.68), (1, 0.68)),
    "sf_coal_consist": ((0, 0.68), (1, 0.68)),
}
TRAIN_HEIGHT = 48
BIG_BOY_HEIGHT = 96
TRAIN_SPEED = 3
MIN_GAP_SECONDS = 20
MAX_GAP_SECONDS = 30
SNOW_HEIGHT = 48
OVERLAY_HEIGHT = 82
TIMER_INTERVAL = 16
SIMULATION_INTERVAL = 33
RANDOM_STOP_CHANCE = 0.22
RANDOM_STOP_MIN_SECONDS = 10
RANDOM_STOP_MAX_SECONDS = 20
STOP_ACCELERATION = 0.010
STOP_BRAKE_ACCELERATION = 0.10
DEPARTURE_BURST_SECONDS = 2.5
SPRAY_ALPHA = 220
# Winter nights are a little longer in the scene's day/night cycle.
DUSK_CYCLE_SECONDS = 2700.0  # 45 minutes

def load_big_boy_module():
    spec = importlib.util.spec_from_file_location("taskbar_railroad_bigboy_v8", BIG_BOY_MODULE_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load Big Boy renderer: {BIG_BOY_MODULE_PATH}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.setup(200)
    module.build()
    return module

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
    return hwnd, rect, scale

class WinterExpress(QWidget):
    def __init__(self, taskbar_hwnd, rect, scale):
        super().__init__()
        self.scale = scale
        self.taskbar_hwnd = taskbar_hwnd
        self.overlay_visible = True
        self.screen_width_px = rect.right - rect.left
        self.logical_width = max(1, round(self.screen_width_px / scale))
        self.overlay_height = max(1, round(user32.GetSystemMetrics(1) / scale))
        self.taskbar_top = round(rect.top / scale)
        self.snow_offset = self.taskbar_top - SNOW_HEIGHT
        self.train_height = TRAIN_HEIGHT
        self.train_y = self.taskbar_top - self.train_height - 1
        self.speed = TRAIN_SPEED
        self.current_speed = float(TRAIN_SPEED)
        self.random_stop_x = None
        self.random_stop_selected = False
        self.random_stop_done = False
        self.random_stop_active = False
        self.random_stop_braking = False
        self.random_stop_frames = 0
        self.departure_burst = 0
        self.x = self.logical_width + 700.0
        self.train_parts = []
        self.big_boy_module = load_big_boy_module()
        self.big_boy_frame = 0
        self.big_boy_frame_elapsed = 0.0
        self.train_name = ""
        self.train_width = 0
        self.train_part_bounds = []
        self.train_part_offsets = []
        self.train_coupling_gap = 0
        self.smoke = []
        self.available_trains = self.load_available_trains()
        self.special_train_parts = self.load_special_train()
        self.autorack_train_parts = self.load_freight_formation(FREIGHT_FORMATIONS[2])
        self.wait_frames = 0
        self.paused = False
        self.snow_base_y = self.taskbar_top - 7
        self.snow_cycle = 0.0
        self.dusk_cycle = 0.0
        self.lamp_flicker = 1.0
        self.snow_intensity = 0.45
        self.snow_count_min = max(35, self.logical_width // 18)
        self.snow_count_max = max(self.snow_count_min + 1, self.logical_width // 7)
        self.ridge = []
        x = 0.0
        while x <= self.logical_width + 12:
            y = SNOW_HEIGHT - 7 - random.uniform(1, 5)
            if random.random() < 0.17:
                y -= random.uniform(2, 5)
            self.ridge.append(QPointF(x, y))
            x += random.uniform(7, 15)
        count = round(self.snow_count_min + (self.snow_count_max - self.snow_count_min) * self.snow_intensity)
        self.flakes = [
            self.new_flake(random.uniform(0, self.logical_width), random.uniform(-SNOW_HEIGHT, self.snow_base_y - 3))
            for _ in range(count)
        ]
        self.spray = []
        self.load_random_train()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Tool | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.setAttribute(Qt.WidgetAttribute.WA_QuitOnClose, False)
        self.resize(self.logical_width, self.overlay_height)
        self.show()
        QApplication.processEvents()
        native = wintypes.HWND(int(self.winId()))
        style = GetWindowLongPtr(native, GWL_EXSTYLE)
        SetWindowLongPtr(native, GWL_EXSTYLE, style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE)
        top = 0
        if not user32.SetWindowPos(native, HWND_TOPMOST, rect.left, top, self.screen_width_px, round(self.overlay_height * scale), SWP_NOACTIVATE | SWP_SHOWWINDOW):
            raise ctypes.WinError(ctypes.get_last_error())
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(TIMER_INTERVAL)

    def render_big_boy_frame(self):
        module = self.big_boy_module
        # Keep the detailed asset as the locomotive body and use only the
        # renderer's moving wheels and connecting rods as a transparent overlay.
        wheel_layer = Image.new("RGBA", (module.CW, module.CH), (0, 0, 0, 0))
        wheel_draw = ImageDraw.Draw(wheel_layer)
        frame_number = self.big_boy_frame % module.N
        for x, radius in module.SMALL:
            module.small_wheel_dyn(wheel_draw, x, module.YR - radius, radius,
                                   module.small_ang(frame_number, radius))
        wheel_layer.alpha_composite(module.TRUCKS)
        module.bogie_dynamic(wheel_draw, frame_number)
        distance = module.DIST_LOOP * frame_number / module.N
        angle = 0.5 - distance / module.R
        angles = (angle + module.ENG_F["phase"], angle + module.ENG_R["phase"])
        for engine, wheel_angle in zip((module.ENG_F, module.ENG_R), angles):
            for x in engine["axles"]:
                module.wheel(wheel_draw, x, module.YC, module.R, wheel_angle)
            module.engine(wheel_draw, engine, wheel_angle)

        # Map the renderer's wheel coordinate area onto the supplied sprite.
        # The asset is already the desired full-train silhouette and is scaled
        # to the same 48 px height as the other locomotives.
        source_x = round((20 - module.X0) * module.SC)
        source_y = round((30 - module.Y0) * module.SC)
        source_width = round(2540 * module.SC)
        source_height = round(400 * module.SC)
        box = (source_x, source_y, source_x + source_width, source_y + source_height)
        body = Image.open(ASSET_DIR / "bigboy.png").convert("RGBA")
        body = body.resize((round(body.width * self.train_height / body.height), self.train_height), Image.Resampling.LANCZOS)
        wheels = wheel_layer.crop(box).resize(body.size, Image.Resampling.LANCZOS)
        body.alpha_composite(wheels)
        raw = body.tobytes("raw", "RGBA")
        image = QImage(raw, body.width, body.height, body.width * 4, QImage.Format.Format_RGBA8888).copy()
        return QPixmap.fromImage(image)

    def load_available_trains(self):
        available = []
        for filename in TRAIN_FILES:
            path = ASSET_DIR / filename
            if not path.exists():
                continue
            image = QPixmap(str(path))
            if not image.isNull():
                scaled = image.scaledToHeight(self.train_height, Qt.TransformationMode.SmoothTransformation)
                available.append((filename, [scaled]))
        amtrak_formations = [
            ("amtrak_162_complete_consist", ASSET_DIR / "amtrak_146_831_consist"),
            ("amtrak_phase_v_24_complete_consist", ASSET_DIR / "amtrak_phase_v_consist"),
        ]
        for name, directory in amtrak_formations:
            parts = []
            for filename in ["1.png", "2.png", "3.png", "4.png", "5.png", "6.png"]:
                path = directory / filename
                if not path.exists():
                    parts = []
                    break
                image = QPixmap(str(path))
                if image.isNull():
                    parts = []
                    break
                parts.append(image.scaledToHeight(self.train_height, Qt.TransformationMode.SmoothTransformation))
            if parts:
                available.append((name, parts))
        for formation in FREIGHT_FORMATIONS + UP_FREIGHT_FORMATIONS:
            available.append((formation[0], self.load_freight_formation(formation)))
        if not available:
            raise RuntimeError("No locomotive PNGs found in the assets folder.")
        return available

    def load_freight_formation(self, formation):
        name, folder, count, locomotives = formation
        directory = ASSET_DIR / folder
        ordered_numbers = list(locomotives) + [number for number in range(1, count + 1) if number not in locomotives]
        missing = [number for number in ordered_numbers if not (directory / f"{number}.png").is_file()]
        if missing:
            raise RuntimeError(f"{name} is missing image files: {', '.join(f'{number}.png' for number in missing)}")
        parts = []
        for number in ordered_numbers:
            image = QPixmap(str(directory / f"{number}.png"))
            if image.isNull():
                raise RuntimeError(f"{name} has an unreadable image: {number}.png")
            parts.append(image.scaledToHeight(self.train_height, Qt.TransformationMode.SmoothTransformation))
        return parts

    def load_special_train(self):
        parts = []
        for filename in SPECIAL_TRAIN_FILES:
            path = SPECIAL_TRAIN_DIR / filename
            if not path.exists():
                return []
            image = QPixmap(str(path))
            if image.isNull():
                return []
            parts.append(image.scaledToHeight(self.train_height, Qt.TransformationMode.SmoothTransformation))
        return parts

    def load_random_train(self):
        rare_roll = random.random()
        if self.special_train_parts and self.train_name != "up_988_complete_consist" and rare_roll < SPECIAL_TRAIN_CHANCE:
            self.train_name = "up_988_complete_consist"
            self.train_parts = self.special_train_parts
        elif self.autorack_train_parts and self.train_name != "autorack_consist" and SPECIAL_TRAIN_CHANCE <= rare_roll < SPECIAL_TRAIN_CHANCE + AUTORACK_TRAIN_CHANCE:
            self.train_name = "autorack_consist"
            self.train_parts = self.autorack_train_parts
        else:
            choices = self.available_trains + [(BIG_BOY_NAME, [self.render_big_boy_frame()])]
            if len(choices) > 1 and self.train_name:
                choices = [item for item in choices if item[0] != self.train_name] or choices
            self.train_name, self.train_parts = random.choice(choices)
        self.train_coupling_gap = TRAIN_COUPLING_GAPS.get(self.train_name, 0)
        self.train_part_bounds = [self.visible_bounds(part) for part in self.train_parts]
        self.train_width = sum(right - left for left, _, right, _ in self.train_part_bounds) + self.train_coupling_gap * (len(self.train_parts) - 1)
        self.train_part_offsets = []
        part_offset = 0
        for left, _, right, _ in self.train_part_bounds:
            self.train_part_offsets.append(part_offset)
            part_offset += right - left + self.train_coupling_gap
        self.x = self.logical_width + 20
        self.current_speed = float(self.speed)
        self.random_stop_selected = random.random() < RANDOM_STOP_CHANCE
        self.random_stop_x = random.uniform(self.logical_width * 0.20, self.logical_width * 0.78) if self.random_stop_selected else None
        self.random_stop_done = False
        self.random_stop_active = False
        self.random_stop_braking = False
        self.random_stop_frames = 0
        self.departure_burst = 0
        self.smoke = []

    def visible_bounds(self, pixmap):
        image = pixmap.toImage().convertToFormat(QImage.Format.Format_ARGB32)
        left = image.width()
        top = image.height()
        right = bottom = -1
        for y in range(image.height()):
            for x in range(image.width()):
                if image.pixel(x, y) >> 24:
                    left = min(left, x)
                    top = min(top, y)
                    right = max(right, x + 1)
                    bottom = max(bottom, y + 1)
        if right < 0:
            return 0, 0, image.width(), image.height()
        return left, top, right, bottom

    def new_flake(self, x, y):
        return {
            "x": x,
            "y": y,
            "speed": random.uniform(0.65, 1.0 + self.snow_intensity * 1.5),
            "drift": random.uniform(-0.35, 0.35),
            "radius": random.choice([0.65, 0.8, 1.0, 1.25, 1.5]),
            "alpha": random.randint(130, 240),
            "phase": random.uniform(0, math.tau),
        }

    def emit_smoke(self):
        points = TRAIN_EXHAUST_POINTS.get(self.train_name, ((0, 0.68),))
        burst = self.departure_burst > 0
        # 1.0 at the moment the train restarts, fading to 0 as the burst ends
        power = min(1.0, self.departure_burst / (DEPARTURE_BURST_SECONDS * 1000 / TIMER_INTERVAL)) if burst else 0.0
        for part_index, position in points:
            is_big_boy = self.train_name == BIG_BOY_NAME
            spawn_chance = 0.5 + 0.4 * power if burst else (0.92 if is_big_boy else 0.42)
            if random.random() > spawn_chance:
                continue
            left, _, right, _ = self.train_part_bounds[part_index]
            exhaust_x = self.x + self.train_part_offsets[part_index] + (right - left) * position
            exhaust_y = self.train_y + 2
            if burst:
                puff_count = (2 if is_big_boy else 1) + (1 if random.random() < 0.5 * power else 0)
            else:
                puff_count = random.randint(2, 3) if is_big_boy else 1
            for _ in range(puff_count):
                normal_vx = random.uniform(0.05, 0.55)
                normal_vy = random.uniform(-0.75, -0.35)
                puff = {
                    "x": exhaust_x + random.uniform(-4, 4) * (1 - 0.5 * power),
                    "y": exhaust_y + random.uniform(-1, 2),
                    "vx": normal_vx,
                    "vy": normal_vy,
                    "r": random.uniform(3.0, 4.5) + 1.5 * power,
                    "life": random.uniform(55, 85) + 15 * power,
                    "max_life": 100 if burst else 85,
                    "phase": random.uniform(0, math.tau),
                }
                if power > 0:
                    # shoot straight up with force, then ease into ordinary drifting smoke
                    puff["vx"] = normal_vx * (1 - power) + random.uniform(-0.08, 0.15) * power
                    puff["vy"] = normal_vy * (1 - power) - random.uniform(3.0, 4.2) * power
                    puff["vx_end"] = normal_vx
                    puff["vy_end"] = normal_vy
                    puff["wobble"] = 0.12 * (1 - 0.75 * power)
                self.smoke.append(puff)

    def animate_snow(self):
        if self.paused:
            return
        self.snow_cycle += TIMER_INTERVAL / 1000
        self.snow_intensity = 0.5 + 0.5 * math.sin(self.snow_cycle * math.tau / 90)
        target_count = round(
            self.snow_count_min + (self.snow_count_max - self.snow_count_min) * self.snow_intensity
        )
        if len(self.flakes) < target_count:
            for _ in range(min(2, target_count - len(self.flakes))):
                self.flakes.append(self.new_flake(random.uniform(0, self.logical_width), -random.uniform(2, self.overlay_height)))
        elif len(self.flakes) > target_count:
            del self.flakes[target_count:]
        for flake in self.flakes:
            flake["phase"] += 0.05
            flake["x"] += flake["drift"] + math.sin(flake["phase"]) * 0.2
            flake["y"] += flake["speed"]
            if flake["x"] < 0:
                flake["x"] = self.logical_width
            elif flake["x"] > self.logical_width:
                flake["x"] = 0
            if flake["y"] >= self.snow_base_y - 1:
                flake.update(self.new_flake(random.uniform(0, self.logical_width), -random.uniform(2, self.overlay_height)))

    def animate_gust(self):
        """Occasionally push the falling snow sideways with a smooth gust."""
        def frames(seconds):
            return round(seconds * 1000 / TIMER_INTERVAL)

        if not hasattr(self, "gust_wait"):
            self.gust_wait, self.gust_left = frames(10), 0
        if self.paused:
            return

        if self.gust_left <= 0:
            self.gust_wait -= 1
            if self.gust_wait > 0:
                return
            self.gust_total = self.gust_left = frames(random.uniform(4, 7))
            self.gust_power = random.choice((-1, 1)) * random.uniform(1.5, 2.8)
            self.gust_wait = frames(random.uniform(30, 70))

        wind = self.gust_power * math.sin(math.pi * self.gust_left / self.gust_total)
        for flake in self.flakes:
            flake["x"] = (flake["x"] + wind * flake["radius"]) % self.logical_width
        if self.lantern is not None:
            self.lantern["x"] += wind * 0.8
        self.gust_left -= 1

    def desktop_is_active(self):
        foreground = user32.GetForegroundWindow()
        if not foreground:
            return True
        root = user32.GetAncestor(foreground, GA_ROOT)
        if not root or root == user32.FindWindowW("Progman", None) or root == user32.FindWindowW("WorkerW", None):
            return True
        return not user32.IsWindowVisible(root)

    def update_scene(self):
        step = TIMER_INTERVAL / SIMULATION_INTERVAL
        show = self.desktop_is_active()
        if show != self.overlay_visible:
            self.overlay_visible = show
            if show:
                self.show()
                native = wintypes.HWND(int(self.winId()))
                user32.SetWindowPos(native, HWND_TOPMOST, 0, 0, 0, 0, SWP_NOACTIVATE | 0x0001 | 0x0002 | SWP_SHOWWINDOW)
            else:
                self.hide()
        self.animate_snow()
        self.animate_gust()
        if not self.paused:
            self.dusk_cycle = (self.dusk_cycle + TIMER_INTERVAL / 1000) % DUSK_CYCLE_SECONDS
            if random.random() < 0.16:
                self.lamp_flicker = random.uniform(0.68, 0.96)
            else:
                self.lamp_flicker = min(1.0, self.lamp_flicker + 0.08)
        if not self.paused:
            if self.train_name == BIG_BOY_NAME:
                wheel_rate = 0.0
                if self.wait_frames == 0 and not self.random_stop_active:
                    wheel_rate = min(1.0, max(0.0, self.current_speed / max(float(self.speed), 1.0)))
                self.big_boy_frame_elapsed += step * wheel_rate
                if self.big_boy_frame_elapsed >= 1.0:
                    self.big_boy_frame += int(self.big_boy_frame_elapsed)
                    self.big_boy_frame_elapsed %= 1.0
                    self.train_parts = [self.render_big_boy_frame()]
                    self.train_part_bounds = [self.visible_bounds(self.train_parts[0])]
                    self.train_width = self.train_part_bounds[0][2] - self.train_part_bounds[0][0]
                self.train_y = self.taskbar_top - self.train_height - 1
            else:
                self.train_y = self.taskbar_top - self.train_height - 1
            if self.wait_frames > 0:
                self.wait_frames -= step
                if self.wait_frames <= 0:
                    self.wait_frames = 0
                    self.load_random_train()
            else:
                if self.random_stop_selected and not self.random_stop_done:
                    if self.random_stop_active:
                        self.random_stop_frames -= step
                        if self.random_stop_frames <= 0:
                            self.random_stop_active = False
                            self.random_stop_done = True
                            self.departure_burst = round(DEPARTURE_BURST_SECONDS * 1000 / TIMER_INTERVAL)
                    else:
                        distance = max(0.0, self.x - self.random_stop_x)
                        braking_distance = (self.current_speed * self.current_speed) / (2 * STOP_BRAKE_ACCELERATION)
                        if self.random_stop_braking or distance <= braking_distance + 1:
                            self.random_stop_braking = True
                            if distance <= max(self.current_speed, 0.5):
                                self.x = self.random_stop_x
                                self.current_speed = 0.0
                                self.random_stop_active = True
                                self.random_stop_frames = random.randint(
                                    round(RANDOM_STOP_MIN_SECONDS * 1000 / TIMER_INTERVAL),
                                    round(RANDOM_STOP_MAX_SECONDS * 1000 / TIMER_INTERVAL),
                                )
                            else:
                                self.current_speed = min(
                                    self.current_speed,
                                    math.sqrt(2 * STOP_BRAKE_ACCELERATION * distance),
                                )
                if not self.random_stop_active:
                    self.current_speed = min(float(self.speed), self.current_speed + STOP_ACCELERATION * step)
                    self.x -= self.current_speed * step
                if self.departure_burst > 0:
                    self.departure_burst -= step
                if self.x < -self.train_width - 30:
                    self.wait_frames = random.randint(round(MIN_GAP_SECONDS * 1000 / TIMER_INTERVAL), round(MAX_GAP_SECONDS * 1000 / TIMER_INTERVAL))
                    self.smoke = []
                else:
                    if not self.random_stop_active:
                        self.emit_smoke()
                    alive = []
                    for puff in self.smoke:
                        puff["phase"] += 0.035
                        if "vx_end" in puff:
                            puff["vx"] += (puff["vx_end"] - puff["vx"]) * 0.025
                            puff["vy"] += (puff["vy_end"] - puff["vy"]) * 0.025
                        puff["x"] += (puff["vx"] + math.sin(puff["phase"]) * puff.get("wobble", 0.12)) * step
                        puff["y"] += puff["vy"] * step
                        puff["r"] += 0.045 * step
                        puff["life"] -= step
                        if puff["life"] > 0:
                            alive.append(puff)
                    self.smoke = alive
        self.animate_spray()
        self.update()

    def animate_spray(self):
        """Tiny puffs of snow pushed aside by the lead locomotive's nose."""
        if self.paused:
            return
        step = TIMER_INTERVAL / SIMULATION_INTERVAL
        moving = (
            self.wait_frames == 0 and not self.random_stop_active
            and self.current_speed > 0.2 and 0 <= self.x <= self.logical_width
        )
        if moving and random.random() < 0.7 * min(1.0, self.current_speed / TRAIN_SPEED) + 0.1:
            for _ in range(random.randint(1, 3)):
                soft = random.random() < 0.3
                self.spray.append({
                    "x": self.x - random.uniform(0, 3),
                    "y": self.taskbar_top - random.uniform(7, 12),
                    "vx": -random.uniform(3.4, 5.6),
                    "vy": -random.uniform(0.5, 1.6),
                    "r": random.uniform(2.0, 3.2) if soft else random.uniform(0.7, 1.5),
                    "alpha": SPRAY_ALPHA * (0.35 if soft else 1.0),
                    "life": random.uniform(14, 26),
                    "max_life": 26.0,
                })
        alive = []
        for puff in self.spray:
            puff["x"] += puff["vx"] * step
            puff["y"] += puff["vy"] * step
            puff["vx"] *= 0.95
            puff["vy"] += 0.06 * step
            puff["life"] -= step
            if puff["life"] > 0 and puff["y"] < self.taskbar_top - 6:
                alive.append(puff)
        self.spray = alive

    def paint_snowbank(self, painter):
        if not self.ridge:
            return
        snow = QPainterPath()
        snow.moveTo(0, SNOW_HEIGHT)
        snow.lineTo(self.ridge[0])
        for index in range(1, len(self.ridge)):
            previous = self.ridge[index - 1]
            current = self.ridge[index]
            middle = QPointF((previous.x() + current.x()) / 2, (previous.y() + current.y()) / 2)
            snow.quadTo(previous, middle)
        snow.lineTo(self.logical_width, SNOW_HEIGHT)
        snow.closeSubpath()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(239, 247, 255, 245))
        painter.drawPath(snow)
        edge = QPainterPath()
        edge.moveTo(self.ridge[0])
        for index in range(1, len(self.ridge)):
            previous = self.ridge[index - 1]
            current = self.ridge[index]
            middle = QPointF((previous.x() + current.x()) / 2, (previous.y() + current.y()) / 2)
            edge.quadTo(previous, middle)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(255, 255, 255, 245), 1.2))
        painter.drawPath(edge)

    def paint_lamp(self, painter: QPainter):
        """Draw the glowing railway lamp post on the snowbank."""
        flicker = self.lamp_flicker
        base_y = self.taskbar_top - 6
        lamp_x = self.logical_width * 0.09
        lamp_height = 42
        lamp_top = base_y - lamp_height

        post_pen = QPen(QColor(42, 45, 48, 255), 2.5)
        post_pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(post_pen)
        painter.drawLine(QPointF(lamp_x, lamp_top + 10), QPointF(lamp_x, base_y))

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(35, 38, 40, 255))
        painter.drawRoundedRect(lamp_x - 2.5, base_y - 4, 5, 5, 1, 1)
        painter.setPen(QPen(QColor(42, 45, 48, 255), 1.5))
        painter.drawLine(QPointF(lamp_x - 4, lamp_top + 10), QPointF(lamp_x + 4, lamp_top + 10))

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(48, 52, 55, 255))
        cap = QPolygonF([QPointF(lamp_x, lamp_top), QPointF(lamp_x - 5, lamp_top + 4), QPointF(lamp_x + 5, lamp_top + 4)])
        painter.drawPolygon(cap)
        painter.drawRect(lamp_x - 4, lamp_top + 4, 8, 7)

        glass = QLinearGradient(0, lamp_top + 5, 0, lamp_top + 10)
        glass.setColorAt(0.0, QColor(255, 238, 178, int(245 * flicker)))
        glass.setColorAt(1.0, QColor(255, 196, 84, int(245 * flicker)))
        painter.setBrush(glass)
        painter.drawRect(QRectF(lamp_x - 3, lamp_top + 5, 6, 5))

        bulb_glow = QRadialGradient(QPointF(lamp_x, lamp_top + 7), 5)
        bulb_glow.setColorAt(0.0, QColor(255, 255, 230, int(255 * flicker)))
        bulb_glow.setColorAt(0.6, QColor(255, 230, 130, int(240 * flicker)))
        bulb_glow.setColorAt(1.0, QColor(255, 190, 60, int(100 * flicker)))
        painter.setBrush(bulb_glow)
        painter.drawEllipse(QPointF(lamp_x, lamp_top + 7), 3.0, 3.5)

    def drop_snow_clumps(self):
        x, y = self.logical_width * 0.09, self.taskbar_top - 48
        for dx, vx, radius in ((-4, -0.5, 2.8), (1, 0.15, 2.2), (4, 0.55, 1.9)):
            self.clumps.append({
                "x": x + dx, "y": y, "vx": vx, "vy": 0.0,
                "r": radius, "burst": False,
            })

    def paint_snow_cap(self, painter: QPainter):
        """Build snow on the lamp, then break it into falling clumps."""
        if not hasattr(self, "cap_level"):
            self.cap_level, self.cap_seconds, self.clumps = 0.0, 15, []
        if not self.paused:
            self.cap_level += TIMER_INTERVAL / (self.cap_seconds * 1000)
            if self.cap_level >= 1.0:
                self.drop_snow_clumps()
                self.cap_level, self.cap_seconds = 0.0, random.uniform(60, 120)

        x, top = self.logical_width * 0.09, self.taskbar_top - 48
        height = 6 * self.cap_level
        if height < 0.3:
            return
        cap = QPainterPath(QPointF(x - 6, top + 4))
        cap.quadTo(x - 3, top - height, x, top - height)
        cap.quadTo(x + 3, top - height, x + 6, top + 4)
        cap.quadTo(x, top, x - 6, top + 4)
        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(246, 250, 255))
        painter.drawPath(cap)
        painter.restore()

    def paint_snow_clumps(self, painter: QPainter):
        """Animate falling snow clumps and their small landing bursts."""
        ground = self.taskbar_top - 9
        clumps = getattr(self, "clumps", [])
        if not self.paused:
            bits = []
            for clump in clumps:
                clump["vy"] += 0.08
                clump["x"] += clump["vx"]
                clump["y"] += clump["vy"]
                if clump["y"] >= ground:
                    if not clump["burst"]:
                        for _ in range(5):
                            bits.append({
                                "x": clump["x"], "y": ground - 1,
                                "vx": random.uniform(-1, 1),
                                "vy": -random.uniform(0.4, 1.1),
                                "r": 0.9, "burst": True,
                            })
                else:
                    bits.append(clump)
            self.clumps = clumps = bits

        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(246, 250, 255))
        for clump in clumps:
            painter.drawEllipse(
                QPointF(clump["x"], clump["y"]),
                clump["r"], clump["r"] * 0.85,
            )
        painter.restore()

    def paint_lamp_halo(self, painter: QPainter):
        """Warm light falling off with distance; drawn behind the trains so it never shows through them."""
        lamp_x = self.logical_width * 0.09
        centre = QPointF(lamp_x, self.taskbar_top - 6 - 44 + 7)
        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        halo = QRadialGradient(centre, 72)
        for position, alpha, colour in (
            (0.00, 120, (255, 226, 150)), (0.05, 88, (255, 214, 128)), (0.12, 52, (255, 200, 105)),
            (0.25, 24, (255, 184, 85)), (0.50, 8, (255, 165, 65)), (0.75, 2, (255, 150, 50)),
            (1.00, 0, (255, 140, 40)),
        ):
            halo.setColorAt(position, QColor(*colour, alpha))
        painter.setBrush(halo)
        painter.drawEllipse(centre, 72, 72)
        painter.restore()

    def paint_lamp_pool(self, painter: QPainter):
        """Soft pool of lamp light lying on the snowbank only (clipped to the snow, so trains stay unlit)."""
        snow = QPainterPath()
        snow.moveTo(0, SNOW_HEIGHT)
        snow.lineTo(self.ridge[0])
        for index in range(1, len(self.ridge)):
            previous = self.ridge[index - 1]
            current = self.ridge[index]
            snow.quadTo(previous, QPointF((previous.x() + current.x()) / 2, (previous.y() + current.y()) / 2))
        snow.lineTo(self.logical_width, SNOW_HEIGHT)
        snow.closeSubpath()
        painter.save()
        painter.translate(0, self.snow_offset)
        painter.setClipPath(snow)
        painter.translate(self.logical_width * 0.09, SNOW_HEIGHT - 9)
        painter.scale(1.0, 0.2)
        pool = QRadialGradient(QPointF(0, 0), 56)
        pool.setColorAt(0.0, QColor(255, 214, 128, 85))
        pool.setColorAt(0.35, QColor(255, 196, 100, 38))
        pool.setColorAt(1.0, QColor(255, 180, 80, 0))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(pool)
        painter.drawEllipse(QPointF(0, 0), 56, 56)
        painter.restore()

    def spawn_birds(self):
        """Initialise a small flock of 2–5 birds flying across the upper sky."""
        count = random.randint(2, 5)
        self.bird_dir = random.choice((1, -1))
        base_speed = random.uniform(1.1, 1.8)
        sky_bottom = max(80, self.taskbar_top - 120)
        base_y = random.uniform(sky_bottom * 0.25, sky_bottom * 0.72)
        start_x = -40 if self.bird_dir == 1 else self.logical_width + 40
        self.birds = []
        for i in range(count):
            self.birds.append({
                "x": start_x - i * random.uniform(16, 26) * self.bird_dir,
                "y": base_y + (1 if i % 2 == 0 else -1) * (i * random.uniform(5, 9)),
                "vx": base_speed * self.bird_dir * random.uniform(0.96, 1.04),
                "size": random.uniform(4.5, 6.8),
                "phase": random.uniform(0, math.tau),
                "flap_speed": random.uniform(0.14, 0.20),
                "bob_phase": random.uniform(0, math.tau),
                "alpha": random.randint(155, 220),
            })
        self.bird_wait = 0

    def paint_birds(self, painter: QPainter, step: float = 1.0):
        """Update and draw the flock."""
        if (
            getattr(self, "owl_state", "away") != "away"
            or getattr(self, "lantern", None) is not None
            or getattr(self, "meteors", [])
        ):
            return
        if not hasattr(self, "birds"):
            self.spawn_birds()
        if self.bird_wait > 0:
            if not self.paused:
                self.bird_wait -= step
                if self.bird_wait <= 0:
                    self.spawn_birds()
            return

        painter.save()
        painter.setBrush(Qt.BrushStyle.NoBrush)
        visible = False
        for bird in self.birds:
            if not self.paused:
                bird["phase"] += bird["flap_speed"] * step
                bird["bob_phase"] += 0.04 * step
                bird["x"] += bird["vx"] * step
                bird["y"] += math.sin(bird["bob_phase"]) * 0.12 * step
            if -80 <= bird["x"] <= self.logical_width + 80:
                visible = True

            size = bird["size"]
            wing_y = math.sin(bird["phase"]) * (size * 0.75)
            cx, cy = bird["x"], bird["y"]
            path = QPainterPath()
            path.moveTo(cx - size, cy - wing_y)
            path.quadTo(cx - size * 0.45, cy - wing_y * 0.55 - 1.2, cx, cy)
            path.quadTo(cx + size * 0.45, cy - wing_y * 0.55 - 1.2, cx + size, cy - wing_y)
            pen = QPen(QColor(245, 249, 255, bird["alpha"]), 1.35)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
            painter.setPen(pen)
            painter.drawPath(path)
        painter.restore()

        if not visible and not self.paused:
            self.bird_wait = random.randint(
                round(40 * 1000 / TIMER_INTERVAL),
                round(100 * 1000 / TIMER_INTERVAL),
            )

    def paint_shooting_star(self, painter: QPainter):
        """Draw an occasional shooting star with a fading tail."""
        def frames(seconds):
            return round(seconds * 1000 / TIMER_INTERVAL)

        if not hasattr(self, "star"):
            self.star = None
            self.star_wait = frames(5)

        if self.star is None:
            if self.paused:
                return
            self.star_wait -= 1
            if self.star_wait > 0:
                return
            direction = random.choice((1, -1))
            life = frames(random.uniform(0.8, 1.3))
            self.star = {
                "x": random.uniform(self.logical_width * 0.2, self.logical_width * 0.8),
                "y": random.uniform(20, max(40, self.taskbar_top * 0.3)),
                "vx": direction * random.uniform(7, 10),
                "vy": random.uniform(2.5, 4),
                "life": life,
                "max_life": life,
            }

        star = self.star
        if not self.paused:
            star["x"] += star["vx"]
            star["y"] += star["vy"]
            star["life"] -= 1

        if star["life"] <= 0:
            self.star = None
            self.star_wait = frames(random.uniform(45, 120))
            return

        fade = math.sin(math.pi * star["life"] / star["max_life"])
        head = QPointF(star["x"], star["y"])
        tail = QPointF(star["x"] - star["vx"] * 10, star["y"] - star["vy"] * 10)

        trail = QLinearGradient(head, tail)
        trail.setColorAt(0.0, QColor(255, 255, 255, int(230 * fade)))
        trail.setColorAt(1.0, QColor(170, 205, 255, 0))

        painter.save()
        pen = QPen(trail, 1.8)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.drawLine(head, tail)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(255, 255, 255, int(255 * fade)))
        painter.drawEllipse(head, 1.8, 1.8)
        painter.restore()

    def paint_owl(self, painter: QPainter):
        """Draw an owl that occasionally flies to and perches on the lamp."""
        def frames(seconds):
            return round(seconds * 1000 / TIMER_INTERVAL)

        if not hasattr(self, "owl_state"):
            self.owl_state, self.owl_timer, self.owl_side = "away", frames(12), 1
            self.owl_flight = frames(3.5)

        birds_active = any(
            -80 <= bird["x"] <= self.logical_width + 80
            for bird in getattr(self, "birds", [])
        ) and getattr(self, "bird_wait", 0) <= 0
        if self.owl_state == "away" and birds_active:
            return

        owl_speed = 3.0  # logical pixels per frame
        perch_x = self.logical_width * 0.09

        def edge_distance(side):
            return (self.logical_width + 60 - perch_x) if side == 1 else (perch_x + 60)

        def flight_frames(side):
            return max(1, round(edge_distance(side) / owl_speed))

        perch = QPointF(self.logical_width * 0.09, self.taskbar_top - 48 - 7)
        flight = self.owl_flight

        if not self.paused:
            self.owl_timer -= 1
            if self.owl_timer <= 0:
                if self.owl_state == "away":
                    self.owl_side = random.choice((-1, 1))
                    self.owl_flight = flight_frames(self.owl_side)
                    self.owl_state, self.owl_timer = "arriving", self.owl_flight
                elif self.owl_state == "arriving":
                    self.owl_state, self.owl_timer = "perched", frames(random.uniform(15, 30))
                elif self.owl_state == "perched":
                    # Leave through the opposite side from the one used to arrive.
                    self.owl_side = -self.owl_side
                    self.owl_flight = flight_frames(self.owl_side)
                    self.owl_state, self.owl_timer = "leaving", self.owl_flight
                else:
                    # Stay off-screen for a while before starting another pass.
                    self.owl_state, self.owl_timer = "away", frames(random.uniform(240, 420))

        flight = self.owl_flight

        if self.owl_state == "away":
            return

        flying = self.owl_state != "perched"
        x, y = perch.x(), perch.y()
        if flying:
            left = max(0.0, self.owl_timer / flight)
            away = left if self.owl_state == "arriving" else 1 - left
            x += self.owl_side * edge_distance(self.owl_side) * away
            y -= 130 * away * away + 8 * math.sin(math.pi * away)

        painter.save()
        painter.translate(x, y)
        painter.scale(0.7, 0.7)
        painter.setPen(Qt.PenStyle.NoPen)
        body = QColor(126, 98, 74)

        if flying:
            flap = 7 * math.sin(self.owl_timer * 0.3)
            painter.setBrush(QColor(104, 80, 60))
            for side in (-1, 1):
                painter.drawPolygon(QPolygonF([
                    QPointF(side * 3, -2),
                    QPointF(side * 14, -flap),
                    QPointF(side * 4, 3),
                ]))

        painter.setBrush(body)
        painter.drawEllipse(QPointF(0, 0), 5.5, 7)
        painter.drawPolygon(QPolygonF([
            QPointF(-5, -4), QPointF(-4, -10), QPointF(-1, -6),
        ]))
        painter.drawPolygon(QPolygonF([
            QPointF(5, -4), QPointF(4, -10), QPointF(1, -6),
        ]))
        painter.setBrush(QColor(196, 170, 138))
        painter.drawEllipse(QPointF(0, 2), 3.2, 4)

        blinking = not flying and self.owl_timer % frames(4) < frames(0.15)
        for side in (-2.2, 2.2):
            if blinking:
                painter.setPen(QPen(QColor(50, 35, 25), 1))
                painter.drawLine(QPointF(side - 1.5, -3), QPointF(side + 1.5, -3))
                painter.setPen(Qt.PenStyle.NoPen)
            else:
                painter.setBrush(QColor(255, 214, 90))
                painter.drawEllipse(QPointF(side, -3), 1.9, 1.9)
                painter.setBrush(QColor(30, 22, 18))
                painter.drawEllipse(QPointF(side, -3), 0.9, 0.9)

        painter.setBrush(QColor(232, 152, 60))
        painter.drawPolygon(QPolygonF([
            QPointF(-1.2, -1.5), QPointF(1.2, -1.5), QPointF(0, 1),
        ]))
        painter.restore()

    def paint_squirrel(self, painter: QPainter):
        """Draw the squirrel only when the owl and railguard are absent."""
        if (getattr(self, "owl_state", "away") != "away"
                or getattr(self, "master_state", "away") != "away"):
            return
        def frames(seconds):
            return max(1, round(seconds * 1000 / TIMER_INTERVAL))
        if not hasattr(self, "sq_state"):
            self.sq_state, self.sq_timer = "away", frames(8)
            self.sq_x, self.sq_face, self.sq_walk = -30.0, 1, 0.0
        if not self.paused:
            self.sq_timer -= 1
            if self.sq_state == "away" and self.sq_timer <= 0:
                self.sq_state, self.sq_timer = "walking", frames(5)
                self.sq_x, self.sq_face = -24.0, 1
            elif self.sq_state == "walking":
                self.sq_x += self.sq_face * 1.1
                self.sq_walk += 0.25
                if self.sq_timer <= 0 or self.sq_x > self.logical_width * 0.18:
                    self.sq_state, self.sq_timer = "nibbling", frames(4)
            elif self.sq_state == "nibbling" and self.sq_timer <= 0:
                self.sq_state, self.sq_timer = "walking_out", frames(5)
                self.sq_face = -1
            elif self.sq_state == "walking_out":
                self.sq_x += self.sq_face * 1.1
                self.sq_walk += 0.25
                if self.sq_x < -30:
                    self.sq_state, self.sq_timer = "away", frames(random.uniform(8, 16))
        if self.sq_state == "away":
            return
        painter.save()
        painter.translate(self.sq_x, self.snow_offset + SNOW_HEIGHT - 8)
        painter.scale(0.38 * self.sq_face, 0.38)
        painter.setPen(Qt.PenStyle.NoPen)
        fur, dark = QColor(196, 106, 48), QColor(140, 70, 34)
        painter.setBrush(dark); painter.drawEllipse(QPointF(-6, -7), 8, 6)
        painter.setBrush(fur); painter.drawEllipse(QPointF(0, -9), 11, 7)
        painter.drawEllipse(QPointF(9, -17), 6, 6)
        painter.setBrush(dark); painter.drawEllipse(QPointF(7, -24), 2, 4)
        painter.drawEllipse(QPointF(12, -24), 2, 4)
        painter.setBrush(QColor(28, 18, 14)); painter.drawEllipse(QPointF(14, -18), 1.2, 1.2)
        painter.restore()

    def paint_sky_lantern(self, painter: QPainter):
        """Draw a softly glowing lantern drifting upward through the sky."""
        def frames(seconds):
            return round(seconds * 1000 / TIMER_INTERVAL)

        if not hasattr(self, "lantern"):
            self.lantern, self.lantern_wait = None, frames(8)

        birds_active = any(
            -80 <= bird["x"] <= self.logical_width + 80
            for bird in getattr(self, "birds", [])
        ) and getattr(self, "bird_wait", 0) <= 0

        if self.lantern is None:
            if self.paused or birds_active:
                return
            self.lantern_wait -= 1
            if self.lantern_wait > 0:
                return
            self.lantern = {
                "x": random.uniform(self.logical_width * 0.2, self.logical_width * 0.85),
                "y": self.taskbar_top - 90,
                "age": 0,
                "life": frames(random.uniform(25, 35)),
            }

        item = self.lantern
        if not self.paused:
            item["age"] += 1
            item["y"] -= 0.3
            item["x"] += 0.12 + 0.15 * math.sin(item["age"] * 0.02)

        if item["age"] >= item["life"]:
            self.lantern, self.lantern_wait = None, frames(random.uniform(50, 120))
            return

        fade = min(
            1.0,
            item["age"] / frames(3),
            (item["life"] - item["age"]) / frames(3),
        )
        centre = QPointF(item["x"], item["y"])

        painter.save()
        painter.setPen(Qt.PenStyle.NoPen)
        halo = QRadialGradient(centre, 18)
        halo.setColorAt(0.0, QColor(255, 180, 80, int(110 * fade)))
        halo.setColorAt(1.0, QColor(255, 140, 40, 0))
        painter.setBrush(halo)
        painter.drawEllipse(centre, 18, 18)
        painter.setBrush(QColor(255, 172, 72, int(225 * fade)))
        x, y = centre.x(), centre.y()
        painter.drawPolygon(QPolygonF([
            QPointF(x - 4, y - 5), QPointF(x + 4, y - 5),
            QPointF(x + 3, y + 5), QPointF(x - 3, y + 5),
        ]))
        painter.setBrush(QColor(255, 240, 180, int(255 * fade)))
        painter.drawEllipse(QPointF(x, y + 3), 1.6, 1.6)
        painter.restore()

    def paint_meteor_shower(self, painter: QPainter):
        """Draw a rare, twelve-second meteor shower during a clear sky."""
        if not hasattr(self, "shower_at"):
            self.shower_at = time.monotonic() + 20
            self.shower_frames, self.meteors = 0, []

        birds_active = any(
            -80 <= bird["x"] <= self.logical_width + 80
            for bird in getattr(self, "birds", [])
        ) and getattr(self, "bird_wait", 0) <= 0
        sky_blocked = birds_active or getattr(self, "lantern", None) is not None

        if not self.paused:
            if not self.meteors and not sky_blocked and time.monotonic() >= self.shower_at:
                self.shower_at = time.monotonic() + 3600
                self.shower_frames = round(12000 / TIMER_INTERVAL)
            if self.shower_frames > 0 and not sky_blocked:
                self.shower_frames -= 1
                if random.random() < 0.035:
                    self.meteors.append({
                        "x": random.uniform(self.logical_width * 0.2, self.logical_width * 1.1),
                        "y": random.uniform(0, self.taskbar_top * 0.25),
                        "speed": random.uniform(7, 11),
                        "age": 0,
                        "life": random.randint(40, 65),
                    })
            for meteor in self.meteors:
                meteor["x"] -= meteor["speed"]
                meteor["y"] += meteor["speed"] * 0.5
                meteor["age"] += 1
            self.meteors = [meteor for meteor in self.meteors if meteor["age"] < meteor["life"]]

        painter.save()
        for meteor in self.meteors:
            alpha = int(230 * math.sin(math.pi * meteor["age"] / meteor["life"]))
            head = QPointF(meteor["x"], meteor["y"])
            tail = QPointF(
                meteor["x"] + meteor["speed"] * 7,
                meteor["y"] - meteor["speed"] * 3.5,
            )
            trail = QLinearGradient(head, tail)
            trail.setColorAt(0.0, QColor(255, 255, 255, alpha))
            trail.setColorAt(1.0, QColor(170, 205, 255, 0))
            painter.setPen(QPen(trail, 1.5))
            painter.drawLine(head, tail)
        painter.restore()

    def paint_dusk_glow(self, painter: QPainter):
        """Draw a faint pink band using a repeating winter forty-five-minute cycle."""
        cycle_position = self.dusk_cycle / DUSK_CYCLE_SECONDS
        strength = math.sin(math.pi * cycle_position)

        top = 0
        bottom = self.overlay_height
        glow = QLinearGradient(0, top, 0, bottom)
        glow.setColorAt(0.0, QColor(150, 110, 210, 0))
        glow.setColorAt(0.6, QColor(240, 130, 180, int(45 * strength)))
        glow.setColorAt(1.0, QColor(255, 170, 130, int(90 * strength)))
        painter.fillRect(QRectF(0, top, self.logical_width, bottom), glow)

    def paint_stationmaster(self, painter: QPainter):
        """Walk a stationmaster in from the left to inspect the lamp."""
        if not hasattr(self, "master_state"):
            self.master_state, self.master_x = "away", -20.0
            self.master_step = 0.0
            self.master_timer = round(5 * 1000 / TIMER_INTERVAL)
        stop_x = self.logical_width * 0.09 - 16
        if not self.paused:
            if self.master_state == "away":
                self.master_timer -= 1
                if self.master_timer <= 0:
                    self.master_state, self.master_x = "coming", -20.0
            elif self.master_state == "checking":
                self.master_timer -= 1
                if self.master_timer <= 0:
                    self.master_state = "leaving"
            else:
                self.master_x += 0.6
                self.master_step += 0.13
                if self.master_state == "coming" and self.master_x >= stop_x:
                    self.master_state = "checking"
                    self.master_timer = round(5 * 1000 / TIMER_INTERVAL)
                elif self.master_x > self.logical_width + 20:
                    self.master_state = "away"
                    self.master_timer = round(random.uniform(180, 240) * 1000 / TIMER_INTERVAL)
        if self.master_state == "away":
            return
        checking = self.master_state == "checking"
        swing = 0 if checking else math.sin(self.master_step)
        bob = 0 if checking else abs(math.cos(self.master_step)) * 1.2
        painter.save()
        painter.translate(self.master_x, self.taskbar_top - 7 - bob)
        painter.scale(0.45, 0.45)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(60, 80, 120, 70))
        painter.drawEllipse(QPointF(0, 1), 13, 2)
        for side, colour in ((-1, QColor(30, 32, 44)), (1, QColor(52, 56, 74))):
            foot = side * swing * 6 + side * 2.8
            painter.setPen(QPen(colour, 4.2))
            painter.drawLine(QPointF(side * 2.5, -15), QPointF(foot, -4))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(22, 18, 16))
            painter.drawRoundedRect(QRectF(foot - 3, -5, 8, 5), 1, 1)
        painter.setBrush(QColor(38, 62, 118))
        painter.drawPolygon(QPolygonF([QPointF(-6, -34), QPointF(6, -34), QPointF(9, -11), QPointF(-10, -11)]))
        painter.setPen(QPen(QColor(24, 20, 20), 2.4))
        painter.drawLine(QPointF(-8, -18), QPointF(9, -18))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(240, 196, 80))
        painter.drawRect(QRectF(1, -20, 4, 4))
        painter.setBrush(QColor(236, 190, 155))
        painter.drawEllipse(QPointF(0, -41.5), 5.8, 6.2)
        painter.setBrush(QColor(176, 42, 50))
        painter.drawPolygon(QPolygonF([QPointF(-7, -46), QPointF(-4, -52), QPointF(5, -52), QPointF(7, -46)]))
        painter.setPen(QPen(QColor(30, 26, 30), 2.2))
        painter.drawLine(QPointF(-6, -46), QPointF(6, -46))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(35, 25, 22))
        painter.drawEllipse(QPointF(3, -42.5), 0.9, 0.9)
        painter.setBrush(QColor(225, 222, 216))
        painter.drawEllipse(QPointF(4, -39), 2.8, 1.2)
        hand_x, hand_y = 13 + swing * 1.5, -23
        painter.setPen(QPen(QColor(38, 62, 118), 4.4))
        painter.drawLine(QPointF(3, -30), QPointF(hand_x, hand_y))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(255, 196, 90, 45))
        painter.drawEllipse(QPointF(hand_x, hand_y + 7), 12, 12)
        painter.setBrush(QColor(255, 224, 130))
        painter.drawRoundedRect(QRectF(hand_x - 3, hand_y + 4, 6, 7), 1, 1)
        painter.setBrush(QColor(255, 250, 215))
        painter.drawEllipse(QPointF(hand_x, hand_y + 7), 1.2, 2.2)
        painter.restore()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        self.paint_dusk_glow(painter)
        self.paint_shooting_star(painter)
        self.paint_owl(painter)
        self.paint_squirrel(painter)
        self.paint_sky_lantern(painter)
        self.paint_meteor_shower(painter)
        self.paint_birds(painter)
        self.paint_lamp_halo(painter)
        self.paint_lamp(painter)
        self.paint_snow_cap(painter)
        self.paint_snow_clumps(painter)
        for puff in self.smoke:
            fade = max(0.0, min(1.0, puff["life"] / puff["max_life"]))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(105, 110, 116, int(88 * fade)))
            painter.drawEllipse(QPointF(puff["x"], puff["y"]), puff["r"] * 1.25, puff["r"])
        painter.setPen(Qt.PenStyle.NoPen)
        for puff in self.spray:
            fade = max(0.0, min(1.0, puff["life"] / puff["max_life"]))
            painter.setBrush(QColor(238, 246, 255, int(puff["alpha"] * fade)))
            painter.drawEllipse(QPointF(puff["x"], puff["y"]), puff["r"], puff["r"])
        if self.wait_frames == 0:
            part_x = self.x
            for part, (left, _, right, _) in zip(self.train_parts, self.train_part_bounds):
                painter.drawPixmap(int(part_x - left), self.train_y, part)
                part_x += right - left + self.train_coupling_gap
        self.paint_stationmaster(painter)
        painter.setPen(Qt.PenStyle.NoPen)
        for flake in self.flakes:
            painter.setBrush(QColor(250, 252, 255, flake["alpha"]))
            painter.drawEllipse(QPointF(flake["x"], flake["y"]), flake["radius"], flake["radius"])
        painter.save()
        painter.translate(0, self.snow_offset)
        self.paint_snowbank(painter)
        painter.restore()
        self.paint_lamp_pool(painter)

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
        taskbar_hwnd, rect, scale = get_taskbar()
        overlay = WinterExpress(taskbar_hwnd, rect, scale)
    except Exception as error:
        QMessageBox.critical(None, "Diesel Winter Express", str(error))
        return 1
    tray = QSystemTrayIcon(make_icon(), app)
    tray.setToolTip("Taskbar Snow")
    menu = QMenu()
    pause_action = QAction("Pause snowfall", menu)
    exit_action = QAction("Exit", menu)

    def toggle_pause():
        overlay.paused = not overlay.paused
        pause_action.setText("Resume snowfall" if overlay.paused else "Pause snowfall")
    pause_action.triggered.connect(toggle_pause)
    exit_action.triggered.connect(app.quit)
    menu.addAction(pause_action)
    menu.addSeparator()
    menu.addAction(exit_action)
    tray.setContextMenu(menu)
    tray.show()
    return app.exec()

if __name__ == "__main__":
    raise SystemExit(main())
