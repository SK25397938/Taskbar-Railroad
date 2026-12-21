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
- **Railway lamp:** A small warm-yellow lamp with a soft bulb glow stands beside the track.
- **Night birds:** White flocks of 2–5 animated birds cross the upper screen, with a 40–50 second pause between flocks.
- **Smoke particles:** Independent smoke emitters for locomotive sections.
- **Smart rotation:** Random train selection without immediately repeating the previous formation.
- **Complete formations:** Passenger and freight cars travel together in their original sequence.
- **Special appearances:** Rare complete train formations.
- **System-tray controls:** Pause, resume or exit.
- **Single combined overlay:** Train and snowfall share one window and timer.

## Effects and characters

![Animated rail guard](assets/rail_guard.svg)

The rail guard appears occasionally, walks in from the left, pauses beside the railway lamp, and continues across the screen carrying a lantern. He returns after a randomized 3–4 minute interval.

The overlay also includes falling snow, smoke, snow gusts, shooting stars, rare meteor showers, sky lanterns, a simulated 30-minute dusk glow, and snow accumulating on the lamp.

## The Locomotives

| Locomotive | Preview | Asset | the chnages 
|---|---|---|
| **CSX 7317** | ![CSX 7317](assets/csx_7317.png) | `csx_7317.png` |
| **Union Pacific BIG BOY** | ![UP BIG BOY](assets/bigboy.png) | `bigboy.png` |
| **Union Pacific ES44AC 2679** | ![UP ES44AC](assets/up_es44ac_2679.png) | `up_es44ac_2679.png` |
| **Union Pacific DDA40X 6936** | ![UP DDA40X](assets/up_dda40x_6936.png) | `up_dda40x_6936.png` |
| **EMD SD40-2** | ![SD40-2](assets/Autorack/25.png) | `Autorack/25.png` |
| **GE ET44AH** | ![ET44AH](assets/Coal%20Hopper/2.png) | `Coal Hopper/2.png` |
| **GE AC4400CW** | ![AC4400CW](assets/Autorack/1.png) | `Autorack/1.png` |
| **GE ES44AC** | ![GE ES44AC](assets/Union%20Pacific%20Boxcar/1.png) | `Union Pacific Boxcar/1.png` |
| **GE ET44AH** | ![GE ET44AH](assets/Union%20Pacific%20Boxcar/2.png) | `Union Pacific Boxcar/2.png` |
| **EMD SD70ACe** | ![SD70ACe](assets/Double-stack%20Well%20Car/1.png) | `Double-stack Well Car/1.png` |
| **GE C44ACCTE** | ![C44ACCTE](assets/Double-stack%20Well%20Car/3.png) | `Double-stack Well Car/3.png` |
| **GE ES44AC(USA)** | ![ES44AC](assets/Mix/1.png) | `Mix/1.png` 
| **GE C44-9W (Dash 9)** | ![C44-9W (Dash 9)](assets/Hopper/1.png) | `Hopper/1.png`
| **GE C40-8W** | ![C40-8W](assets/SCB/1.png) | `SCB/1.png`  
| **EMD SD75M** | ![SD75M](assets/SF%20COAL/1.png) | `SF COAL/1.png` 

The locomotive assets are also used as components of their respective complete freight formations.

## Passenger Train Formations

### 🚂 Union Pacific No. 988 — Complete Passenger Consist

A rare appearance featuring the complete Union Pacific No. 988 passenger train formation.

The entire formation appears together as one continuous train rather than spawning individual coaches.

| Order | Preview | Asset |
|---|---|---|
| 1 | ![UP 988 Part 1](assets/up_988_consist/1.png) | `1.png` |
| 2 | ![UP 988 Part 2](assets/up_988_consist/2.png) | `2.png` |
| 3 | ![UP 988 Part 3](assets/up_988_consist/3.png) | `3.png` |
| 4 | ![UP 988 Part 4](assets/up_988_consist/4.png) | `4.png` |
| 5 | ![UP 988 Part 5](assets/up_988_consist/5.png) | `5.png` |
| 6 | ![UP 988 Part 6](assets/up_988_consist/6.png) | `6.png` |
| 7 | ![UP 988 Part 7](assets/up_988_consist/7.png) | `7.png` |

**Appearance rules:**

- Approximately 9.0% chance whenever a new train is selected.
- All seven components appear together.
- Original sequence is preserved.
- Individual coaches never spawn separately.
- The complete formation moves as one train.

### 🚆 Amtrak — Locomotive 162 Passenger Consist

An Amtrak passenger formation featuring two locomotive units and four passenger coaches.

**Locomotives**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak locomotive 1](assets/amtrak_146_831_consist/1.png) | `1.png` |
| 2 | ![Amtrak locomotive 2](assets/amtrak_146_831_consist/2.png) | `2.png` |

**Passenger coaches**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amtrak coach 1](assets/amtrak_146_831_consist/3.png) | `3.png` |
| 2 | ![Amtrak coach 2](assets/amtrak_146_831_consist/4.png) | `4.png` |
| 3 | ![Amtrak coach 3](assets/amtrak_146_831_consist/5.png) | `5.png` |
| 4 | ![Amtrak coach 4](assets/amtrak_146_831_consist/6.png) | `6.png` |

### 🚆 Amtrak Phase V — P42DC No. 24

A second Amtrak formation featuring two locomotive units and four passenger coaches.

**Locomotives**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Phase V locomotive 1](assets/amtrak_phase_v_consist/1.png) | `1.png` |
| 2 | ![Phase V locomotive 2](assets/amtrak_phase_v_consist/2.png) | `2.png` |

**Passenger coaches**

| Order | Preview | Asset |
|---|---|---|
| 1 | ![Amfleet coach 1](assets/amtrak_phase_v_consist/3.png) | `3.png` |
| 2 | ![Amfleet coach 2](assets/amtrak_phase_v_consist/4.png) | `4.png` |
| 3 | ![Amfleet coach 3](assets/amtrak_phase_v_consist/5.png) | `5.png` |
| 4 | ![Amfleet coach 4](assets/amtrak_phase_v_consist/6.png) | `6.png` |

Both Amtrak formations participate in regular train rotation.

## Freight Train Formations

### 🚛 CSX Freight Formations

Three complete CSX freight formations are included.

| Formation | Locomotives | Freight cars |
|---|---:|---:|
| Coal Hopper | 2 | 20 |
| Centerbeam Flatcar and CSX Boxcar | 3 | 30 |
| Autorack | 6 | 41 |

#### 1. Coal Hopper

**Locomotives:** `1.png`, `2.png`

**Freight cars:** 20

| Preview | Asset |
|---|---|
| ![Coal Hopper locomotive 1](assets/Coal%20Hopper/1.png) | `1.png` |
| ![Coal Hopper locomotive 2](assets/Coal%20Hopper/2.png) | `2.png` |

#### 2. Centerbeam Flatcar and CSX Boxcar

**Locomotives:** `1.png`, `2.png`, `3.png`

**Freight cars:** 30

| Preview | Asset |
|---|---|
| ![Centerbeam locomotive 1](assets/Centerbeam%20Flatcar%20and%20CSX%20Boxcar/1.png) | `1.png` |
| ![Centerbeam locomotive 2](assets/Centerbeam%20Flatcar%20and%20CSX%20Boxcar/2.png) | `2.png` |
| ![Centerbeam locomotive 3](assets/Centerbeam%20Flatcar%20and%20CSX%20Boxcar/3.png) | `3.png` |

#### 3. CSX Autorack

**Locomotives:** `1.png`, `2.png`, `3.png`, `4.png`, `25.png`, `26.png`

**Freight cars:** 41

| Preview | Asset |
|---|---|
| ![Autorack locomotive 1](assets/Autorack/1.png) | `1.png` |
| ![Autorack locomotive 2](assets/Autorack/2.png) | `2.png` |
| ![Autorack locomotive 3](assets/Autorack/3.png) | `3.png` |
| ![Autorack locomotive 4](assets/Autorack/4.png) | `4.png` |
| ![Autorack locomotive 5](assets/Autorack/25.png) | `25.png` |
| ![Autorack locomotive 6](assets/Autorack/26.png) | `26.png` |

The Autorack is a rare formation with an approximately 3.5% selection chance.

### 🚛 Union Pacific Freight Formations

Three complete Union Pacific freight formations participate in regular rotation.

#### 1. Union Pacific Autorack

A vehicle-carrying freight formation.

- Folder: `UP autotrack/`
- Locomotive: `1.png`
- Freight cars: `2.png`–`21.png`
- Total: 1 locomotive and 20 freight cars.

**Preview**

![UP Autorack locomotive](assets/UP%20autotrack/1.png)

#### 2. Union Pacific Boxcar

A traditional freight formation featuring Union Pacific locomotives and boxcars.

**Locomotives**

| Preview | Locomotive | Asset |
|---|---|---|
| ![UP ES44AC](assets/Union%20Pacific%20Boxcar/1.png) | GE ES44AC | `1.png` |
| ![UP ET44AH](assets/Union%20Pacific%20Boxcar/2.png) | GE ET44AH | `2.png` |

- Freight cars: `3.png`–`32.png`
- Total: 2 locomotives and 30 freight cars.

#### 3. Union Pacific Double-stack Well Car

An intermodal freight formation carrying stacked shipping containers.

**Locomotives**

| Preview | Locomotive | Asset |
|---|---|---|
| ![SD70ACe](assets/Double-stack%20Well%20Car/1.png) | EMD SD70ACe | `1.png` |
| ![UP locomotive 2](assets/Double-stack%20Well%20Car/2.png) | Additional locomotive | `2.png` |
| ![C44ACCTE](assets/Double-stack%20Well%20Car/3.png) | GE C44ACCTE | `3.png` |

- Freight cars: `4.png`–`33.png`
- Total: 3 locomotives and 30 freight cars.

**UP freight appearance rules:**

- All three formations participate in regular rotation.
- No rare appearance probability.
- Locomotives are placed at the front.
- Freight cars follow in ascending numeric order.
- Each formation loads exclusively from its own asset folder.
- Complete formations move together as one train.

## Special Train Appearances

The following formations have independent rare selection probabilities:

| Formation | Selection chance |
|---|---:|
| Union Pacific No. 988 | 3.5% |
| CSX Autorack | 3.5% |

All other passenger and freight formations participate in regular rotation.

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

Union Pacific Big Boy No. 4014 is generated from `assets/Big Boy/bigboy_v8.py` and appears in the regular locomotive rotation as `assets/bigboy.png`.

The Union Pacific No. 988 passenger formation and CSX Autorack formation have independent rare selection chances of approximately 3.5% each.

## Project Structure

```text
Taskbar-Railroad/
├── assets/
│   ├── csx_7317.png
│   ├── up_es44ac_2679.png
│   ├── up_dda40x_6936.png
│   ├── Big Boy/
│   │   └── bigboy_v8.py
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
| Images don't appear on GitHub | Check filenames, capitalization and image paths against the repository |

## Roadmap

- [ ] Packaged Windows `.exe` build for users without Python.
- [ ] Configurable speed, snow density and train frequency.
- [ ] Multi-monitor support.
- [ ] Optional start-with-Windows toggle.
- [ ] Additional locomotives and passenger train formations.

## License

No license has been added yet. Add a `LICENSE` file before redistributing this project, and confirm you have permission to redistribute every locomotive image and third-party asset. See `ASSETS.txt` for asset details.
