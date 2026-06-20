# Kalemat Crash Solver | حلول كلمات كراش

A simple desktop viewer for **كلمات كراش** (*Kalemat Crash*), the popular Arabic word puzzle game. Browse solution images for all **864 levels** from one lightweight Python app.

## About

**كلمات كراش** is a word-finding game where players connect letters on a grid to form Arabic words. This project collects level-by-level solution screenshots so you can quickly look up any level without replaying or searching manually.

## Features

- **864 levels** — full coverage from level 1 to 864
- **Simple GUI** — enter a level number and view the solution instantly
- **Easy navigation** — jump to the next level, go back, or exit
- **Arabic-friendly UI** — dialog title and labels support the game name in Arabic

## Requirements

- Python 3.7+
- [EasyGUI](https://github.com/robertlugg/easygui) — dialog boxes and buttons
- [Pillow](https://python-pillow.org/) — image loading and display

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/spunkkk2/Kalemat_Crush_Game_Hack.git
   cd Kalemat_Crush_Game_Hack
   ```

2. Install dependencies:

   ```bash
   pip install easygui pillow
   ```

3. Place level solution images in the `kalemat_crash/` folder:

   ```
   kalemat_crash/
   ├── 1.jpg
   ├── 2.jpg
   ├── ...
   └── 864.jpg
   ```

   Each file should be named `{level_number}.jpg` (e.g. `42.jpg` for level 42).

## Usage

Run the solver:

```bash
python kalemat_crash_solver.py
```

1. Enter a level number (1–864).
2. View the solution image for that level.
3. Use **Next Level >** to move forward, **Back** to enter another level, or **Exit** to quit.

## Project structure

```
Kalemat_Crush_Solver/
├── kalemat_crash_solver.py   # Main application
├── kalemat_crash/            # Level solution images (1.jpg … 864.jpg)
└── README.md
```

## Disclaimer

This project is an unofficial fan tool for personal use. **كلمات كراش** and related assets belong to their respective owners. Solution images are not included in this repository unless you add them locally.

## License

Code in this repository is provided as-is for educational and personal use. Respect the intellectual property of the original game.
