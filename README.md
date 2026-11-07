*This project has been created as part of the 42 curriculum by lmatthes and sabo-gla.*

# Pac-Man

## Description

## Features

## Installation

### Requirements

- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/) for dependency management
- Git

### Setup

Clone the repository:

``` bash
git clone <repository-url>
cd pac-man
```

Install the project dependencies and development tools:

``` bash
make install
```

## Instructions

### Running the game

Start the application:

``` bash
make run
```

The application currently runs a temporary placeholder while game development is in progress.

### Controls

### Makefile commands

| Command | Description |
| ------- | ----------- |
| `make install` | Install project and development dependencies. |
| `make run` | Run the application. |
| `make debug` | Run the application using Python's debugger. |
| `make clean` | Remove generated files and caches. |
| `make lint` | Run Flake8 and Mypy checks. |
| `make lint-strict` | Run Flake8 and strict Mypy checks. |

## Configuration

## Highscore System

## Maze Generation

## Implementation

The project is developed using:

- **Python 3.10+** – Programming language.
- **pygame-ce** – Game development library.
- **mazegenerator 2.1.0** – Maze generation package.
- **uv** – Dependency and environment management.
- **Flake8** – Code linting.
- **Mypy** – Static type checking.
- **pytest** – Testing framework.

Project metadata and dependencies are defined in `pyproject.toml`.
Resolved dependency versions are recorded in `uv.lock`.

## General Software Architecture

The current project architecture is:

``` text
pac-man/
├── .gitignore
├── Makefile
├── mazegenerator-2.1.0-py3-none-any.whl
├── pac-man.py
├── pyproject.toml
├── README.md
├── uv.lock
└── src/
    └── __init__.py
```

The application currently has a minimal entry point in `pac-man.py` and a temporary `main()` function in `src/__init__.py`.

## Project Management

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