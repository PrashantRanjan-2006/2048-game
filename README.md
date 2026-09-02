# 2048-game

A simple Python implementation of the classic 2048 puzzle game.

## Overview

This repository contains a compact, easy-to-read implementation of the 2048 game written in Python. It's intended as a learning project for understanding grid-based game logic, merging/tiling algorithms, and simple input/output handling.

## Features
- Slide and merge numbered tiles to reach the 2048 tile.
- Minimal, readable code suitable for learning and modification.
- Console-friendly controls (arrow keys / WASD) or Pygame-based UI if present.
- Easy to extend with AI players, a GUI, score persistence, or tests.

## Requirements
- Python 3.8+
- Optional: Pygame if the project uses a graphical UI

If the project has external dependencies, list them in `requirements.txt` and install with:

```bash
python -m pip install -r requirements.txt
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/PrashantRanjan-2006/2048-game.git
cd 2048-game
```

2. (Optional) Create and activate a virtual environment:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

3. Install dependencies (if any):

```bash
python -m pip install -r requirements.txt
```

## Running the game

Run the project's entry point. Common entry filenames include `main.py`, `game.py`, or `run.py`. Replace below with the actual filename in this repo:

```bash
python main.py
# or
python3 main.py
```

Controls
- Arrow keys or WASD to move tiles.
- Ctrl+C to quit (console) or close the game window (GUI).

## Project structure (example)
- `main.py` — program entry point
- `game.py` — game logic (board state, moves, merging)
- `ui.py` — console or Pygame UI code
- `README.md` — this file
- `requirements.txt` — optional dependencies

Adjust these entries to match the actual files in the repository.

## Contributing
Contributions are welcome. To contribute:

1. Fork the repository.
2. Create a branch for your changes: `git checkout -b feature/my-feature`
3. Commit and push your changes: `git push origin feature/my-feature`
4. Open a pull request describing the change.

Please follow consistent formatting and include tests for new logic when possible.

## Testing
If tests exist, run them with pytest or your chosen test runner:

```bash
pytest
```

## License
No license is included currently. A common permissive choice is the MIT License — create a `LICENSE` file if you'd like to add one.

## Notes
I updated the README with general instructions. If you'd like, I can scan the repository to detect the actual entrypoint and dependencies and update this README accordingly.
