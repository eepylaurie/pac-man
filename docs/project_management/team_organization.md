# Team Organization

This document describes the team structure, division of responsibilities and collaboration process for the Pac-Man project.

## 1. Team Members

The project was developed by two team members:

- `lmatthes`
- `sabo-gla`

## 2. Division of Responsibilities

Responsibilities were initially divided by module, with additional work shared as development progressed.

| Team Member | Main Responsibilities |
|---|---|
| **`lmatthes`** | Highscore system (`src/highscore.py`), UI implementation (`src/ui.py`), gameplay implementation, integration, and most of the testing |
| **`sabo-gla`** | Configuration loader (`src/config.py`), pause, game-over and victory screen implementation, and CLI integration |
| **Both** | Project setup, shared interfaces, debugging, fixing issues, code reviews, and documentation |

Although responsibilities were initially divided by module, both team members contributed to the overall implementation and integration of the game.

## 3. Decision-Making Process

- Technical decisions were discussed between both team members.
- Shared module interfaces and data formats were coordinated before integration.
- Changes to agreed interfaces were discussed together.
- Both team members contributed to important architectural decisions.

## 4. Collaboration and Code Review

- Each team member primarily implemented their assigned components.
- Both team members participated in debugging and resolving integration issues.
- `lmatthes` performed most of the project testing, including automated tests and manual verification.
- Both team members contributed to fixing issues identified during development.
- Features were implemented and committed incrementally.
- Code quality was checked using Flake8 and Mypy.
- Changes were shared through the GitHub repository.
- Team members communicated about implementation progress and blockers.

## 5. Responsibility Updates

The initial division of responsibilities evolved during development. Work was adjusted as new implementation and integration tasks arose. Testing, debugging and integration became shared parts of the development process, with most testing carried out by `lmatthes`.