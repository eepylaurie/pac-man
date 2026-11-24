# Risk Analysis

## 1. Introduction

This document identifies potential risks that could affect the development, integration, testing and delivery of the Pac-Man project.

Each risk is assessed based on its likelihood and potential impact. Mitigation strategies are defined to reduce the probability of risks occurring and minimize their consequences.

The risk analysis was created during the planning phase and updated as development progressed. It records both the initially identified risks and their actual impact on the project.

## 2. Identified Risks

The following risks were identified during the planning phase:

| ID | Risk | Description |
|---|---|---|
| R1 | Schedule delays | The planned 10-day development period may not be sufficient to complete all required features, testing and packaging. |
| R2 | Integration issues | Independently developed modules may have incompatible interfaces or assumptions, making integration more difficult. |
| R3 | External dependency issues | Unexpected behaviour or compatibility problems with the provided MazeGenerator package may affect maze generation. |
| R4 | Technical complexity | Implementing movement, ghost behaviour, collision detection and level progression may require more time than anticipated. |
| R5 | Data handling errors | Missing, corrupted or invalid configuration and highscore files may cause unexpected behaviour. |
| R6 | Insufficient testing | Limited testing time may allow bugs or edge cases to remain undiscovered. |
| R7 | Packaging problems | The packaged game may not work correctly in a clean environment or may be missing required dependencies. |
| R8 | Communication issues | Unclear responsibilities or insufficient communication may lead to duplicated work, delays or integration conflicts. |

## 3. Initial Risk Assessment

Each risk was initially assessed according to its likelihood of occurring and its potential impact on the project.

| ID | Risk | Likelihood | Impact | Initial Priority |
|---|---|---|---|---|
| R1 | Schedule delays | High | High | High |
| R2 | Integration issues | Medium | High | High |
| R3 | External dependency issues | Medium | High | High |
| R4 | Technical complexity | High | High | High |
| R5 | Data handling errors | Medium | Medium | Medium |
| R6 | Insufficient testing | Medium | High | High |
| R7 | Packaging problems | Medium | High | High |
| R8 | Communication issues | High | Medium | High |

The priority is determined by considering both likelihood and impact. Risks with high priority require particular attention during development.

## 4. Risk Mitigation Strategies

The following measures were used or planned to reduce the likelihood and impact of the identified risks.

| ID | Risk | Mitigation Strategy |
|---|---|---|
| R1 | Schedule delays | Prioritize mandatory requirements, review progress against the timeline regularly, communicate delays early and redistribute tasks if necessary. Reserve time for unexpected delays and final testing. |
| R2 | Integration issues | Agree on module interfaces and data formats before implementation. Integrate components incrementally and review each other's code. |
| R3 | External dependency issues | Inspect the provided MazeGenerator package early, test its behaviour and verify compatibility with the project environment. Use an adapter to isolate the external package interface from the rest of the game. |
| R4 | Technical complexity | Divide complex features into smaller tasks, implement them incrementally and test each component before integration. |
| R5 | Data handling errors | Validate configuration and highscore data, handle file errors and provide sensible defaults where appropriate. Add automated tests for invalid and missing data. |
| R6 | Insufficient testing | Test individual modules throughout development, perform integration tests and reserve time for the full acceptance test plan. Expand automated test coverage as issues are discovered. |
| R7 | Packaging problems | Test the packaged game in a clean environment and verify that all required files and dependencies are included. |
| R8 | Communication issues | Maintain regular communication, provide updates on assigned tasks, communicate delays or blockers early and agree on responsibilities and deadlines together. |

## 5. Risks Encountered and Actual Outcomes

The following table records how the identified risks affected the project during implementation.

| ID | Actual Outcome | Status |
|---|---|---|
| R1 | The original 10-day implementation schedule was exceeded. Development continued beyond the planned end date of 2026-11-17, with major implementation and integration work continuing through 2026-11-24. | Occurred |
| R2 | Integration required additional work to coordinate maze data, entities, game state and the Pygame interface. Interfaces and generated maze data were reviewed and validated during development. | Occurred; addressed |
| R3 | The provided MazeGenerator package required an adapter to integrate its output with the game's internal representation. Additional validation was added for generated maze data. | Addressed |
| R4 | Gameplay mechanics, Ghost AI, timers, collision handling and level progression required substantial implementation and testing. These features were developed incrementally and received additional automated test coverage. | Occurred; addressed |
| R5 | Invalid configuration data and file-handling edge cases required additional validation and error handling. Tests were added for these cases. | Addressed |
| R6 | Testing remained an ongoing activity throughout development. Additional tests were added for gameplay, configuration, highscore handling, maze generation and UI behaviour. | Mitigated; final acceptance testing pending |
| R7 | Final packaging has not yet been completed and verified in a clean environment. | Open |
| R8 | Responsibilities evolved during development as implementation and integration tasks increased. The team continued coordinating work and sharing debugging and integration tasks. | Managed |

## 6. Risk Monitoring and Remaining Actions

The risk analysis is reviewed alongside the project timeline, progress tracking and acceptance test plan.

The remaining actions are:

- Complete and verify the distributable game package.
- Test the package in a clean environment.
- Complete the acceptance test plan.
- Perform final regression testing after packaging.
- Document any remaining issues and their resolution.
- Confirm that all required project deliverables are included in the repository.

The main risks encountered during development were schedule delays, technical complexity and integration work. These were managed through incremental implementation, additional testing and adjustments to the original schedule.

Packaging and final acceptance testing remain important outstanding activities and must be completed before the project is considered ready for submission.