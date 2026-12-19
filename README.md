<div align="center">

# 🚂 Taskbar Railroad

**A lightweight Windows overlay that turns your taskbar into a snowy railway scene.**

Locomotives roll across the bottom of your screen while snow falls and smoke trails behind them.

![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-yellow)
![Status](https://img.shields.io/badge/status-active-brightgreen)

<!-- Replace with a real screen capture: assets/demo.gif -->
![Taskbar Railroad demo](assets/demo.gif)

</div>

---

## Table of Contents

- [Features](#features)
- [The Locomotives](#the-locomotives)
- [Getting Started](#getting-started)
- [Controls](#controls)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [License](#license)

---

## Features

- **Transparent overlay**: always-on-top, click-through window positioned just above the taskbar.
- **Animated trains**: locomotives travel across the screen at a steady pace.
- **Winter atmosphere**: falling snow, plus a foreground snowbank that sits in front of the train.
- **Smoke particles**: trails drift behind each locomotive.
- **Smart rotation**: a random locomotive is picked each pass, never the same one twice in a row.
- **System-tray controls**: pause, resume or exit without hunting for a window.
- **Single combined overlay**: train and snowfall share one window, keeping resource use low.

## The Locomotives

| | Locomotive | Asset |
|---|---|---|
| <img src="assets/csx_7317.png" width="220" alt="CSX 7317"> | **CSX 7317** | `csx_7317.png` |
| <img src="assets/southern_pacific_8489.png" width="220" alt="Southern Pacific 8489"> | **Southern Pacific 8489** | `southern_pacific_8489.png` |
| <img src="assets/orange_3389.png" width="220" alt="Orange 3389"> | **Orange 3389** | `orange_3389.png` |
| <img src="assets/up_es44ac_2679.png" width="220" alt="Union Pacific ES44AC 2679"> | **Union Pacific ES44AC 2679** | `up_es44ac_2679.png` |
| <img src="assets/up_dda40x_6936.png" width="220" alt="Union Pacific DDA40X 6936"> | **Union Pacific DDA40X 6936** | `up_dda40x_6936.png` |

All images are loaded from the repository's `assets/` directory.

## Getting Started

### Requirements

- Windows 10 or Windows 11
- Python 3.10 or newer (when running from source)
- Dependencies listed in `requirements.txt`

### Run from source

```powershell
# 1. Clone the repository
git clone https://github.com/SK25397938/Taskbar-Railroad.git
cd Taskbar-Railroad

# 2. Create and activate a virtual environment
py -m venv .venv
.venv\Scripts\activate

# 3. Install dependencies
python -m pip install -r requirements.txt

# 4. Start the application
python main.py
```

> **Tip:** If PowerShell blocks activation, run
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once and try again.

## Controls

Everything is handled from the **system-tray icon**:

| Action | How |
|---|---|
| Pause / Resume | Right-click the tray icon and choose **Pause** or **Resume** |
| Exit | Right-click the tray icon and choose **Exit** |

## How It Works

`main.py` creates a single transparent, borderless, always-on-top window sized to sit above the taskbar. Each frame it draws the snow layer, the locomotive sprite, smoke particles and the foreground snowbank in order, so the train appears to move *behind* the snow. When a locomotive leaves the screen, the next one is chosen at random from the assets, excluding the one that just ran.

## Project Structure

```text
Taskbar-Railroad/
├── assets/
│   ├── csx_7317.png
│   ├── southern_pacific_8489.png
│   ├── orange_3389.png
│   ├── up_es44ac_2679.png
│   └── up_dda40x_6936.png
├── main.py            # Combined application entry point
├── snow.py            # Standalone snowfall backup
├── build_assets.py    # Asset preparation script
├── ASSETS.txt         # Asset notes and credits
├── requirements.txt
└── README.md
```

> **Important:** `snow.py` is kept as a standalone snowfall backup. Do not run it alongside `main.py`, or you will get duplicate snowfall overlays.

## Troubleshooting

| Problem | Fix |
|---|---|
| Overlay doesn't appear | Confirm the virtual environment is active and dependencies are installed |
| Double snowfall | Make sure `snow.py` isn't running in another process |
| Train sits at the wrong height | Check your display scaling and taskbar position (bottom taskbar expected) |
| `python` not found | Use `py main.py`, or point your launcher at your Python installation |

## Roadmap

- [ ] Packaged Windows `.exe` build for users without Python
- [ ] Configurable speed, snow density and train frequency
- [ ] Multi-monitor support
- [ ] Optional start-with-Windows toggle
- [ ] Additional locomotives and seasonal themes

## License

No license has been added yet. Add a `LICENSE` file before redistributing this project, and confirm you have permission to redistribute every locomotive image and third-party asset in the repository. See `ASSETS.txt` for asset details.