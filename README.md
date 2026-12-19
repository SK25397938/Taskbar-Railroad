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

An Amtrak passenger formation featuring locomotive 162 and its associated passenger cars.

**Locomotive units:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak locomotive unit 21725](assets/amtrak_146_831_consist/01_coach_21725.png) | `01_coach_21725.png` |
| 2 | ![Amtrak locomotive unit 21020](assets/amtrak_146_831_consist/02_amcoach_21020.png) | `02_amcoach_21020.png` |

**Passenger cars:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak passenger car 21020](assets/amtrak_146_831_consist/03_amcoach_21020_variant.png) | `03_amcoach_21020_variant.png` |
| 2 | ![Amtrak passenger car 21134](assets/amtrak_146_831_consist/04_amcoach_21134.png) | `04_amcoach_21134.png` |

**Additional locomotive views:**

<img src="assets/amtrak_146_831_consist/05_locomotive_162_side_a.png" width="700">

<img src="assets/amtrak_146_831_consist/06_locomotive_162_side_b.png" width="700">

### 🚆 Amtrak Phase V — P42DC No. 24

A second Amtrak formation featuring the P42DC No. 24 in Phase V livery.

**Locomotive units:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak locomotive unit 82766](assets/amtrak_phase_v_consist/01_amfleet_coach_82766.png) | `01_amfleet_coach_82766.png` |
| 2 | ![Amtrak locomotive unit 82707](assets/amtrak_phase_v_consist/02_amfleet_coach_82707.png) | `02_amfleet_coach_82707.png` |

**Passenger cars:**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amfleet passenger car 82707](assets/amtrak_phase_v_consist/03_amfleet_coach_82707_variant.png) | `03_amfleet_coach_82707_variant.png` |
| 2 | ![Amfleet passenger car 21254](assets/amtrak_phase_v_consist/04_amfleet_coach_21254.png) | `04_amfleet_coach_21254.png` |

**Additional locomotive views:**

<img src="assets/amtrak_phase_v_consist/05_amtrak_p42dc_24_side_a.png" width="700">

<img src="assets/amtrak_phase_v_consist/06_amtrak_p42dc_24_side_b.png" width="700">

The two Amtrak formations are documented as separate asset collections. Their images are not yet integrated into the runtime train rotation.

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

When a locomotive leaves the screen, another is selected randomly, avoiding immediate repetition.

The Union Pacific No. 988 formation is configured as a rare six-part appearance. The Amtrak formations are currently maintained as separate asset collections.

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
│   │   ├── 01_coach_21725.png
│   │   ├── 02_amcoach_21020.png
│   │   ├── 03_amcoach_21020_variant.png
│   │   ├── 04_amcoach_21134.png
│   │   ├── 05_locomotive_162_side_a.png
│   │   ├── 06_locomotive_162_side_b.png
│   │   └── ASSET_NOTES.md
│   └── amtrak_phase_v_consist/
│       ├── 01_amfleet_coach_82766.png
│       ├── 02_amfleet_coach_82707.png
│       ├── 03_amfleet_coach_82707_variant.png
│       ├── 04_amfleet_coach_21254.png
│       ├── 05_amtrak_p42dc_24_side_a.png
│       ├── 06_amtrak_p42dc_24_side_b.png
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

- [ ] Integrate Amtrak passenger formations into the train rotation.
- [ ] Packaged Windows `.exe` build for users without Python.
- [ ] Configurable speed, snow density and train frequency.
- [ ] Multi-monitor support.
- [ ] Optional start-with-Windows toggle.
- [ ] Additional locomotives and passenger train formations.

## License

No license has been added yet. Add a `LICENSE` file before redistributing this project, and confirm you have permission to redistribute every locomotive image and third-party asset. See `ASSETS.txt` for asset details.