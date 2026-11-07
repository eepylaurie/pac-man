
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
| M1: Setup and Design | Repository setup, dependencies, project structure and technical design | 2026-11-07 | Partially completed |
| M2: Data and Configuration | Configuration parser, highscore persistence and unit tests | 2026-11-08 – 2026-11-09 | Planned |
| M3: Maze and Entities | Maze generation, entity classes, player movement and ghost behaviour | 2026-11-10 – 2026-11-11 | Planned |
| M4: Core Game Loop | Game state, scoring, lives, timers, collisions and level progression | 2026-11-12 – 2026-11-13 | Planned |
| M5: Pygame Interface | Menus, game rendering, HUD, pause and end screens | 2026-11-14 – 2026-11-15 | Planned |
| M6: QA and Packaging | Integration, acceptance testing, bug fixing, packaging and final documentation | 2026-11-16 – 2026-11-17 | Planned |

## Detailed Development Schedule

### Preparation — 2026-11-07

**Status: Completed**

| Task | Responsibility | Deliverable |
|---|---|---|
| Create project repository and initial structure | Both | Project repository |
| Configure `.gitignore` and project metadata | Both | `.gitignore`, `pyproject.toml` |
| Add dependencies and generate lockfile | Both | `uv.lock` |
| Configure Makefile commands | Both | `Makefile` |
| Create application entry point | Both | `pac-man.py`, `src/__init__.py` |
| Create README structure and document initial project setup | Both | `README.md` |
| Configure and verify development environment | Both | Working development setup |

### Day 1 — 2026-11-08: Data Module Foundations

| Task | Responsibility | Deliverable |
|---|---|---|
| Agree on module interfaces and JSON data formats | Both | Agreed module specifications |
| Implement configuration loading and comment handling | Sara | `src/config.py` |
| Implement highscore loading and saving | Laurie | `src/highscore.py` |
| Define validation and error-handling behaviour | Both | Agreed validation rules |

### Day 2 — 2026-11-09: Data Modules and Unit Tests

| Task | Responsibility | Deliverable |
|---|---|---|
| Complete configuration validation and default handling | Sara | Completed configuration module |
| Complete highscore validation, sorting and name sanitization | Laurie | Completed highscore module |
| Write unit tests for both modules | Both | Tests for configuration and highscore |
| Review module interfaces and test edge cases | Both | Reviewed and tested modules |

### Day 3 — 2026-11-10: Maze and Entity Foundations

| Task | Responsibility | Deliverable |
|---|---|---|
| Inspect the provided MazeGenerator API | Both | Confirmed API usage |
| Implement the maze adapter | To be assigned | `src/maze_adapter.py` |
| Create the base Entity class | To be assigned | Entity foundation |
| Implement Player and Ghost classes | To be assigned | `src/entities.py` |

### Day 4 — 2026-11-11: Movement and Ghost Behaviour

| Task | Responsibility | Deliverable |
|---|---|---|
| Implement player movement and wall collision checks | Both | Functional player movement |
| Implement ghost movement and behaviour | Both | Functional ghost behaviour |
| Test entity interactions and movement restrictions | Both | Tested entity mechanics |
| Verify maze generation and level configuration | Both | Working maze integration |

### Day 5 — 2026-11-12: Core Game State

| Task | Responsibility | Deliverable |
|---|---|---|
| Implement central game session management | Both | `src/game_state.py` |
| Implement scoring and pellet collection | Both | Working scoring system |
| Implement lives and timer management | Both | Working game state |
| Implement collision handling | Both | Collision mechanics |

### Day 6 — 2026-11-13: Game Mechanics and Progression

| Task | Responsibility | Deliverable |
|---|---|---|
| Implement level progression | Both | Ten-level progression |
| Implement super pellets and their effects | Both | Super pellet mechanics |
| Implement cheat modes | Both | Working cheat modes |
| Integrate game state with entities and maze generation | Both | Integrated core gameplay |
| Test core gameplay mechanics | Both | Verified game logic |

### Day 7 — 2026-11-14: Pygame Interface

| Task | Responsibility | Deliverable |
|---|---|---|
| Implement main menu and navigation | Both | Main menu |
| Implement maze and entity rendering | Both | Visible gameplay |
| Implement HUD for score, lives and timer | Both | Game information display |
| Implement controls and instructions screen | Both | Playable interface |

### Day 8 — 2026-11-15: Interface Completion

| Task | Responsibility | Deliverable |
|---|---|---|
| Implement pause functionality | Both | Pause screen |
| Implement game-over and victory screens | Both | End screens |
| Integrate player name input and highscore system | Both | Highscore integration |
| Test complete game flow | Both | Playable game from start to finish |

### Day 9 — 2026-11-16: Integration and Quality Assurance

| Task | Responsibility | Deliverable |
|---|---|---|
| Test all implemented features | Both | Acceptance test results |
| Fix integration issues and discovered bugs | Both | Bug fixes |
| Run Flake8 and Mypy checks | Both | Code quality verification |
| Run unit tests and additional edge-case tests | Both | Test results |
| Prepare the packaging solution | Both | Packaging draft |

### Day 10 — 2026-11-17: Finalization, Evaluation Preparation and Buffer

| Task | Responsibility | Deliverable |
|---|---|---|
| Complete and verify the distributable package | Both | Functional game package |
| Finalize README and project documentation | Both | Complete documentation |
| Complete acceptance testing | Both | Final acceptance test results |
| Perform final bug fixes and regression testing | Both | Verified final build |
| Prepare for project evaluation | Both | Evaluation-ready project |

## Milestone Completion Criteria

A milestone is considered complete when its planned deliverables have been implemented, reviewed and verified where applicable.

| Milestone | Completion Criteria |
|---|---|
| M1 | Project structure and development environment are ready |
| M2 | Configuration and highscore modules work and pass their tests |
| M3 | Maze generation and entity movement work correctly |
| M4 | Core gameplay mechanics and level progression work |
| M5 | All required game screens and user interactions are implemented |
| M6 | The game passes acceptance testing and is packaged and documented |

## Schedule Adjustments

The schedule represents the initial development plan. Actual progress, delays and changes will be documented in `progress_tracking.md`.

If tasks take longer than expected, the team will review priorities and adjust the remaining schedule. Time reserved for finalization can also be used to resolve unexpected issues.
