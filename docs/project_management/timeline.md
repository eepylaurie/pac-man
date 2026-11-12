# Project Timeline

This document outlines the planned development schedule, milestones, responsibilities and expected deliverables for the Pac-Man project.

## Project Overview

| Detail | Description |
|---|---|
| Project | Pac-Man |
| Team members | `lmatthes` and `sabo-gla` |
| Preparation completed | 2026-11-07 |
| Planned implementation period | 2026-11-08 to 2026-11-17 |
| Planned duration | 10 days |

The project is divided into six milestones. Tasks are distributed between both team members to allow parallel development where possible, followed by integration and testing.

## Milestone Overview

| Milestone | Description | Planned Period | Status |
|---|---|---|---|
| M1: Setup and Design | Repository setup, dependencies, project structure and technical design | 2026-11-07 | Completed |
| M2: Data and Configuration | Configuration parser, highscore persistence and unit tests | 2026-11-08 – 2026-11-09 | Completed |
| M3: Maze and Entities | Maze generation, entity classes, player movement and ghost behaviour | 2026-11-10 – 2026-11-11 | In Progress |
| M4: Core Game Loop | Game state, scoring, lives, timers, collisions and level progression | 2026-11-12 – 2026-11-13 | Planned |
| M5: Pygame Interface | Menus, game rendering, HUD, pause and end screens | 2026-11-14 – 2026-11-15 | Planned |
| M6: QA and Packaging | Integration, acceptance testing, bug fixing, packaging and final documentation | 2026-11-16 – 2026-11-17 | Planned |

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

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Agree on module interfaces and JSON data formats | Both | Agreed module specifications | Partially Completed |
| Implement initial configuration loading and comment handling | Sara | Initial `src/config.py` | Completed |
| Implement highscore loading and saving | Laurie | `src/highscore.py` | Completed |
| Define validation and error-handling behaviour | Both | Agreed validation rules | Completed |

### Day 2 — 2026-11-09: Data Modules and Unit Tests

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Review and complete configuration validation and default handling | Laurie | Reviewed and corrected configuration module | Completed |
| Implement highscore validation, sorting and name sanitization | Laurie | Completed highscore module | Completed |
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

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Inspect the provided MazeGenerator API | Both | Confirmed API usage and maze data format | Completed |
| Develop the maze adapter | Sara | `src/maze_adapter.py` | In Progress |
| Review and test maze adapter | Both | Validated maze adapter | Pending |
| Create the base Entity class | Laurie | Entity foundation and movement logic | Completed |
| Implement Player movement and respawn behaviour | Laurie | Player implementation in `src/entities.py` | Completed |
| Implement Ghost class and behaviour | Sara | Ghost implementation in `src/entities.py` | Pending |

**Entity and Player implementation evidence:**

- Entity and Player implementations completed.
- Entity tests: 24 test cases passed.
- Player tests: 15 test cases passed.
- Total: 39 test cases passed.
- `make lint`: Passed.
- `make lint-strict`: Passed.
- Implementation and test changes committed and pushed.

### Day 4 — 2026-11-11: Movement and Ghost Behaviour

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement player movement and wall collision checks | Laurie | Functional player movement | Completed |
| Implement ghost movement and behaviour | Sara | Functional ghost behaviour | Pending |
| Complete Entity and Player unit tests | Laurie | Tested entity mechanics | Completed |
| Test interactions between entities and maze data | Both | Verified entity and maze interactions | Pending |
| Complete maze generation and level configuration | Sara | Functional maze adapter | Pending |
| Integrate the maze adapter with Entity and Player | Both | Compatible maze and entity interfaces | Pending |

### Day 5 — 2026-11-12: Core Game State

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement central game session management | Both | `src/game_state.py` | Planned |
| Implement scoring and pellet collection | Both | Working scoring system | Planned |
| Implement lives and timer management | Both | Working game state | Planned |
| Implement collision handling | Both | Collision mechanics | Planned |

### Day 6 — 2026-11-13: Game Mechanics and Progression

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement level progression | Both | Ten-level progression | Planned |
| Implement super pellets and their effects | Both | Super pellet mechanics | Planned |
| Implement cheat modes | Both | Working cheat modes | Planned |
| Integrate game state with entities and maze generation | Both | Integrated core gameplay | Planned |
| Test core gameplay mechanics | Both | Verified game logic | Planned |

### Day 7 — 2026-11-14: Pygame Interface

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement main menu and navigation | Both | Main menu | Planned |
| Implement maze and entity rendering | Both | Visible gameplay | Planned |
| Implement HUD for score, lives and timer | Both | Game information display | Planned |
| Implement controls and instructions screen | Both | Playable interface | Planned |

### Day 8 — 2026-11-15: Interface Completion

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Implement pause functionality | Both | Pause screen | Planned |
| Implement game-over and victory screens | Both | End screens | Planned |
| Integrate player name input and highscore system | Both | Highscore integration | Planned |
| Test complete game flow | Both | Playable game from start to finish | Planned |

### Day 9 — 2026-11-16: Integration and Quality Assurance

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Test all implemented features | Both | Acceptance test results | Planned |
| Fix integration issues and discovered bugs | Both | Bug fixes | Planned |
| Run Flake8 and Mypy checks | Both | Code quality verification | Planned |
| Run unit tests and additional edge-case tests | Both | Test results | Planned |
| Prepare the packaging solution | Both | Packaging draft | Planned |

### Day 10 — 2026-11-17: Finalization, Evaluation Preparation and Buffer

| Task | Responsibility | Deliverable | Status |
|---|---|---|---|
| Complete and verify the distributable package | Both | Functional game package | Planned |
| Finalize README and project documentation | Both | Complete documentation | Planned |
| Complete acceptance testing | Both | Final acceptance test results | Planned |
| Perform final bug fixes and regression testing | Both | Verified final build | Planned |
| Prepare for project evaluation | Both | Evaluation-ready project | Planned |

## Milestone Completion Criteria

A milestone is considered complete when its planned deliverables have been implemented, reviewed and verified where applicable.

| Milestone | Completion Criteria |
|---|---|
| M1 | Project structure and development environment are ready |
| M2 | Configuration and highscore modules work and pass their tests |
| M3 | Maze generation, maze adapter integration and entity movement work correctly |
| M4 | Core gameplay mechanics and level progression work |
| M5 | All required game screens and user interactions are implemented |
| M6 | The game passes acceptance testing and is packaged and documented |

## Schedule Adjustments

The schedule represents the initial development plan. Actual progress, delays and changes will be documented in `progress_tracking.md`.

If tasks take longer than expected, the team will review priorities and adjust the remaining schedule. Time reserved for finalization can also be used to resolve unexpected issues.

Milestone and task statuses will be updated as development progresses. Any changes to responsibilities, priorities or deadlines will be documented here.