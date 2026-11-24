# Blockers and Conflicts

This document records blockers, technical conflicts and significant issues encountered during the development of the Pac-Man project.

Each issue is documented together with its impact, resolution and current status. The document also records issues that required additional implementation or testing time, even when they did not completely stop development.

## 1. Issue Tracking

| ID | Date | Issue | Impact | Resolution | Status |
|---|---|---|---|---|---|
| B1 | 2026-11-12 | Invalid UTF-8 in configuration files | Invalidly encoded configuration files could cause loading errors instead of being handled cleanly. | Added explicit handling for invalid UTF-8 and tests covering the error case. | Resolved |
| B2 | 2026-11-12 | First-level seed was not guaranteed to be deterministic | The first maze could differ between runs, making the required predictable starting level unreliable. | Enforced a fixed seed for the first level and added supporting tests. | Resolved |
| B3 | 2026-11-12 | Maze traversal did not fully account for reciprocal walls | Pathfinding could treat a passage as accessible when the corresponding wall information did not permit traversal. | Corrected traversal to respect reciprocal wall information and added pathfinding tests. | Resolved |
| B4 | 2026-11-16 – 2026-11-21 | Ghost AI and gameplay mechanics required additional implementation and testing | Ghost behaviour, collision handling, timers and level progression required more development time than originally planned. | Implemented the mechanics incrementally and expanded automated test coverage for movement, collisions, timers and progression. | Resolved |
| B5 | 2026-11-19 | Zero seed did not produce randomized pellet placement | Using a zero seed could result in unintended deterministic pellet placement. | Corrected the randomization behaviour and added tests. | Resolved |
| B6 | 2026-11-22 – 2026-11-24 | Generated maze data required additional validation | Unexpected or invalid generator output could cause problems when integrating generated mazes into the game. | Expanded maze adapter validation and added tests for invalid generated cell values and edge cases. | Resolved |
| B7 | 2026-11-23 – 2026-11-24 | Game interface and application integration took longer than planned | Rendering, event handling, screen navigation, CLI integration and end screens extended the original schedule. | Implemented and integrated the interface incrementally, followed by additional testing and corrections. | Resolved |
| B8 | 2026-11-08 – 2026-11-24 | Original development schedule was exceeded | The planned 10-day implementation period was insufficient for all implementation, integration and testing tasks. | Adjusted the schedule, prioritized required functionality and continued development through 2026-11-24. | Managed; final work ongoing |
| B9 | 2026-11-24 | Final packaging and clean-environment verification remain outstanding | The project cannot be considered fully delivery-ready until the distributable package and its installation process have been verified. | Complete packaging and test the resulting build in a clean environment. | Open |

## 2. Issue Resolution Process

When a blocker or significant technical issue occurs, the team follows this process:

1. Describe the issue and identify its cause.
2. Assess its impact on development and the affected components.
3. Discuss possible solutions with the team.
4. Agree on and implement a resolution.
5. Add or update tests where appropriate.
6. Document the outcome and update the issue status.

Issues are addressed incrementally so that problems can be isolated and corrected without unnecessarily affecting unrelated components.

## 3. Technical Conflicts and Team Collaboration

No significant interpersonal conflicts between team members were formally reported.

Some technical integration issues arose because independently developed components needed to work together. These were addressed through coordination of module interfaces, shared debugging and incremental integration.

Responsibilities were adjusted during development as implementation and testing requirements changed. Both team members contributed to resolving issues and integrating the game, with most testing carried out by `lmatthes`.

## 4. Current Status

The previously identified implementation issues have been resolved through code changes, validation and additional automated tests.

The main remaining items are:

- Complete the distributable package.
- Verify the package in a clean environment.
- Finish the acceptance test plan.
- Perform final regression testing.
- Confirm that all required submission files are present.

The issue log will be updated if additional blockers or significant problems arise during finalization.