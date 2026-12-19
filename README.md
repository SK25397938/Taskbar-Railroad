# Taskbar Railroad 🚂❄️

A lightweight Windows desktop overlay that brings a little railway winter scenery to your taskbar. Watch locomotives travel across the bottom of your screen while snow falls around them.

## Screenshots

### Orange locomotive
![Orange locomotive travelling through the snowfall](screenshots/locomotive-orange.webp)

### Locomotive with American flag
![Locomotive with American flag travelling through the snowfall](screenshots/locomotive-american-flag.webp)

### Union Pacific locomotive
![Union Pacific locomotive travelling through the snowfall](screenshots/union-pacific.webp)

## Features

- Transparent, always-on-top Windows overlay positioned above the taskbar.
- Animated locomotives travelling across the screen.
- Falling snow and a foreground snowbank.
- Smoke particles trailing behind the locomotive.
- Random locomotive selection without immediately repeating the previous locomotive.
- System-tray controls for pausing/resuming and exiting the overlay.
- A single combined overlay for the train and snowfall.

## Requirements

- Windows 10 or Windows 11.
- Python and the dependencies listed in `requirements.txt` when running from source.

## Run from source

1. Clone this repository:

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

   You can also use `launch_diesel.vbs` if it is configured for your local Python environment.

## Project structure

```text
Taskbar-Railroad/
├── assets/                 # Locomotive image assets
├── main.py                 # Combined train and snowfall application
├── snow.py                 # Standalone snowfall backup
├── build_assets.py         # Asset preparation utility
├── ASSETS.txt              # Asset notes
├── requirements.txt        # Python dependencies
└── README.md
```

## Controls

Use the application's system-tray icon to pause/resume the animation or exit the application.

## Notes

- `main.py` is the combined application entry point.
- `snow.py` is retained as a separate backup and should not be launched alongside `main.py`, otherwise a second snowfall overlay may appear.
- The VBS launcher may need to be adjusted for a different computer. For portable distribution, use a packaged Windows build rather than relying on a developer-specific Python or virtual-environment path.

## License

Add a `LICENSE` file before redistributing this project. Make sure you have permission to redistribute all locomotive images and other third-party assets included in the repository.
