# Project Analysis

## 1. Project Overview

The Pac-Man project is a collaborative software development project created as part of the 42 curriculum.

The objective is to develop a playable Pac-Man game using Python and Pygame-ce. The project is developed by two team members, who share responsibility for planning, implementation, integration and testing.

The development process is organized into separate modules to make the code easier to maintain, test and extend.

## 2. Project Objectives

The main objectives are:

- Develop a functional Pac-Man game.
- Implement the required game mechanics and features from the project subject.
- Use the provided maze generator for maze generation.
- Organize the application into clearly defined modules.
- Implement configuration and highscore persistence.
- Test the application and ensure it meets the project requirements.
- Package the completed game for distribution.

## 3. Technology Choices

### 3.1 Graphical Library: Pygame-ce

**Choice:** We chose Pygame-ce as the graphical library for the game. The graphical elements are planned to be rendered using built-in geometric drawing primitives, including:

- `pygame.draw.rect()`
- `pygame.draw.circle()`
- `pygame.draw.line()`
- `pygame.draw.polygon()`

**Reasons for this choice:**

- **No external sprite dependencies:** The game can render its graphical elements without requiring external sprite image files. This reduces asset dependencies and avoids missing-sprite errors.
- **Grid-based rendering:** Drawing directly from grid coordinates provides a clean and deterministic way to render the maze and game entities.
- **Visual consistency:** Geometric primitives allow the game to reproduce the visual style shown in the 42 project subject, including blue "42" centerpiece blocks, thin corridor walls, a yellow Pac-Man with an animated mouth and colored ghosts.

### 3.2 Maze Generation Library: mazegenerator

**Choice:** We plan to use the provided `mazegenerator` package through an adapter module (`src/maze_adapter.py`). The adapter will provide a `MazeLevel` interface around `mazegenerator.mazegenerator.MazeGenerator`.

**Reasons for this choice:**

- **Provided dependency:** The project supplies the `mazegenerator` package as a local `.whl` file. The adapter will handle importing and interacting with the external generator.
- **Pac-Man-compatible mazes:** We plan to pass `perfect=False` to allow additional passages and loops instead of generating mazes consisting only of dead-end paths.
- **Level-specific generation:** Level 1 will use the configured seed (default: `42`) to generate a reproducible layout. Levels 2 through 10 will use `seed=0` to generate fresh random layouts.

### 3.3 Object-Oriented Design

**Choice:** We plan to implement a shared base class `Entity` in `src/entities.py`, with `Player` and `Ghost` inheriting from it.

**Reasons for this choice:**

- **Shared movement rules:** Both Pac-Man and the ghosts move through the same maze and must obey the same wall-collision rules.
- **Code reuse:** Common functionality, such as checking whether an entity can move, can be implemented once in the base class.
- **Specialized behaviour:** `Player` will handle lives and directional input, while `Ghost` will handle autonomous movement and AI states.

### 3.4 Persistent Highscore Storage

**Choice:** Highscores are stored in a local JSON file. The highscore system is implemented in `src/highscore.py` through the `HighscoreManager` class.

**Implementation details:**

- **Human-readable format:** JSON files are easy to inspect and modify during development and peer evaluation.
- **Standard library support:** Python's built-in `json` module provides the functionality needed to read and write highscore data.
- **Data validation:** Player names and scores are validated before entries are accepted.
- **Sorting and limits:** Entries are sorted by score in descending order, with a maximum of 10 entries.
- **Error handling:** Missing files, corrupted JSON, invalid encodings and file access errors are handled appropriately.

The highscore manager accepts a file path, allowing the application to determine the storage location through its configuration.

### 3.5 Code Quality and Error Handling

**Choice:** We plan to use Flake8 and Mypy to maintain code quality and consistency throughout development.

**Reasons for this choice:**

- **Consistent code style:** Flake8 will help identify style violations and common code issues.
- **Static type checking:** Mypy will be used to detect type-related errors before runtime.
- **Reliable configuration handling:** Invalid configuration values will be validated and replaced with safe defaults where appropriate.
- **Graceful error handling:** Expected errors, such as missing files, invalid JSON data and file access problems, will be handled appropriately to prevent unnecessary application crashes.