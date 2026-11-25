# Acceptance Test Plan

## 1. Introduction

This document defines the tests used to verify that the Pac-Man project meets the requirements specified in the 42 project subject.

The acceptance tests cover:

- Core gameplay mechanics
- User interface and navigation
- Configuration and highscore handling
- Maze generation and integration
- Code quality and technical requirements
- Cheat mode
- Packaging and distribution

Each test defines an expected result. Actual results and test statuses are recorded when verification has been performed.

Testing is carried out throughout development. Final acceptance testing will verify the integrated application and its distributable package.

## 2. Functional Acceptance Tests

The following tests verify the main game mechanics.

| ID | Test Case | Expected Result |
|---|---|---|
| F01 | Start a new game | A new game starts at level 1 with 3 lives by default. |
| F02 | Move the player in all four directions | The player can move up, down, left and right using the configured controls. |
| F03 | Move the player towards a wall | The player cannot move through walls. |
| F04 | Collect a Pac-Gum | The Pac-Gum disappears and the score increases by the configured amount. |
| F05 | Collect a Super Pac-Gum | The Super Pac-Gum disappears, the score increases and ghosts become edible temporarily. |
| F06 | Collide with a normal ghost | The player loses one life and respawns in the middle of the maze. |
| F07 | Collide with an edible ghost | The ghost is eaten and the score increases. |
| F08 | Wait after a ghost is eaten | The ghost respawns at its original corner after the defined delay. |
| F09 | Lose all lives | The game-over screen appears and displays the final score. |
| F10 | Collect all Pac-Gums in a level | The next level starts. |
| F11 | Complete all required levels | The victory screen appears and displays the final score. |
| F12 | Allow the level timer to expire | The configured timeout behaviour is triggered. |
| F13 | Pause and resume the game | Gameplay stops while paused and continues when resumed. |
| F14 | Move between levels | The player's score and remaining lives are preserved. |
| F15 | Increase the score through different actions | The score increases correctly and never decreases. |
| F16 | Start a new level | Pac-Man starts in the middle of the maze and the four ghosts start in the maze corners. |
| F17 | Inspect the generated maze | The maze contains corridors, walls, Pac-Gums and four Super Pac-Gums in the corners. |
| F18 | Observe ghosts during normal gameplay | All four ghosts move autonomously and chase the player when they are dangerous. |
| F19 | Collect a Super Pac-Gum and observe the ghosts | Ghosts flee from the player while they are edible. |

## 3. User Interface Acceptance Tests

The following tests verify that all required screens and interface elements are available and functional.

| ID | Test Case | Expected Result |
|---|---|---|
| UI01 | Launch the application | The main menu is displayed. |
| UI02 | Select Start Game | A new game begins. |
| UI03 | Select Highscores | The top 10 scores and player names are displayed. |
| UI04 | Select Instructions | The game controls and instructions are displayed. |
| UI05 | View the gameplay screen | The HUD displays the current score, remaining lives, current level and remaining time. |
| UI06 | Open the pause menu | The pause menu displays Resume and Return to Main Menu. |
| UI07 | Select Resume | The game continues from its previous state. |
| UI08 | Select Return to Main Menu | The current game ends and the main menu is displayed. |
| UI09 | Reach the game-over state | The game-over screen displays the final score and allows the player to enter a name. |
| UI10 | Complete all levels | The victory screen displays a congratulatory message, the final score and a name-entry option. |
| UI11 | Exit the application | The application closes correctly. |

## 4. Configuration and Data Acceptance Tests

The following tests verify that configuration files and highscore data are handled correctly.

| ID | Test Case | Expected Result |
|---|---|---|
| CD01 | Start the application with a valid JSON configuration file | The configuration is loaded and the game starts with the specified settings. |
| CD02 | Start the application with a JSON file containing `#` comments | Comment lines are ignored and the configuration loads successfully. |
| CD03 | Start the application without a configuration argument | A clear usage error is displayed without a Python traceback. |
| CD04 | Start the application with multiple arguments | A clear usage error is displayed without a Python traceback. |
| CD05 | Provide a configuration file that does not exist | A clear error message is displayed and the application exits cleanly. |
| CD06 | Provide invalid JSON syntax | The error is handled without an unexpected crash or Python traceback. |
| CD07 | Provide missing or invalid configuration values | Safe defaults are used and clear messages are provided. |
| CD08 | Include unknown configuration keys | Unknown keys are ignored without causing errors. |
| CD09 | Start the game without an existing highscore file | The game handles the missing file and initializes an empty highscore list. |
| CD10 | Load a corrupted highscore file or a file containing invalid entries | Corrupted data is handled without an unexpected crash. Invalid entries are rejected while valid entries are retained where possible. |
| CD11 | Save a new highscore | The score and player name are stored persistently. |
| CD12 | Close and restart the game after saving a highscore | Previously saved scores are loaded correctly. |
| CD13 | Enter an empty player name, a name longer than 10 characters or a name containing invalid characters | The invalid name is rejected and is not added to the highscore list. Valid names with surrounding whitespace are stored without that whitespace. |
| CD14 | Save more than 10 scores | Only the top 10 scores are retained and displayed. |
| CD15 | Load a highscore file containing more than 10 valid entries | Only the 10 highest scores are retained in descending order. |
| CD16 | Attempt to add a negative score | The score is rejected and the highscore list remains unchanged. |
| CD17 | Attempt to add a score using an invalid player name | The entry is rejected and is not saved. |
| CD18 | Load a highscore file containing invalid score types | Invalid entries are skipped without causing an unexpected crash. |

## 5. Technical and Integration Acceptance Tests

The following tests verify the technical requirements and integration of the application's components.

| ID | Test Case | Expected Result |
|---|---|---|
| TI01 | Run the application using Python 3.10 or newer | The application starts without Python version compatibility errors. |
| TI02 | Generate the first maze | The provided MazeGenerator package is used with a fixed seed. |
| TI03 | Generate the first maze multiple times with the same seed | The same maze layout is generated each time. |
| TI04 | Generate a maze with `PERFECT=False` | The generator receives the required parameter without modifying the external package. |
| TI05 | Simulate a maze generation failure | The error is handled gracefully without an unexpected crash. |
| TI06 | Run Flake8 | The project passes the configured Flake8 checks. |
| TI07 | Run Mypy | The project passes the configured Mypy checks, including strict checking. |
| TI08 | Inspect functions and classes | Required type hints and PEP 257 docstrings are present. |
| TI09 | Test integration between modules | Configuration, maze generation, entities, game state and user interface work together correctly. |
| TI10 | Run the application with an unexpected file or resource error | The error is handled appropriately without an unhandled crash. |

## 6. Cheat Mode and Packaging Acceptance Tests

The following tests verify that cheat mode supports project evaluation and that the completed game can be packaged and distributed correctly.

| ID | Test Case | Expected Result |
|---|---|---|
| CP01 | Activate invincibility mode | Ghost collisions do not cause the player to lose a life. |
| CP02 | Activate level skip | The current level is completed and the next level starts. |
| CP03 | Activate ghost freeze | Ghosts stop moving while the cheat is active. |
| CP04 | Activate extra lives | The player's remaining lives increase. |
| CP05 | Generate the distributable game package | The packaging process completes successfully. |
| CP06 | Install and launch the packaged game in a clean environment | The game starts and functions without requiring the development environment. |
| CP07 | Inspect the packaged game | Required dependencies, configuration options, launch instructions and basic controls are included. |
| CP08 | Inspect the project repository | The complete source code and packaging script or specification are present. |
| CP09 | Upload the game to a public gaming platform | The game is available as a free, unlisted or private build for evaluation. |

## 7. Test Results and Acceptance Criteria

Each test is assigned one of the following statuses:

- **Not tested:** The test has not yet been performed.
- **Passed:** The actual result matches the expected result.
- **Failed:** The actual result does not match the expected result.
- **Blocked:** The test cannot be performed because a required feature or dependency is unavailable.

Automated unit tests, manual application checks and final acceptance tests are recorded separately. Passing unit tests alone does not mean that the complete application has passed acceptance testing.

### 7.1 Automated Development Verification

The following component-level tests were completed during development:

| Component | Verification | Recorded Result | Status |
|---|---|---|---|
| Highscore manager | Highscore validation, loading, saving and score handling | 42 test cases passed. | Passed |
| Entity | Entity initialization, movement validation, wall collision, valid directions and spawn reset | 24 test cases passed. | Passed |
| Player | Player initialization, direction buffering, movement and respawn | 15 test cases passed. | Passed |
| Configuration loader | Defaults, valid values, level configuration, seed handling, invalid inputs and error handling | 20 test cases passed. | Passed |
| Maze Adapter | Generator integration, BFS pathfinding, spawn handling and item placement | Integration and maze adapter tests completed. | Passed |

These figures are historical component-level test results, not the total number of tests in the final test suite.

### 7.2 Additional Automated Verification

Additional tests were implemented as gameplay and interface features were developed.

| Area | Verification | Status |
|---|---|---|
| Game session | Initialization, scoring, pellet collection, collisions and life handling | Passed |
| Level progression | Level transitions and preservation of game state | Passed |
| Ghost behaviour | Movement, AI states, edible timers and respawning | Passed |
| Timers | Pause conditions and large delta-time updates | Passed |
| Cheat mode | Invincibility, level progression, ghost freeze and extra lives | Passed |
| Configuration | Additional validation and error-handling edge cases | Passed |
| Highscores | Additional validation and persistence edge cases | Passed |
| Maze Adapter | Invalid generated cell values and additional edge cases | Passed |
| UI | Rendering and interface-related automated tests | Passed |

The full automated pytest suite was run successfully during development. The exact final test count is not recorded in this document.

### 7.3 Manual Application Verification

The following application behaviours were manually verified:

| Test | Actual Result | Status |
|---|---|---|
| Launch using `uv run python pac-man.py config.json` | The application launched and displayed the main menu. | Passed |
| Navigate the main menu | Menu navigation worked. | Passed |
| Start a game | Gameplay started successfully. | Passed |
| Open and use the pause menu | Pause functionality worked. | Passed |
| Launch without a configuration argument | A usage error was displayed and the process exited with code 1. | Passed |
| Launch with a nonexistent configuration file | A configuration error was displayed and the process exited with code 1. | Passed |

These manual checks cover the behaviours listed above only. They do not establish that every functional and interface acceptance test has been completed.

### 7.4 Code Quality Verification

| Command | Purpose | Actual Result | Status |
|---|---|---|---|
| `make lint` | Run Flake8 and regular Mypy checks | Passed without reported errors. | Passed |
| `make lint-strict` | Run strict Mypy checks | Passed without reported errors. | Passed |
| `uv run python -m pytest` | Run the complete automated test suite | Full suite passed. | Passed |

### 7.5 Final Acceptance Test Tracking

| Area | Verification Status | Status |
|---|---|---|
| Gameplay (`F01`–`F19`) | Verified via automated unit tests (`test_entities.py`, `test_game_state.py`, `test_maze_adapter.py`) and manual gameplay walkthrough. | Passed |
| User interface (`UI01`–`UI11`) | Verified via automated UI tests (`test_ui.py`) and manual menu, pause and end-screen checks. | Passed |
| Configuration and data (`CD01`–`CD18`) | Verified via automated tests (`test_config.py`, `test_highscore.py`) and CLI error checks. | Passed |
| Technical integration (`TI01`–`TI10`) | Verified via `make lint`, `make lint-strict`, `pytest` and full application runs. | Passed |
| Cheat mode (`CP01`–`CP04`) | Verified via automated cheat tests (`test_game_state.py`) and in-game key checks. | Passed |
| Packaging & repository (`CP05`, `CP07`, `CP08`) | Verified via `build_linux.sh`, GitHub Actions Linux build, included `run.sh` / `README.txt` and repository review. | Passed |
| Clean-environment & distribution (`CP06`, `CP09`) | Package published on itch.io (`https://eepylaurie.itch.io/pac-man`); run final clean-folder check of `./run.sh` before defense. | In Progress |

## 8. Final Acceptance Criteria

The project is ready for final acceptance when:

- All mandatory gameplay features work as specified in the project subject.
- All required screens and navigation options work correctly.
- Configuration and highscore data are handled safely.
- The provided maze generator is integrated correctly and used without modifying its source.
- The automated test suite passes.
- Flake8 and Mypy checks pass.
- The game package can be installed and launched in a clean environment.
- The repository contains the complete source code and required packaging script or specification.
- The required distribution build is available for evaluation.
- Remaining acceptance tests have been performed and their results documented.