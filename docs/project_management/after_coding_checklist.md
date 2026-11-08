# ♡ after coding — quick checklist ♡

*What to do when you finish a coding task (˶ᵔ ᵕ ᵔ˶)*

Don't worry, this is just a little routine to keep our project organised!

## ୨୧ Step 1 — Check your code

Before committing:

- [ ] Run your code or test the feature.
- [ ] Run relevant tests.
- [ ] Run `make lint`.
- [ ] Fix any errors you introduced.
- [ ] Check your changes with `git status`.

## ୨୧ Step 2 — Update the project management documents

You don't need to update every document after every coding task!

| Document | What to do |
|---|---|
| `progress_tracking.md` | **Update when a meaningful task is completed.** Add what you implemented and how you verified it. |
| `timeline.md` | Update if a task was delayed, moved or completed differently than planned. |
| `blockers_and_conflicts.md` | Add an entry if you encountered a significant problem or blocker. |
| `acceptance_test_plan.md` | Record the result when you test a requirement. Use Passed, Failed, Blocked or Not tested. |
| `project_analysis.md` | Update if we change an important technical decision or architecture. |
| `team_organization.md` | Update if responsibilities change. |
| `risk_analysis.md` | Update if we discover a new project risk or an existing risk changes. |

**Easy rule:** If nothing changed regarding a document, leave it alone. ♡

## ୨୧ Step 3 — Update progress tracking

Whenever you finish a meaningful task, add an entry to `progress_tracking.md`.

For example:

```markdown
### Completed Work

| Task | Status | Evidence |
|---|---|---|
| Configuration loader implemented | Completed | `src/config.py` |
| Configuration tests added | Completed | `tests/test_config.py` |
| Configuration tests executed | Completed | All tests passed |
```

Only write what you actually completed and tested.

## ୨୧ Step 4 — Commit your changes

Once your code and documentation are ready:

```bash
git status
git add <your-files>
git diff --cached --check
git diff --cached
git commit -m "feat: describe your change"
git push
```

Use a commit message that describes what you actually changed.

## ୨୧ Step 5 — Let each other know

After pushing:

- [ ] Tell the other person what you implemented.
- [ ] Mention which files you changed.
- [ ] Mention whether tests passed.
- [ ] Tell them if anything still needs attention.

This makes integration and code reviews much easier!

---

## ♡ super short version

1. Code your task.
2. Test it.
3. Run lint.
4. Update the relevant documentation.
5. Commit and push.
6. Tell your teammate what changed.

**That's it!** You don't need to update all seven project documents every time you write code.

(づ｡•́‿•̀｡)づ one task at a time!