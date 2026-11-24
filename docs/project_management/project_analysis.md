# Project Analysis

## 1. Project Overview

The Pac-Man project is a collaborative software development project created as part of the 42 curriculum.

The objective is to develop a playable Pac-Man game using Python and Pygame-ce. The project is developed by two team members who share responsibility for planning, implementation, integration, testing and documentation.

The application is organized into separate modules to improve maintainability, testability and separation of responsibilities.

## 2. Project Objectives

The main objectives are:

- Develop a functional Pac-Man game.
- Implement the required game mechanics and features from the project subject.
- Use the provided maze generator for maze generation without modifying the external package.
- Organize the application into clearly defined modules.
- Implement configuration loading and highscore persistence.
- Provide a graphical interface with menus, gameplay rendering and game screens.
- Test the application and verify that it meets the project requirements.
- Package the completed game for distribution.

## 3. Technology Choices

### 3.1 Programming Language: Python

**Choice:** Python was selected as the programming language.

**Reasons for this choice:**

- It is suitable for implementing the game's logic and object-oriented structure.
- It provides standard libraries for JSON handling, file operations and data validation.
- It integrates with the provided maze generator.
- Its ecosystem includes Pygame-ce and the testing and code-quality tools used in the project.

The project supports Python 3.10 and newer versions.

### 3.2 Graphical Library: Pygame-ce

**Choice:** Pygame-ce was selected as the graphical library for the game.

The graphical elements are rendered using built-in drawing primitives, including:

- `pygame.draw.rect()`
- `pygame.draw.circle()`
- `pygame.draw.line()`
- `pygame.draw.polygon()`

**Reasons for this choice:**

- **No external sprite dependencies:** The game can render its graphical elements without requiring external sprite image files. This reduces asset dependencies and avoids missing-sprite errors.
- **Grid-based rendering:** Drawing directly from grid coordinates provides a consistent way to render the maze and game entities.
- **Visual consistency:** Geometric primitives allow the game to reproduce the visual style described in the project subject, including the maze, Pac-Man and colored ghosts.
- **Animation:** Pygame supports frame-based updates and drawing, allowing movement and visual effects to be implemented directly.

The graphical interface is implemented in `src/ui.py`.

### 3.3 Maze Generation Library: mazegenerator

**Choice:** The provided `mazegenerator` package is used through an adapter module in `src/maze_adapter.py`.

The adapter provides a project-specific interface around `mazegenerator.mazegenerator.MazeGenerator`.

**Reasons for this choice:**

- **Provided dependency:** The project supplies the `mazegenerator` package as a local `.whl` file.
- **Separation of concerns:** The adapter isolates the rest of the game from the external package's internal representation and API.
- **Pac-Man-compatible mazes:** The generator is configured with `perfect=False` to allow additional passages and loops.
- **Level-specific generation:** The first level uses a fixed seed (default: `42`) to provide reproducible generation. Subsequent levels use random generation.
- **Validation:** Generated maze data is checked before being used by the game to prevent invalid generator output from causing unexpected behaviour.

The provided package is used without modifying its source code.

### 3.4 Object-Oriented Design

**Choice:** The game uses an object-oriented design with a shared base class `Entity` in `src/entities.py`. `Player` and `Ghost` inherit from it.

**Reasons for this choice:**

- **Shared movement rules:** Both Pac-Man and the ghosts move through the same maze and must obey wall-collision rules.
- **Code reuse:** Common functionality, such as movement and position handling, is implemented in the base class.
- **Specialized behaviour:** `Player` handles player-controlled movement and respawning, while `Ghost` handles autonomous movement, AI states and respawning.
- **Maintainability:** Separating shared and specialized behaviour makes the code easier to extend and test.

### 3.5 Persistent Highscore Storage

**Choice:** Highscores are stored in a local JSON file. The highscore system is implemented in `src/highscore.py` through the `HighscoreManager` class.

**Reasons for this choice:**

- **Human-readable format:** JSON files are easy to inspect and modify during development and peer evaluation.
- **Standard library support:** Python's built-in `json` module provides the functionality needed to read and write highscore data.
- **Data validation:** Player names and scores are validated before entries are accepted.
- **Sorting and limits:** Entries are sorted by score in descending order, with a maximum of 10 entries.
- **Error handling:** Missing files, corrupted JSON, invalid encodings and file access errors are handled appropriately.

The highscore manager accepts a file path, allowing the application to determine the storage location.

### 3.6 Configuration Management

**Choice:** Game settings are loaded from a JSON configuration file through `src/config.py`.

**Reasons for this choice:**

- **Readable format:** JSON allows users to inspect and modify settings without changing the source code.
- **Separation of configuration and logic:** Game settings are kept separate from the implementation.
- **Validation:** Invalid or missing values are handled using safe defaults and appropriate limits.
- **Extensibility:** Additional settings can be introduced without changing the overall configuration format.
- **Error handling:** Invalid configuration files are handled without exposing unnecessary tracebacks to the user.

The configuration module also supports comments in the JSON configuration file.

### 3.7 Testing and Code Quality

**Choice:** The project uses pytest, Flake8 and Mypy.

**Reasons for this choice:**

- **Automated testing:** pytest allows individual modules and game mechanics to be tested independently.
- **Regression prevention:** Tests can be run after changes to identify unexpected behaviour in existing functionality.
- **Code style:** Flake8 checks formatting and common code-quality issues.
- **Static type checking:** Mypy helps identify type-related problems before runtime.
- **Strict checking:** A separate strict Mypy check provides additional verification.

Testing was carried out throughout development, with most of the automated and manual testing performed by `lmatthes`. Both team members contributed to debugging and resolving issues.

## 4. Architecture Decisions

The application is divided into modules with distinct responsibilities:

| Module | Responsibility |
|---|---|
| `src/config.py` | Configuration loading, validation and defaults |
| `src/highscore.py` | Highscore loading, validation, sorting and persistence |
| `src/maze_adapter.py` | Integration with the provided maze generator and maze validation |
| `src/entities.py` | Base Entity, Player and Ghost behaviour |
| `src/game_state.py` | Game session, scoring, lives, collisions, timers and level progression |
| `src/ui.py` | Pygame application, rendering, input handling and screen navigation |
| `pac-man.py` | Application entry point and command-line configuration handling |

This separation keeps game logic independent from graphical rendering and external dependency details.

## 5. Development and Integration Decisions

The project was developed incrementally. Individual modules were implemented and tested before being integrated into the complete application.

Important decisions included:

- Using an adapter rather than modifying the provided maze generator.
- Using a fixed seed for the first level and random generation for subsequent levels.
- Separating entity behaviour from central game-state management.
- Keeping graphical rendering and input handling in the UI module.
- Using JSON for both configuration and highscore persistence.
- Expanding automated test coverage as implementation and integration issues were discovered.
- Using incremental Git commits to keep changes traceable and easier to review.

The initial division of responsibilities was adjusted as development progressed. Both team members contributed to integration, debugging and documentation.

## 6. Development Tools

| Tool | Purpose |
|---|---|
| Python | Main programming language |
| Pygame-ce | Graphics, event handling and game loop |
| uv | Dependency and virtual environment management |
| pytest | Automated testing |
| Flake8 | Code style and quality checks |
| Mypy | Static type checking |
| Git | Version control |
| GitHub | Shared repository and collaboration |
| Make | Common development commands |

## 7. Conclusion

The selected technologies and modular architecture provide a maintainable foundation for the Pac-Man game.

The use of an adapter for the external maze generator, separate game-state and UI modules, JSON-based persistence and automated tests helped keep implementation and integration manageable.

The project was developed through incremental implementation and testing. Final packaging and acceptance verification remain part of the project finalization work.