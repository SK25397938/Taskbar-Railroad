# Taskbar Railroad 🚂❄️

A lightweight Windows desktop overlay that brings railway winter scenery to your taskbar. Watch locomotives travel across the bottom of your screen while snow falls around them.

## Locomotives

Taskbar Railroad currently features five locomotives:

### CSX 7317
![CSX 7317](assets/csx_7317.png)

### Southern Pacific 8489
![Southern Pacific 8489](assets/southern_pacific_8489.png)

### Orange 3389
![Orange 3389](assets/orange_3389.png)

### Union Pacific ES44AC 2679
![Union Pacific ES44AC 2679](assets/up_es44ac_2679.png)

### Union Pacific DDA40X 6936
![Union Pacific DDA40X 6936](assets/up_dda40x_6936.png)

All locomotive images are loaded directly from the repository's `assets/` directory.

## Features

- Transparent, always-on-top Windows overlay positioned above the taskbar.
- Animated locomotives travelling across the screen.
- Falling snow and a foreground snowbank.
- Smoke particles trailing behind locomotives.
- Random locomotive selection without immediately repeating the previous locomotive.
- System-tray controls for pausing, resuming and exiting.
- Combined train and snowfall in a single overlay.

## Requirements

- Windows 10 or Windows 11.
- Python and the dependencies listed in `requirements.txt` when running from source.

## Run from source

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

## Project structure

```text
Taskbar-Railroad/
├── assets/
│   ├── csx_7317.png
│   ├── southern_pacific_8489.png
│   ├── orange_3389.png
│   ├── up_es44ac_2679.png
│   └── up_dda40x_6936.png
├── main.py
├── snow.py
├── build_assets.py
├── ASSETS.txt
├── requirements.txt
└── README.md
```

## Controls

Use the application's system-tray icon to pause or resume the animation and exit the application.

## Notes

- `main.py` is the combined application entry point.
- `snow.py` is retained as a standalone snowfall backup. Do not launch it alongside `main.py`, as this can create duplicate snowfall overlays.
- The launcher may need configuration for different Python installations.
- A packaged Windows build is recommended for users who do not have Python installed.

## License

Add a `LICENSE` file before redistributing this project. Ensure you have permission to redistribute all locomotive images and other third-party assets included in the repository.