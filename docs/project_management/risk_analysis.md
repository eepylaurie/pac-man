# Risk Analysis

## 1. Introduction

This document identifies potential risks that could affect the development, integration, testing and delivery of the Pac-Man project.

Each risk is assessed based on its likelihood and potential impact on the project. Mitigation strategies are defined to reduce the probability of these risks occurring and minimize their consequences.

The risk analysis will be reviewed and updated throughout the development process as new risks are identified or existing risks change.

## 2. Identified Risks

The following risks have been identified during the planning phase:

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

## 3. Risk Assessment

Each identified risk is assessed according to its likelihood of occurring and its potential impact on the project.

| ID | Risk | Likelihood | Impact | Priority |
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

The following measures will be used to reduce the likelihood and impact of the identified risks.

| ID | Risk | Mitigation Strategy |
|---|---|---|
| R1 | Schedule delays | Prioritize mandatory requirements, review progress against the timeline regularly, communicate delays early and redistribute tasks if necessary. Reserve time for unexpected delays and final testing. |
| R2 | Integration issues | Agree on module interfaces and data formats before implementation. Integrate components incrementally and review each other's code. |
| R3 | External dependency issues | Inspect the provided MazeGenerator package early, test its behaviour and verify compatibility with the project environment. |
| R4 | Technical complexity | Divide complex features into smaller tasks, implement them incrementally and test each component before integration. |
| R5 | Data handling errors | Validate configuration and highscore data, handle file errors and provide sensible defaults where appropriate. |
| R6 | Insufficient testing | Test individual modules throughout development, perform integration tests and reserve time for the full acceptance test plan. |
| R7 | Packaging problems | Test the packaged game in a clean environment and verify that all required files and dependencies are included. |
| R8 | Communication issues | Maintain regular communication, provide updates on assigned tasks, communicate delays or blockers early and agree on responsibilities and deadlines together. |

## 5. Risk Monitoring

The risk analysis will be reviewed regularly throughout the development process.

- Review identified risks during team discussions.
- Update likelihood and impact assessments when project circumstances change.
- Add newly discovered risks when necessary.
- Document any risks that occur and the actions taken to resolve them.
- Update mitigation strategies if existing measures prove insufficient.

The risk analysis will be used alongside the project timeline and progress tracking document to monitor potential delays and development issues.