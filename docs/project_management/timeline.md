# Project Timeline

This document outlines the planned development schedule, milestones, responsibilities and deliverables for the Pac-Man project. It also records actual progress and schedule adjustments throughout development.

## Project Overview

| Detail | Description |
|---|---|
| Project | Pac-Man |
| Team members | `lmatthes` and `sabo-gla` |
| Preparation completed | 2026-11-07 |
| Original planned implementation period | 2026-11-08 to 2026-11-17 |
| Actual implementation period | 2026-11-08 to 2026-11-25 |
| Planned duration | 10 days |
| Actual development duration | 18 days |

The project was initially divided into six milestones. Tasks were distributed between both team members to allow parallel development where possible, followed by integration, testing and documentation.

## Milestone Overview

| Milestone | Description | Planned Period | Actual Period | Status |
|---|---|---|---|---|
| M1: Setup and Design | Repository setup, dependencies, project structure and technical design | 2026-11-07 | 2026-11-07 | Completed |
| M2: Data and Configuration | Configuration parser, highscore persistence and unit tests | 2026-11-08 – 2026-11-09 | 2026-11-08 – 2026-11-12 | Completed |
| M3: Maze and Entities | Maze generation, entity classes, player movement and ghost behaviour | 2026-11-10 – 2026-11-11 | 2026-11-10 – 2026-11-16 | Completed |
| M4: Core Game Loop | Game state, scoring, lives, timers, collisions and level progression | 2026-11-12 – 2026-11-13 | 2026-11-19 – 2026-11-21 | Completed |
| M5: Pygame Interface | Menus, game rendering, HUD, pause and end screens | 2026-11-14 – 2026-11-15 | 2026-11-23 – 2026-11-24 | Completed |
| M6: QA and Packaging | Integration, acceptance testing, bug fixing, packaging and final documentation | 2026-11-16 – 2026-11-17 | 2026-11-20 – 2026-11-25 | Completed |

The actual periods represent the approximate dates on which the main implementation work took place. Some testing and integration activities overlapped with other milestones.

## Detailed Development Schedule

### Preparation — 2026-11-07

**Status: Completed**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Create project repository and initial structure | Both | Project repository | Completed |
| Configure `.gitignore` and project metadata | Both | `.gitignore`, `pyproject.toml` | Completed |
| Add dependencies and generate lockfile | Both | `uv.lock` | Completed |
| Configure Makefile commands | Both | `Makefile` | Completed |
| Create application entry point | Both | `pac-man.py`, `src/__init__.py` | Completed |
| Create README structure and document initial project setup | Both | `README.md` | Completed |
| Configure and verify development environment | Both | Working development setup | Completed |
| Complete project analysis and technical planning | Both | Project management documentation | Completed |

### Day 1 — 2026-11-08: Data Module Foundations

**Status: Completed**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Agree on module interfaces and JSON data formats | Both | Module specifications | Completed |
| Implement initial configuration loading and comment handling | Sara | Initial `src/config.py` | Completed |
| Implement highscore loading and saving | Laurie | `src/highscore.py` | Completed |
| Define validation and error-handling behaviour | Both | Validation rules | Completed |

### Day 2 — 2026-11-09: Data Modules and Unit Tests

**Status: Completed**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Review and complete configuration validation and default handling | Laurie | Reviewed and corrected configuration module | Completed |
| Implement highscore validation, sorting and name sanitization | Laurie | Highscore module | Completed |
| Write unit tests for both modules | Both | Highscore and configuration tests | Completed |
| Review module interfaces and test edge cases | Both | Reviewed and tested modules | Completed |

**Configuration implementation evidence:**

- Original implementation by Sara.
- Reviewed, corrected and tested by Laurie.
- Configuration test suite: 20 tests passed.
- Tests cover defaults, validation, level configuration, seed handling and error handling.

**Highscore implementation evidence:**

- Commit: `2684413` — `feat: complete highscore manager`
- Test suite: 42 test cases passed.
- `make lint`: Passed.
- `make lint-strict`: Passed.

### Day 3 — 2026-11-10: Maze and Entity Foundations

**Status: Completed**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Inspect the provided MazeGenerator API | Both | Confirmed API usage and maze data format | Completed |
| Develop the maze adapter | Sara | `src/maze_adapter.py` | Completed |
| Review and test maze adapter | Both | Validated maze adapter | Completed |
| Create the base Entity class | Laurie | Entity foundation and movement logic | Completed |
| Implement Player movement and respawn behaviour | Laurie | Player implementation in `src/entities.py` | Completed |
| Implement Ghost class and behaviour | Both | Ghost implementation in `src/entities.py` | Completed later on 2026-11-16 |

**Entity and Player implementation evidence:**

- Entity and Player implementations completed.
- Entity tests: 24 test cases passed.
- Player tests: 15 test cases passed.
- Total: 39 test cases passed.
- `make lint`: Passed.
- `make lint-strict`: Passed.
- Implementation and test changes committed and pushed.

### Day 4 — 2026-11-11: Movement and Ghost Behaviour

**Status: Completed with schedule adjustments**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement Player movement and wall collision checks | Laurie | Functional Player movement | Completed |
| Implement Ghost movement and behaviour | Both | Functional Ghost behaviour | Completed on 2026-11-16 |
| Complete Entity and Player unit tests | Laurie | Tested entity mechanics | Completed |
| Test interactions between entities and maze data | Both | Verified entity and maze interactions | Completed |
| Complete maze generation and level configuration | Sara | Functional maze adapter | Completed |
| Integrate maze adapter with Entity and Player | Both | Compatible maze and entity interfaces | Completed |

### Day 5 — 2026-11-12: Core Game State

**Status: Completed later than planned**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement central game session management | Both | `src/game_state.py` | Completed on 2026-11-19 |
| Implement scoring and pellet collection | Both | Working scoring system | Completed on 2026-11-19 |
| Implement lives and timer management | Both | Working game state | Completed on 2026-11-19 to 2026-11-21 |
| Implement collision handling | Both | Collision mechanics | Completed on 2026-11-19 to 2026-11-21 |

### Day 6 — 2026-11-13: Game Mechanics and Progression

**Status: Completed later than planned**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement level progression | Both | Level progression | Completed |
| Implement super pellets and their effects | Both | Super pellet mechanics | Completed |
| Implement cheat modes | Both | Working cheat modes | Completed on 2026-11-21 |
| Integrate game state with entities and maze generation | Both | Integrated core gameplay | Completed |
| Test core gameplay mechanics | Both | Verified game logic | Completed |

### Day 7 — 2026-11-14: Pygame Interface

**Status: Completed later than planned**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement main menu and navigation | Laurie | Main menu | Completed on 2026-11-23 |
| Implement maze and entity rendering | Laurie | Visible gameplay | Completed on 2026-11-23 |
| Implement HUD for score, lives and timer | Laurie | Game information display | Completed on 2026-11-23 |
| Implement controls and instructions screen | Both | Playable interface and instructions | Completed on 2026-11-23 |

### Day 8 — 2026-11-15: Interface Completion

**Status: Completed later than planned**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement pause functionality | Sara | Pause menu | Completed on 2026-11-23 |
| Implement game-over and victory screens | Sara | End screens | Completed on 2026-11-24 |
| Integrate player name input and highscore system | Both | Highscore integration | Completed on 2026-11-24 |
| Test complete game flow | Both | Integrated game flow | Completed |

### Day 9 — 2026-11-16: Integration and Quality Assurance

**Status: In Progress / Continued through 2026-11-24**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Test implemented features | Both, primarily Laurie | Acceptance test results | In Progress |
| Fix integration issues and discovered bugs | Both | Bug fixes | Completed throughout development |
| Run Flake8 and Mypy checks | Both | Code quality verification | Completed |
| Run unit tests and additional edge-case tests | Laurie primarily | Automated test coverage | Completed throughout development |
| Prepare the packaging solution | Both | Packaging solution | Pending |

### Day 10 — 2026-11-17: Finalization, Evaluation Preparation and Buffer

**Status: Extended beyond the original schedule**

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Complete and verify the distributable package | Both | Functional game package | Pending |
| Finalize README and project documentation | Both | Updated documentation | In Progress |
| Complete acceptance testing | Both | Final acceptance test results | In Progress |
| Perform final bug fixes and regression testing | Both | Verified final build | In Progress |
| Prepare for project evaluation | Both | Evaluation-ready project | Pending |

## Actual Development Milestones

The following milestones were completed after the original ten-day schedule.

### 2026-11-16 — Ghost AI

- Implemented Ghost movement and autonomous behaviour.
- Added chase behaviour when ghosts are dangerous.
- Added fleeing behaviour when ghosts are edible.
- Implemented corner respawn behaviour.
- Evidence: `7590191`.

### 2026-11-19 — Game Session and Maze Integration

- Implemented the central `GameSession` controller.
- Added level management, scoring and pellet collection.
- Added ghost collision and life handling.
- Corrected reciprocal wall handling during maze traversal.
- Improved randomized pellet placement for zero seeds.
- Evidence: `bcb6277`, `07f99ad`, `49883fd`.

### 2026-11-20 to 2026-11-22 — Testing and Cheat Mode

- Expanded automated tests for game sessions, scoring, collisions and level progression.
- Added tests for Ghost AI, timers and pause conditions.
- Tested large delta-time updates.
- Implemented cheat mode features.
- Expanded configuration, highscore and maze adapter test coverage.
- Evidence: `b8f1f5b`, `30465d7` and associated test commits.

### 2026-11-23 — Pygame Interface

- Created the Pygame application foundation.
- Implemented the main menu, highscore and instructions screens.
- Added maze, player and ghost rendering.
- Implemented the HUD.
- Added the main event loop, keyboard controls and screen dispatch.
- Integrated the CLI entry point and configuration error handling.
- Implemented pause menu navigation.
- Evidence: `fcfa2c1`, `43c46e0`, `b50b844`, `e544197`, `123b37c`, `7e3d206`, `bbcbb44`, `9fab318`.

### 2026-11-24 — End Screens and Final Validation

- Implemented game-over and victory screens.
- Integrated highscore name input.
- Expanded gameplay, configuration, cheat mode and UI test coverage.
- Added validation for generated maze data.
- Corrected Makefile run and debug commands.
- Updated the README against the project subject.
- Evidence: `14a1fd1`, `452ae3e`, `d090829`, `0984541`, `719a22e`, `8dcdc7d`, `d40b23e`.

### 2026-11-25 — Packaging, Distribution, and Finalization

- Added standalone Linux x86_64 packaging script (`build_linux.sh`) using PyInstaller.
- Set up automated Linux package builds via GitHub Actions and published the build on itch.io.
- Completed PEP 257 module docstrings and cleaned up `src/__init__.py`.
- Finalized `README.md` and all `docs/project_management/` documents.

## Milestone Completion Criteria

A milestone is considered complete when its planned deliverables have been implemented, reviewed and verified where applicable.

| Milestone | Completion Criteria |
|---|---|
| M1 | Project structure and development environment are ready |
| M2 | Configuration and highscore modules work and pass their tests |
| M3 | Maze generation, maze adapter integration and entity movement work correctly |
| M4 | Core gameplay mechanics and level progression work |
| M5 | All required game screens and user interactions are implemented |
| M6 | The game passes final acceptance testing and is packaged and documented |

## Schedule Adjustments and Lessons Learned

The original development schedule covered ten implementation days, from 8 to 17 November 2026. The actual development period extended to 24 November.

The main reasons for the schedule adjustment were:

- Integration of the maze, entities and game session required additional implementation and testing.
- Ghost AI and gameplay edge cases needed more development time.
- Automated test coverage was expanded throughout development.
- The Pygame interface and end screens were implemented after the original planned dates.
- Additional integration fixes and validation were needed before finalization.

The team continued to prioritize functional implementation, integration and testing rather than treating the original deadlines as fixed completion dates.

Testing was primarily carried out by `lmatthes`, with both team members participating in debugging and fixing issues. Responsibilities were adjusted as the project developed.

The remaining time is allocated to completing packaging, final acceptance testing and submission documentation.