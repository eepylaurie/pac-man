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
| R8 | Communication issues | Medium | Medium | Medium |

The priority is determined by considering both likelihood and impact. Risks with high priority require particular attention during development.

## 4. Risk Mitigation Strategies

The following measures will be used to reduce the likelihood and impact of the identified risks.

| ID | Mitigation Strategy |
|---|---|
| R1 | Prioritize mandatory requirements, follow the development timeline and reserve time for unexpected delays. |
| R2 | Agree on module interfaces and data formats before implementation. Integrate modules incrementally and review changes together. |
| R3 | Inspect the provided MazeGenerator package early and test its functionality before integrating it into the game. |
| R4 | Divide complex features into smaller tasks, implement them incrementally and test each component separately. |
| R5 | Validate configuration and highscore data, handle file-related exceptions and provide safe defaults where appropriate. |
| R6 | Test individual modules throughout development and perform acceptance testing against the project requirements. |
| R7 | Test the packaged game in a clean environment and verify that all required dependencies and files are included. |
| R8 | Maintain regular communication, clarify responsibilities and discuss technical decisions together. |

## 5. Risk Monitoring

The risk analysis will be reviewed regularly throughout the development process.

- Review identified risks during team discussions.
- Update likelihood and impact assessments when project circumstances change.
- Add newly discovered risks when necessary.
- Document any risks that occur and the actions taken to resolve them.
- Update mitigation strategies if existing measures prove insufficient.

The risk analysis will be used alongside the project timeline and progress tracking document to monitor potential delays and development issues.