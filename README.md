 <div align="center">

# 🚂 Taskbar Railroad

**A lightweight Windows overlay that turns your taskbar into a snowy railway scene.**

Locomotives roll across the bottom of your screen while snow falls and smoke trails behind them.

![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-yellow)
![Status](https://img.shields.io/badge/status-active-brightgreen)

</div>

---

## Table of Contents

- [Features](#features)
- [The Locomotives](#the-locomotives)
- [Special Train Appearances](#special-train-appearances)
- [Getting Started](#getting-started)
- [Controls](#controls)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [License](#license)

---

## Features

- **Transparent overlay:** Always-on-top, click-through window positioned just above the taskbar.
- **Animated trains:** Locomotives travel across the screen.
- **Winter atmosphere:** Falling snow and a foreground snowbank.
- **Smoke particles:** Trails drift behind locomotives.
- **Smart rotation:** Random train selection without immediately repeating the previous train.
- **Special appearances:** Complete passenger train formations.
- **System-tray controls:** Pause, resume or exit.
- **Single combined overlay:** Train and snowfall share one window and timer.

## The Locomotives

| Locomotive | Preview | Asset |
|---|---|---|
| **CSX 7317** | <img src="assets/csx_7317.png" width="350"> | `csx_7317.png` |
| **Union Pacific ES44AC 2679** | <img src="assets/up_es44ac_2679.png" width="350"> | `up_es44ac_2679.png` |
| **Union Pacific DDA40X 6936** | <img src="assets/up_dda40x_6936.png" width="350"> | `up_dda40x_6936.png` |
| **EMD SD40-2** | <img src="assets/Autorack/25.png" width="350"> | `Autorack/25.png` |
| **GE ET44AH** | <img src="assets/Coal Hopper/2.png" width="350"> | `Coal Hopper/2.png` |
| **GE AC4400CW** | <img src="assets/Autorack/1.png" width="350"> | `Autorack/1.png` |

## Special Train Appearances

### 🚂 Union Pacific No. 988 — Complete Passenger Consist

A rare appearance featuring the complete Union Pacific No. 988 passenger train formation.

The entire formation appears together as one continuous train rather than spawning individual coaches.

**Complete six-part formation:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![UP 988 Part 1](assets/up_988_consist/1.png) | `1.png` |
| 2 | ![UP 988 Part 2](assets/up_988_consist/2.png) | `2.png` |
| 3 | ![UP 988 Part 3](assets/up_988_consist/3.png) | `3.png` |
| 4 | ![UP 988 Part 4](assets/up_988_consist/4.png) | `4.png` |
| 5 | ![UP 988 Part 5](assets/up_988_consist/5.png) | `5.png` |
| 6 | ![UP 988 Part 6](assets/up_988_consist/6.png) | `6.png` |

**Appearance rules:**

- Approximately 3.5% chance whenever a new train is selected.
- All six components appear together.
- Original sequence is preserved.
- Individual coaches never spawn separately.
- The complete formation moves as one train.

### 🚆 Amtrak — Locomotive 162 Passenger Consist

An Amtrak passenger formation featuring locomotive 162 and its associated passenger coaches.

**Locomotive units:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak locomotive 1](assets/amtrak_146_831_consist/1.png) | `1.png` |
| 2 | ![Amtrak locomotive 2](assets/amtrak_146_831_consist/2.png) | `2.png` |

**Passenger coaches:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak passenger coach 1](assets/amtrak_146_831_consist/3.png) | `3.png` |
| 2 | ![Amtrak passenger coach 2](assets/amtrak_146_831_consist/4.png) | `4.png` |
| 3 | ![Amtrak passenger coach 3](assets/amtrak_146_831_consist/5.png) | `5.png` |
| 4 | ![Amtrak passenger coach 4](assets/amtrak_146_831_consist/6.png) | `6.png` |

### 🚆 Amtrak Phase V — P42DC No. 24

A second Amtrak formation featuring the P42DC No. 24 in Phase V livery.

**Locomotive units:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak Phase V locomotive 1](assets/amtrak_phase_v_consist/1.png) | `1.png` |
| 2 | ![Amtrak Phase V locomotive 2](assets/amtrak_phase_v_consist/2.png) | `2.png` |

**Passenger coaches:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amfleet passenger coach 1](assets/amtrak_phase_v_consist/3.png) | `3.png` |
| 2 | ![Amfleet passenger coach 2](assets/amtrak_phase_v_consist/4.png) | `4.png` |
| 3 | ![Amfleet passenger coach 3](assets/amtrak_phase_v_consist/5.png) | `5.png` |
| 4 | ![Amfleet passenger coach 4](assets/amtrak_phase_v_consist/6.png) | `6.png` |

Both Amtrak formations are included in the regular train rotation and are not rare appearances.

## Getting Started

### Requirements

- Windows 10 or Windows 11.
- Python 3.10 or newer when running from source.
- Dependencies listed in `requirements.txt`.

### Run from source

1. Clone the repository:

   ```powershell
   git clone https://github.com/SK25397938/Taskbar-Railroad.git
   cd Taskbar-Railroad
   ```

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Start the application:

   ```powershell
   python main.py
   ```

## Controls

Everything is handled from the system-tray icon.

| Action | How |
|---|---|
| Pause / Resume | Right-click the tray icon and choose Pause or Resume |
| Exit | Right-click the tray icon and choose Exit |

## How It Works

`main.py` creates a single transparent, borderless Windows overlay positioned above the taskbar.

The animation combines locomotive movement, smoke particles, falling snow and a foreground snowbank. The train moves behind the snowbank while snowflakes can overlap the locomotive.

When a train leaves the screen, another is selected randomly, avoiding immediate repetition.

The standard locomotives and both Amtrak formations participate in the regular rotation. The Union Pacific No. 988 formation remains a rare six-part appearance with an approximately 3.5% selection chance.

## Project Structure

```text
Taskbar-Railroad/
├── assets/
│   ├── csx_7317.png
│   ├── up_es44ac_2679.png
│   ├── up_dda40x_6936.png
│   ├── up_988_consist/
│   │   ├── 1.png
│   │   ├── 2.png
│   │   ├── 3.png
│   │   ├── 4.png
│   │   ├── 5.png
│   │   └── 6.png
│   ├── amtrak_146_831_consist/
│   │   ├── 1.png
│   │   ├── 2.png
│   │   ├── 3.png
│   │   ├── 4.png
│   │   ├── 5.png
│   │   ├── 6.png
│   │   └── ASSET_NOTES.md
│   └── amtrak_phase_v_consist/
│       ├── 1.png
│       ├── 2.png
│       ├── 3.png
│       ├── 4.png
│       ├── 5.png
│       ├── 6.png
│       └── ASSET_NOTES.md
├── main.py
├── snow.py
├── build_assets.py
├── ASSETS.txt
├── requirements.txt
└── README.md
```

**Important:** `snow.py` is retained as a standalone snowfall backup. Do not run it alongside `main.py`, or duplicate snowfall overlays may appear.

## Troubleshooting

| Problem | Fix |
|---|---|
| Overlay doesn't appear | Confirm dependencies are installed |
| Double snowfall | Make sure `snow.py` isn't running separately |
| Train sits at the wrong height | Check display scaling and taskbar position |
| `python` not found | Try `py main.py` |
| Images don't appear on GitHub | Check that filenames and capitalization match the repository |

## Roadmap

- [ ] Packaged Windows `.exe` build for users without Python.
- [ ] Configurable speed, snow density and train frequency.
- [ ] Multi-monitor support.
- [ ] Optional start-with-Windows toggle.
- [ ] Additional locomotives and passenger train formations.

## License

No license has been added yet. Add a `LICENSE` file before redistributing this project, and confirm you have permission to redistribute every locomotive image and third-party asset. See `ASSETS.txt` for asset details.