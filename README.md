*This project has been created as part of the 42 curriculum by lmatthes and sabo-gla.*

# Pac-Man

[![Build Linux Package](https://github.com/eepylaurie/pac-man/actions/workflows/build-linux.yml/badge.svg?branch=main&color=08872B)](https://github.com/eepylaurie/pac-man/actions/workflows/build-linux.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=FFD43B)
![Linux](https://img.shields.io/badge/Linux-x86--64-FCC624?logo=linux&logoColor=111111)
[![itch.io](https://img.shields.io/badge/itch.io-Download-FA5C5C?logo=itch.io&logoColor=white)](https://eepylaurie.itch.io/pac-man)

## Description

Pac-Man is a 2D maze game developed in Python using pygame-ce.

The player navigates through procedurally generated mazes, collects Pac-Gums and Super Pac-Gums, and avoids or defeats ghosts. The game features multiple levels, a scoring system, limited lives, a countdown timer, and persistent high scores.

## Features

- **Maze generation:** Procedurally generated mazes using the `mazegenerator` package.
- **Multiple levels:** Play through at least 10 levels with different maze layouts.
- **Player movement:** Navigate the maze using keyboard controls.
- **Ghosts:** Avoid dangerous ghosts and eat them temporarily after collecting a Super Pac-Gum.
- **Scoring:** Earn points by collecting Pac-Gums, Super Pac-Gums, and edible ghosts.
- **Lives and timer:** Manage a limited number of lives and complete each level before time runs out.
- **High scores:** Save and display the top 10 scores locally.
- **Configuration:** Customize game settings through a JSON configuration file.
- **Cheat mode:** Use optional keyboard shortcuts for testing and gameplay.
- **Game screens:** Main menu, instructions, high scores, pause menu, game-over screen, and victory screen.

## Installation

### Requirements

- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/) for dependency management
- Git

### Setup

Clone the repository:

```bash
git clone <repository-url>
cd pac-man
```

Install the project dependencies and development tools:

```bash
make install
```

The `mazegenerator` dependency is provided as a local wheel file in the repository, so no separate installation is required.

## Instructions

### Running the game

Start the application with the default configuration:

```bash
make run
```

Alternatively, provide a configuration file directly:

```bash
uv run python pac-man.py config.json
```

### Controls

**Main Menu**

| Key | Action |
| --- | --- |
| Up / W | Move selection up |
| Down / S | Move selection down |
| Enter | Select menu item |
| Space | Start a new game |
| Escape | Exit the game |

**Gameplay**

| Key | Action |
| --- | --- |
| Arrow keys / WASD / ZQSD | Move Pac-Man |
| P / Escape | Pause the game |
| I | Toggle invincibility against ghost collisions |
| K / N | Skip the current level |
| F | Freeze or unfreeze ghosts |
| L | Add an extra life |
| M | Toggle increased movement speed |
| E | Make all ghosts edible |

**Pause Menu**

| Key | Action |
| --- | --- |
| Up / W | Move selection up |
| Down / S | Move selection down |
| Enter / Space | Select menu item |
| P / Escape | Resume the game |

**High Scores and Instructions**

| Key | Action |
| --- | --- |
| Enter / Space / Escape | Return to the main menu |

### Makefile commands

| Command | Description |
| --- | --- |
| `make install` | Install project and development dependencies. |
| `make run` | Run the game using `config.json`. |
| `make debug` | Run the application using Python's debugger. |
| `make clean` | Remove generated files and caches. |
| `make lint` | Run Flake8 and Mypy checks. |
| `make lint-strict` | Run Flake8 and strict Mypy checks. |

## Configuration

The game uses a JSON configuration file to define gameplay settings and maze dimensions. The default configuration is provided in `config.json`.

### Example

```json
{
    "highscore_filename": "highscores.json",
    "lives": 3,
    "pacgum": 42,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "level_max_time": 90,
    "levels": [
        { "width": 19, "height": 19, "seed": 42 },
        { "width": 19, "height": 19, "seed": 0 }
    ]
}
```

### Available settings

| Setting | Default | Allowed range / Description |
| --- | ---: | --- |
| `highscore_filename` | `"highscores.json"` | Non-empty filename for persistent high scores |
| `lives` | `3` | 1–99 starting lives |
| `pacgum` | `42` | 1–500 regular Pac-Gums |
| `points_per_pacgum` | `10` | 1–10,000 points |
| `points_per_super_pacgum` | `50` | 1–10,000 points |
| `points_per_ghost` | `200` | 1–10,000 points |
| `level_max_time` | `90` | 10–600 seconds |

### Level settings

Each entry in the `levels` array defines one maze:

| Setting | Default | Allowed range / Description |
| --- | ---: | --- |
| `width` | `19` | 15–35 maze cells |
| `height` | `19` | 15–35 maze cells |
| `seed` | `0` | 0–999,999; the first level always uses seed `42` |

At least 10 levels are generated. If fewer than 10 are provided, additional default levels are added. Configurations with more than 10 levels are supported.

### Validation and comments

The configuration loader validates all settings before starting the game:

- Missing or invalid values use safe defaults.
- Numeric values outside their allowed ranges are clamped.
- Unknown configuration keys are ignored with a warning.
- Missing or invalid level definitions are replaced with defaults.
- Malformed JSON falls back to default settings.
- Configuration files support full-line comments beginning with `#` or `//`.

To use a different configuration file, pass its path when launching the game:

```bash
uv run python pac-man.py path/to/config.json
```

## Highscore System

The game includes a persistent highscore system that stores player names and scores in a JSON file.

### Features

- The 10 highest scores are stored and displayed.
- Scores are sorted in descending order.
- Player names can contain letters, numbers, and spaces.
- Player names must contain between 1 and 10 characters.
- Scores must be non-negative integers.
- New scores are saved automatically after a game ends and the player confirms their name.
- The highscore file is created automatically if it does not exist.

### Storage

The highscore filename can be configured through `highscore_filename` in `config.json`.

By default, scores are stored in `highscores.json` in the project directory.

JSON was chosen because it is lightweight, human-readable, and supported by Python's standard library. It provides a simple way to store local high scores without requiring an additional database.

Invalid or corrupted highscore data is handled safely without preventing the game from starting.

## Maze Generation

The game uses the `mazegenerator` package (version 2.1.0) to generate maze layouts.

Maze generation is handled by `src/maze_adapter.py`, which connects the external package to the game's internal maze representation.

### Features

- Mazes are generated using configurable width, height, and seed values.
- The first level uses a fixed seed of `42`.
- Subsequent levels can use configured seeds or randomized generation.
- Generated maze data is validated before being used by the game.
- If generation fails or produces invalid data, the adapter creates a fallback maze to keep the game playable.
- The adapter also handles player spawn placement, reachable areas, and collectible placement.

The dependency is provided as a local wheel file (`mazegenerator-2.1.0-py3-none-any.whl`) and is installed automatically with `make install`.

## Implementation

The game is implemented in Python using an object-oriented approach and pygame-ce.

Gameplay logic is separated from rendering, configuration handling, maze generation, and highscore persistence. Separate classes represent game entities, while the game-state component manages gameplay and level progression.

The user interface handles keyboard input, rendering, menus, and transitions between screens. Automated tests cover the main components and gameplay behavior.

## General Software Architecture

The project follows a modular, object-oriented architecture. Each module is responsible for a specific part of the game.

### Project structure

```text
pac-man/
├── build_linux.sh
├── config.json
├── highscores.json          # Created automatically when scores are saved
├── pac-man.py
├── Makefile
├── pyproject.toml
├── uv.lock
├── mazegenerator-2.1.0-py3-none-any.whl
├── README.md
├── docs/
│   ├── project_management/
│   └── team_guides/
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── entities.py
│   ├── game_state.py
│   ├── highscore.py
│   ├── maze_adapter.py
│   └── ui.py
└── tests/
    ├── test_config.py
    ├── test_entities.py
    ├── test_game_state.py
    ├── test_highscore.py
    ├── test_maze_adapter.py
    └── test_ui.py
```

### Module responsibilities

| Module | Responsibility |
| --- | --- |
| `pac-man.py` | Loads the configuration, initializes the highscore manager, and starts the application. |
| `src/__init__.py` | Marks `src` as a Python package. |
| `src/config.py` | Loads, validates, and manages game configuration settings. |
| `src/entities.py` | Defines the base entity, player, and ghost classes, including movement and behavior. |
| `src/game_state.py` | Manages gameplay, level progression, collisions, scoring, lives, timers, and cheat mechanics. |
| `src/highscore.py` | Validates player names and manages persistent high scores. |
| `src/maze_adapter.py` | Integrates the maze generator, validates generated mazes, and places game elements. |
| `src/ui.py` | Handles the Pygame application, menus, input, rendering, and game screens. |
| `tests/` | Contains automated tests for the game's modules. |
| `build_linux.sh` | Builds the standalone Linux *x86_64 executable and ZIP archive using PyInstaller*. |

### Module relationships

The application entry point loads the configuration and initializes the required components. The user interface handles player input and rendering, while the game-state component manages the current game, entities, scoring, and level progression.

The entity classes define the player and ghosts used by the game state. The maze adapter provides generated maze layouts and prepares the game environment. The highscore manager handles loading and saving scores independently of the gameplay logic.

### Dependencies and development tools

Project metadata and dependencies are defined in `pyproject.toml`. Resolved dependency versions are recorded in `uv.lock`.

The project uses:

- **Python 3.10+** – Programming language.
- **pygame-ce** – Graphics, input handling, and game window.
- **mazegenerator 2.1.0** – Maze generation.
- **uv** – Dependency and environment management.
- **Flake8** – Code linting.
- **Mypy** – Static type checking.
- **pytest** – Automated testing.

## Packaging and Distribution

The game can be packaged as a standalone Linux x86_64 bundle using `build_linux.sh` (PyInstaller):

```bash
./build_linux.sh
```

## Project Management

The project was developed collaboratively, with responsibilities divided between the team members. Development progress, decisions, and issues were documented throughout the project. Testing and debugging were carried out collaboratively to identify problems and verify fixes.

Project planning and development documentation can be found in [`docs/project_management/`](docs/project_management/).

The documentation includes:

- Project analysis and technology choices.
- Development timeline and milestones.
- Team organization and responsibilities.
- Progress tracking.
- Risk analysis.
- Blockers and conflicts.
- Acceptance test plan.

## Resources

### Documentation

- [Python Documentation](https://docs.python.org/3/)
- [pygame-ce Documentation](https://pyga.me/docs/)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Flake8 Documentation](https://flake8.pycqa.org/)
- [Mypy Documentation](https://mypy.readthedocs.io/)
- [pytest Documentation](https://docs.pytest.org/)

### External Resources

- `mazegenerator` version 2.1.0, provided as a local Python wheel dependency.

### AI Usage

AI tools (ChatGPT and Gemini) were used for code explanations, debugging, and testing support. The team collaboratively tested the game, identified bugs, and implemented fixes. All changes were reviewed and tested by the team.