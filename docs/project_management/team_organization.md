# Team Organization

This document describes the team structure, division of responsibilities and collaboration process for the Pac-Man project.

## 1. Team Members

The project is developed by two team members:

- `lmatthes`
- `sabo-gla`

## 2. Division of Responsibilities

Responsibilities are initially divided by module to allow both team members to work independently where possible.

| Team Member | Primary Responsibilities | Secondary / Review Role |
|---|---|---|
| **`lmatthes`** | Highscore system (`src/highscore.py`) | Review of the configuration module |
| **`sabo-gla`** | Configuration loader (`src/config.py`) | Review of the highscore module |
| **Both** | Project setup, shared module interfaces, integration, testing and documentation | Code reviews and technical decisions |

Additional responsibilities will be agreed upon as development progresses.

## 3. Decision-Making Process

- Both team members discuss technical decisions before implementation.
- Shared module interfaces and data formats are agreed upon before developing dependent components.
- Changes to agreed interfaces are discussed together.
- Both team members participate in important architectural decisions.

## 4. Collaboration and Code Review

- Each team member is primarily responsible for their assigned modules.
- Both team members review code and provide feedback.
- Features are implemented and committed incrementally.
- Code quality is checked using Flake8 and Mypy.
- Integration issues are discussed and resolved together.

## 5. Responsibility Updates

The division of responsibilities may change as the project develops. Additional assignments and changes will be documented here to reflect the actual contributions of both team members.