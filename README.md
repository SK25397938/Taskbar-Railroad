 <div align="center">

# 🚂 Taskbar Railroad

**A lightweight Windows overlay that turns your taskbar into a snowy railway scene.**

Locomotives and complete passenger and freight trains roll across the bottom of your screen while snow falls and smoke trails behind locomotives.

![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-yellow)
![Status](https://img.shields.io/badge/status-active-brightgreen)

</div>

---

## Table of Contents

- [Features](#features)
- [The Locomotives](#the-locomotives)
- [Passenger Train Formations](#passenger-train-formations)
- [Freight Train Formations](#freight-train-formations)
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
- **Animated trains:** Locomotives and complete train formations travel across the screen.
- **Winter atmosphere:** Falling snow and a foreground snowbank.
- **Smoke particles:** Independent smoke emitters for locomotive sections.
- **Smart rotation:** Random train selection without immediately repeating the previous formation.
- **Complete formations:** Passenger and freight cars travel together in their original sequence.
- **Special appearances:** Rare complete passenger train formations.
- **System-tray controls:** Pause, resume or exit.
- **Single combined overlay:** Train and snowfall share one window and timer.

## The Locomotives

| Locomotive | Asset |
|---|---|
| **CSX 7317** | `csx_7317.png` |
| **Union Pacific ES44AC 2679** | `up_es44ac_2679.png` |
| **Union Pacific DDA40X 6936** | `up_dda40x_6936.png` |
| **EMD SD40-2** | `Autorack/25.png` |
| **GE ET44AH** | `Coal Hopper/2.png` |
| **GE AC4400CW** | `Autorack/1.png` |
| **GE ES44AC** | `Union Pacific Boxcar/1.png` |
| **GE ET44AH** | `Union Pacific Boxcar/2.png` |
| **EMD SD70ACe** | `Double-stack Well Car/1.png` |
| **GE C44ACCTE** | `Double-stack Well Car/3.png` |

The locomotive assets are also used as components of their respective complete freight formations.

## Passenger Train Formations

### 🚂 Union Pacific No. 988 — Complete Passenger Consist

A rare appearance featuring the complete Union Pacific No. 988 passenger train formation.

The entire formation appears together as one continuous train rather than spawning individual coaches.

**Complete six-part formation:**

| Order | Asset |
|---|---|
| 1 | `up_988_consist/1.png` |
| 2 | `up_988_consist/2.png` |
| 3 | `up_988_consist/3.png` |
| 4 | `up_988_consist/4.png` |
| 5 | `up_988_consist/5.png` |
| 6 | `up_988_consist/6.png` |

**Appearance rules:**

- Approximately 3.5% chance whenever a new train is selected.
- All six components appear together.
- Original sequence is preserved.
- Individual coaches never spawn separately.
- The complete formation moves as one train.

### 🚆 Amtrak — Locomotive 162 Passenger Consist

An Amtrak passenger formation featuring two locomotive units and four passenger coaches.

**Assets:**

- Locomotives: `amtrak_146_831_consist/1.png`, `2.png`
- Passenger coaches: `amtrak_146_831_consist/3.png` through `6.png`

### 🚆 Amtrak Phase V — P42DC No. 24

A second Amtrak formation featuring two locomotive units and four passenger coaches.

**Assets:**

- Locomotives: `amtrak_phase_v_consist/1.png`, `2.png`
- Passenger coaches: `amtrak_phase_v_consist/3.png` through `6.png`

Both Amtrak formations participate in the regular train rotation.

## Freight Train Formations

### 🚛 CSX Freight Formations

Three complete CSX freight formations are included.

| Formation | Locomotives | Freight cars |
|---|---:|---:|
| Coal Hopper | 2 | 20 |
| Centerbeam Flatcar and CSX Boxcar | 3 | 30 |
| Autorack | 6 | 51 |

**Coal Hopper**
- Folder: `Coal Hopper/`
- Locomotives: `1.png`, `2.png`
- Remaining images: 20 freight cars.

**Centerbeam Flatcar and CSX Boxcar**
- Folder: `Centerbeam Flatcar and CSX Boxcar/`
- Locomotives: `1.png`, `2.png`, `3.png`
- Remaining images: 30 freight cars.

**Autorack**
- Folder: `Autorack/`
- Locomotives: `1.png`, `2.png`, `3.png`, `4.png`, `25.png`, `26.png`
- Freight cars: All other numbered images.
- Total: 57 images, comprising 6 locomotives and 51 freight cars.

The Autorack formation is a rare appearance with an approximately 3.5% selection chance.

### 🚛 Union Pacific Freight Formations

Three additional complete Union Pacific freight formations have been added to the regular rotation.

#### 1. Union Pacific Autorack

A vehicle-carrying freight formation.

- Folder: `UP autotrack/`
- Locomotive: `1.png`
- Freight cars: `2.png`–`21.png`
- Total: 1 locomotive and 20 freight cars.

#### 2. Union Pacific Boxcar

A traditional freight formation featuring Union Pacific locomotives and boxcars.

**Locomotives:**

| Asset | Locomotive |
|---|---|
| `1.png` | GE ES44AC |
| `2.png` | GE ET44AH |

- Folder: `Union Pacific Boxcar/`
- Freight cars: `3.png`–`32.png`
- Total: 2 locomotives and 30 freight cars.

#### 3. Union Pacific Double-stack Well Car

An intermodal freight formation carrying stacked shipping containers.

**Locomotives:**

| Asset | Locomotive |
|---|---|
| `1.png` | EMD SD70ACe |
| `2.png` | Additional locomotive |
| `3.png` | GE C44ACCTE |

- Folder: `Double-stack Well Car/`
- Freight cars: `4.png`–`33.png`
- Total: 3 locomotives and 30 freight cars.

**UP freight appearance rules:**

- All three formations participate in regular rotation.
- No rare appearance probability.
- Locomotives are placed at the front.
- Freight cars follow in ascending numeric order.
- Each formation loads exclusively from its own asset folder.
- Complete formations move together as one train.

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

The animation combines train movement, smoke particles, falling snow and a foreground snowbank. Trains move behind the snowbank while snowflakes can overlap the locomotives.

When a train leaves the screen, another formation is selected randomly, avoiding immediate repetition whenever alternatives are available.

Standard locomotives, Amtrak passenger trains, CSX freight formations and Union Pacific freight formations participate in regular rotation.

The Union Pacific No. 988 passenger formation and CSX Autorack formation have independent rare selection chances of approximately 3.5% each.

## Project Structure

```text
Taskbar-Railroad/
├── assets/
│   ├── csx_7317.png
│   ├── up_es44ac_2679.png
│   ├── up_dda40x_6936.png
│   ├── up_988_consist/
│   ├── amtrak_146_831_consist/
│   ├── amtrak_phase_v_consist/
│   ├── Coal Hopper/
│   ├── Centerbeam Flatcar and CSX Boxcar/
│   ├── Autorack/
│   ├── UP autotrack/
│   ├── Union Pacific Boxcar/
│   └── Double-stack Well Car/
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
| Images don't appear on GitHub | Check filenames and capitalization against the repository |

## Roadmap

- [ ] Packaged Windows `.exe` build for users without Python.
- [ ] Configurable speed, snow density and train frequency.
- [ ] Multi-monitor support.
- [ ] Optional start-with-Windows toggle.
- [ ] Additional locomotives and passenger train formations.

## License

No license has been added yet. Add a `LICENSE` file before redistributing this project, and confirm you have permission to redistribute every locomotive image and third-party asset. See `ASSETS.txt` for asset details.