---
name: sdd
description: Use when starting, continuing or finishing any change in an olist-lakehouse repository (feature, fix, refactoring, new setup, new tool), when unsure whether a spec is needed, or when Superpowers and Ponytail seem to ask for different things.
---

# Spec-Driven Development with Superpowers and Ponytail

The spec decides **what** is built, Superpowers **how** it is built and proven, Ponytail **how much**.
When they disagree, the approved spec wins, then the repository's `.ai/AGENTS.md`, then the skills.

## Which path

- The change adds or alters behaviour, a service, a dependency or infrastructure: start at step 1.
- The code breaks its approved spec: start at step 3 with `superpowers:systematic-debugging`.
- Only documents change, and no decision changes: steps 4 and 5.

## Steps

| # | Do | With | Result |
|---|---|---|---|
| 1 | Specify | `superpowers:brainstorming` | `specs/NNN-slug/spec.md` and `spec.ru.md`, unknowns as `[NEEDS CLARIFICATION: …]`, status `draft`. **Stop: the owner approves.** |
| 2 | Plan | `superpowers:writing-plans` | `plan.md` and `tasks.md` in the same folder, English only |
| 3 | Build | `superpowers:test-driven-development`, `ponytail:ponytail` | One task, one failing test, the smallest complete change, one commit, one push |
| 4 | Prove | `superpowers:verification-before-completion`, `ponytail:ponytail-review` | Output of the repository's own checks; what was not run is marked *not verified* |
| 5 | Hand over | draft pull request | Status `in review`, both languages in the same commit. **The owner merges, tags and moves pins.** |

Where the skills name their own folders (`docs/superpowers/…`), use `specs/NNN-slug/` instead.

## Commit and push

Commit after every task whose checks pass, with the spec number as the scope (`feat(001): …`), and push the branch
straight away: `git push -u origin HEAD`. In a submodule push there first. Work that exists only on this machine
cannot be reviewed: see `olist:stranded-work`.

## Common mistakes

| Mistake | Instead |
|---|---|
| The request sounds clear, so the code comes first | Write the spec; a clear request makes a short one |
| A document describes a change as done because a local commit has it | Describe it after the push, and name the commit or the pull request |
| A question is answered by a guess in the plan | `[NEEDS CLARIFICATION]` in the spec; a row in `docs/OPEN-QUESTIONS.md` of the parent if it concerns several repositories |
| Ponytail is used to drop a requirement | Ponytail shortens the solution, never the spec |
