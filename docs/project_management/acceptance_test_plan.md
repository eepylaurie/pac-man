# Acceptance Test Plan

## 1. Introduction

This document defines the tests that will be performed to verify that the Pac-Man project meets the requirements specified in the 42 project subject.

The acceptance tests cover the game's functionality, user interface, configuration handling, maze generation, highscore system, technical requirements and packaging.

Each test will have a defined expected result. The actual result and test status will be documented during testing.

The tests will be performed throughout development and repeated during final acceptance testing to verify that the completed application works as expected.

---

## 2. Functional Acceptance Tests

The following tests will verify that the main game mechanics work correctly.

| ID | Test Case | Expected Result |
|---|---|---|
| F01 | Start a new game | A new game starts at level 1 with 3 lives by default. |
| F02 | Move the player in all four directions | The player can move up, down, left and right using the arrow keys or WASD. |
| F03 | Move the player towards a wall | The player cannot move through walls. |
| F04 | Collect a pacgum | The pacgum disappears and the score increases by the configured amount. |
| F05 | Collect a super-pacgum | The super-pacgum disappears, the score increases and ghosts become edible temporarily. |
| F06 | Collide with a normal ghost | The player loses one life and respawns in the middle of the maze. |
| F07 | Collide with an edible ghost | The ghost is eaten and the score increases. |
| F08 | Wait after a ghost is eaten | The ghost respawns at its original corner after the defined delay. |
| F09 | Lose all lives | The game-over screen appears and displays the final score. |
| F10 | Collect all pacgums in a level | The next level starts. |
| F11 | Complete at least 10 levels | The victory screen appears and displays the final score. |
| F12 | Allow the level timer to expire | The configured timeout behaviour is triggered. |
| F13 | Pause and resume the game | Gameplay stops while paused and continues when resumed. |
| F14 | Move between levels | The player's score and remaining lives are preserved. |
| F15 | Increase the score through different actions | The score increases correctly and never decreases. |
| F16 | Start a new level | Pac-Man starts in the middle of the maze and all four ghosts start in the maze corners. |
| F17 | Inspect the generated maze | The maze contains corridors, walls, pacgums and four super-pacgums in the corners. |
| F18 | Observe ghosts during normal gameplay | All four ghosts move autonomously and chase the player. |
| F19 | Collect a super-pacgum and observe the ghosts | Ghosts flee from the player while they are edible. |

---

## 3. User Interface Acceptance Tests

The following tests will verify that all required screens and interface elements are available and functional.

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

---

## 4. Configuration and Data Acceptance Tests

The following tests will verify that configuration files and highscore data are handled correctly.

| ID | Test Case | Expected Result |
|---|---|---|
| CD01 | Start the application with a valid JSON configuration file | The configuration is loaded and the game starts with the specified settings. |
| CD02 | Start the application with a JSON file containing `#` comments | Comment lines are ignored and the configuration loads successfully. |
| CD03 | Start the application without a configuration argument | A clear error message is displayed without a Python traceback. |
| CD04 | Start the application with multiple arguments | A clear error message is displayed without a Python traceback. |
| CD05 | Provide a configuration file that does not exist | A clear error message is displayed and the application handles the missing file gracefully. |
| CD06 | Provide invalid JSON syntax | The error is handled without an unexpected crash or Python traceback. |
| CD07 | Provide missing or invalid configuration values | Safe defaults are used and clear messages are provided. |
| CD08 | Include unknown configuration keys | Unknown keys are ignored without causing errors. |
| CD09 | Start the game without an existing highscore file | The game handles the missing file and can initialize an empty highscore list. |
| CD10 | Load a corrupted highscore file or a file containing invalid entries | Corrupted data is handled without an unexpected crash. Invalid entries are rejected while valid entries are retained where possible. |
| CD11 | Save a new highscore | The score and player name are stored persistently. |
| CD12 | Close and restart the game after saving a highscore | Previously saved scores are loaded correctly. |
| CD13 | Enter an empty player name, a name longer than 10 characters or a name containing invalid characters | The invalid name is rejected and is not added to the highscore list. Valid names with surrounding whitespace are stored without that whitespace. |
| CD14 | Save more than 10 scores | Only the top 10 scores are retained and displayed. |
| CD15 | Load a highscore file containing more than 10 valid entries | Only the 10 highest scores are retained in descending order. |
| CD16 | Attempt to add a negative score | The score is rejected and the highscore list remains unchanged. |
| CD17 | Attempt to add a score using an invalid player name | The entry is rejected and is not saved. |
| CD18 | Load a highscore file containing invalid score types | Invalid entries are skipped without causing an unexpected crash. |

---

## 5. Technical and Integration Acceptance Tests

The following tests will verify the technical requirements and the integration of the application's components.

| ID | Test Case | Expected Result |
|---|---|---|
| TI01 | Run the application using Python 3.10 or newer | The application starts without Python version compatibility errors. |
| TI02 | Generate the first maze | The provided MazeGenerator package is used with a fixed seed. |
| TI03 | Generate the first maze multiple times with the same seed | The same maze layout is generated each time. |
| TI04 | Generate a maze with `PERFECT=False` | The generator receives the required parameter without modifying the external package. |
| TI05 | Simulate a maze generation failure | The error is handled gracefully without an unexpected crash. |
| TI06 | Run Flake8 | The project passes the required Flake8 checks. |
| TI07 | Run Mypy | All project functions pass the required Mypy checks. |
| TI08 | Inspect functions and classes | Required type hints and PEP 257 docstrings are present. |
| TI09 | Test integration between modules | Configuration, maze generation, entities, game state and user interface work together correctly. |
| TI10 | Run the application with an unexpected file or resource error | The error is handled appropriately without an unhandled crash. |

---

## 6. Cheat Mode and Packaging Acceptance Tests

The following tests will verify that the cheat mode supports project evaluation and that the completed game can be packaged and distributed correctly.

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

---

## 7. Test Results and Acceptance Criteria

Each acceptance test will be performed and its result documented during development and final testing.

The following statuses will be used:

- **Not tested:** The test has not yet been performed.
- **Passed:** The actual result matches the expected result.
- **Failed:** The actual result does not match the expected result.
- **Blocked:** The test cannot be performed because a required feature or dependency is unavailable.

### 7.1 Development Verification Results

The following development-level tests have been completed. These results provide evidence of progress but do not replace the full application acceptance tests.

| Component | Verification | Actual Result | Status |
|---|---|---|---|
| Highscore manager | Highscore unit tests | All 42 tests passed. | Passed |
| Entity | Entity initialization, movement validation, wall collision, valid directions and spawn reset | All 24 Entity test cases passed. | Passed |
| Player | Player initialization, direction buffering, movement and respawn | All 15 Player test cases passed. | Passed |
| Configuration loader | Configuration defaults, valid values, level configuration, seed handling, invalid inputs and error handling | All 20 configuration test cases passed. | Passed |
| Maze Adapter | Generator integration, BFS pathfinding, fallback and item placement | Integration successful, fallback working, items correctly populated. | Passed |
| Code quality | `make lint` | No lint errors. | Passed |
| Code quality | `make lint-strict` | Strict lint checks passed. | Passed |

**Important:** These results refer to unit tests and code-quality checks. Full acceptance tests involving the graphical interface, maze integration, gameplay and packaging still need to be performed.

### 7.2 Acceptance Test Result Tracking

Individual acceptance test results will be recorded using the following format:

| Test ID | Actual Result | Status | Notes |
|---|---|---|---|
| | | Not tested | | |