# ♡ pac-man project — bestie onboarding guide ♡

*୨୧ a little guide for us to build pac-man together! ୨୧*

Hiii! Welcome to our little Pac-Man project! ♡

I prepared most of the project setup and documentation today, so we can start coding tomorrow without having to figure everything out from scratch.

This guide explains:

- What has already been done.
- Where everything is.
- What our documentation is for.
- Who is working on what.
- What we need to do together tomorrow.

**Don't worry about remembering everything!** We can always come back to this guide. You don't have to understand the entire project today. One thing at a time! (˶ᵔ ᵕ ᵔ˶)

---

## ♡ 1. what happened today?

Today was our preparation day. I focused on setting up the repository and organising the project before we start implementing the actual game.

### Project setup

- [x] Created the GitHub repository.
- [x] Created the initial project structure.
- [x] Configured Python and project dependencies.
- [x] Added the provided MazeGenerator package.
- [x] Created the Makefile.
- [x] Created the application entry point.
- [x] Set up Flake8 and Mypy.
- [x] Created the initial README.

### Project documentation

- [x] Project analysis.
- [x] Development timeline.
- [x] Team organisation.
- [x] Progress tracking.
- [x] Risk analysis.
- [x] Acceptance test plan.
- [x] Blocker and conflict tracking.
- [x] Project management index.

**Important:** We have prepared the foundation, but we have NOT started implementing the actual game yet.

---

## ♡ 2. getting familiar with the repository

This is what our repository currently looks like:

```text
pac-man/
│
├── pac-man.py
├── Makefile
├── README.md
├── pyproject.toml
├── uv.lock
├── .gitignore
│
├── mazegenerator-2.1.0-py3-none-any.whl
│
├── src/
│   └── __init__.py
│
└── docs/
    └── project_management/
        ├── README.md
        ├── project_analysis.md
        ├── timeline.md
        ├── team_organization.md
        ├── progress_tracking.md
        ├── risk_analysis.md
        ├── blockers_and_conflicts.md
        └── acceptance_test_plan.md
```

### What are the important files?

| File | What it does |
|---|---|
| `pac-man.py` | Starts our application. |
| `src/` | Where our Python code will live. |
| `Makefile` | Contains shortcuts for common commands. |
| `pyproject.toml` | Defines our project and dependencies. |
| `uv.lock` | Keeps dependency versions consistent. |
| `README.md` | Explains the project to other people. |
| `docs/` | Contains our planning and documentation. |

You don't need to memorise these. Just know where to find them. ♡

### What are our tools?

| Tool | Simple explanation |
|---|---|
| Python | The language we use to build the game. |
| pygame-ce | Lets us create the game window, graphics and controls. |
| MazeGenerator | The provided package that generates our mazes. |
| uv | Installs and manages our Python dependencies. |
| Flake8 | Checks our code style. |
| Mypy | Checks our type hints. |
| pytest | Runs our tests. |

---

## ♡ 3. our documentation — where do I look?

All our planning documents are inside:

`docs/project_management/`

You might be wondering why there are so many files. Don't panic! Each one has one specific purpose.

### ୨୧ Project Analysis

**File:** `project_analysis.md`

Think of this as our project explanation.

It tells us:

- What we are building.
- Which technologies we chose.
- Why we chose them.
- How we currently plan to structure the game.

**When do we use it?**

When we need to understand or review an architectural decision.

### ୨୧ Timeline

**File:** `timeline.md`

Our 10-day development schedule.

It tells us what we plan to work on each day, from 8 November to 17 November.

It includes milestones for:

- Project setup and design.
- Configuration and highscore modules.
- Maze generation and entities.
- Core game mechanics.
- Graphical interface.
- Testing and packaging.

**When do we use it?**

At the beginning of each work session to see what we're supposed to focus on.

### ୨୧ Team Organization

**File:** `team_organization.md`

This explains who is responsible for what.

Our current division:

| Person | Main task |
|---|---|
| Sara ♡ | Configuration system |
| Laurie ♡ | Highscore system |
| Both | Integration, testing and the rest of the game |

**When do we use it?**

When we need to check responsibilities or agree on changes.

### ୨୧ Progress Tracking

**File:** `progress_tracking.md`

Our project diary!

It records:

- What we finished.
- What we tested.
- Which milestones we reached.
- What we need to do next.

**When do we use it?**

Whenever we finish something important.

Only mark something as completed when it is actually done.

### ୨୧ Risk Analysis

**File:** `risk_analysis.md`

This is our list of things that could potentially go wrong.

For example:

- We run out of time.
- Our modules don't work together.
- The maze generator behaves unexpectedly.
- We encounter packaging problems.

It also describes how we can prevent or handle these problems.

**When do we use it?**

When a risk appears or our plans need to change.

### ୨୧ Blockers and Conflicts

**File:** `blockers_and_conflicts.md`

This is our problem-solving log.

If something stops us from progressing, we write it down.

For example:

- A function doesn't behave as expected.
- A dependency causes an error.
- Our modules expect different data.
- We cannot agree on an implementation.

We record the problem and how we solved it.

### ୨୧ Acceptance Test Plan

**File:** `acceptance_test_plan.md`

This is our big testing checklist.

It contains the requirements from the project subject, translated into things we can actually test.

For example:

- Does Pac-Man move in all four directions?
- Do walls block movement?
- Do ghosts chase Pac-Man?
- Does the score increase?
- Does the highscore system save correctly?
- Does the packaged game launch?

**When do we use it?**

When testing individual features and preparing for evaluation.

A test is only marked as passed after we've actually tested it.

### ୨୧ Project Management README

**File:** `README.md` inside `docs/project_management/`

This is simply the index that links to all the documents above.

If you forget where something is, start here!

---

## ♡ 4. how we're dividing the coding work

For the beginning, we're each taking responsibility for one independent module.

### Sara — `src/config.py`

**Configuration loader**

The configuration file lets us customise game settings without changing Python code.

For example, it might contain:

- Window dimensions.
- Player speed.
- Ghost speed.
- Starting lives.
- Level timer.
- Highscore filename.

Sara's module will:

1. Read the JSON configuration file.
2. Handle lines beginning with `#` as comments.
3. Check whether the values are valid.
4. Use safe default values when settings are missing or invalid.
5. Return the configuration to the rest of the application.

### Laurie — `src/highscore.py`

**Highscore system**

The highscore system stores player results so they remain available after closing the game.

It will:

1. Load existing highscores from a JSON file.
2. Handle missing or corrupted files.
3. Validate player names and scores.
4. Sort scores from highest to lowest.
5. Keep only the top 10.
6. Save the updated list.

### Tiny but important detail!

Our modules need to communicate with each other later.

That's why we need to agree on the structure of our data and the functions we expose **before coding independently**.

We will do that together tomorrow. ♡

---

## ♡ 5. tomorrow's plan — 8 november

Our first implementation session should be about getting our two modules started.

We don't need to rush straight into coding.

### Day 1 — setup and interfaces

**Step 1: Agree on `config.json`**

Decide:

- Which settings do we need?
- What should they be called?
- What are their default values?
- What happens when a value is invalid?

**Step 2: Agree on `highscores.json`**

Decide:

- How is a highscore entry represented?
- Which fields does each entry contain?
- How are scores sorted?
- How are player names validated?

**Step 3: Define our functions**

Agree on what functions each module provides and what they return.

For example:

- How does the rest of the application load configuration?
- What does the configuration loader return?
- How does the application load highscores?
- How do we submit and save a new score?

**Step 4: Agree on tests**

Decide where our tests go and how we run them.

We should test normal cases, invalid input and edge cases from the beginning.

**Step 5: Start coding!**

- Sara works on `config.py`.
- Laurie works on `highscore.py`.
- Both write tests for their modules.

### What should we have by the end of the session?

- [ ] Agreed configuration structure.
- [ ] Agreed highscore structure.
- [ ] Agreed function signatures.
- [ ] Test organisation decided.
- [ ] Both modules started.
- [ ] Initial tests written.

That's enough for our first day!

---

## ♡ 6. useful commands

We already have a Makefile, so we don't need to remember long commands.

| Command | Meaning |
|---|---|
| `make install` | Install dependencies. |
| `make run` | Start the application. |
| `make debug` | Start the debugger. |
| `make clean` | Remove generated files and caches. |
| `make lint` | Check code style and types. |
| `make lint-strict` | Run stricter type checks. |

### Our basic Git routine

When you've made changes:

```bash
git status
git add <your-files>
git diff --cached
git commit -m "feat: describe your change"
git push
```

A few reminders:

- `git status` shows what changed.
- `git add` selects the files for your commit.
- `git diff --cached` lets you review what you're about to commit.
- `git commit` saves the changes in Git history.
- `git push` sends your commits to GitHub.

We should commit regularly and use messages that explain what changed.

---

## ♡ 7. things we still need to decide

Not everything is final yet, and that's completely okay!

Here are the things we should discuss together as we develop:

- [ ] Exact JSON structures.
- [ ] Function signatures for our modules.
- [ ] How we organise tests.
- [ ] Responsibilities for the remaining modules.
- [ ] Which cheat features we want to implement.
- [ ] Exact behaviour of the provided MazeGenerator.
- [ ] How we will package and distribute the finished game.

We don't need to solve all of these tomorrow. We'll handle them when they're relevant.

---

## ♡ 8. little reminders

୨୧ We are building this together, so communicate when something is unclear.

୨୧ Ask questions before making assumptions about shared code.

୨୧ Test small pieces instead of waiting until everything is finished.

୨୧ Keep documentation updated when we make important decisions.

୨୧ Don't be afraid to ask for a code review.

୨୧ We don't have to do everything at once. One task at a time!

---

*made with ♡ for our little pac-man adventure*

(づ｡•́‿•̀｡)づ good luck, bestie!!