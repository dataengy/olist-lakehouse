# Plan: 000 — Documentation and architecture baseline

- Spec: [spec.md](spec.md), approved by the owner in the planning session on 2026-12-25
- Created: 2026-12-25

## Summary

Review the parent repository and the four setup clones, then write the process (SDD), the target
architecture (embedded diagrams and C4 views) and the documentation set in English and Russian.
No code is written.

## Constitution check

| Principle | Complies | Note |
|---|---|---|
| 1 Spec before code | yes | This plan follows spec 000; it creates the process itself |
| 2 One core, N setups | yes | Described at principle level; the core's location stays open (question 1) |
| 3 Every setup runs alone | yes | Each setup gets its own README, architecture page, runbook and spec |
| 8 Decisions are recorded | yes | ADR-0001 … ADR-0008 |
| 9 Two languages | yes | `plan.md` and `tasks.md` are English only by rule 8 of `specs/README.md` |
| 10 Say what is not verified | yes | *planned* and *not verified* marks; Mermaid syntax is parser-checked, rendering on GitHub is not verified |
| 4, 5, 6, 7, 11 | n/a | Nothing runnable is produced |

## Technical context

- Markdown with Mermaid diagrams, rendered by GitHub. C4 views use Mermaid's C4 diagram types.
- Documentation layout: arc42-style overview, ADRs (Status / Date / Context / Decision /
  Consequences), runbooks.
- Bilingual pattern: `<name>.md` is the English original, `<name>.ru.md` the Russian twin, with an
  `EN | RU` switcher at the top and at the end. Diagram labels stay English in both twins.
- SDD layout in the style of spec-kit, as plain Markdown files without the tool.

## Structure

```text
.gitmodules                      canonical URLs + commented local clones
.gitignore                       IDE files, agent runtime folders, .env
README.md, README.ru.md
AGENTS.md -> .ai/AGENTS.md       .ai/AGENTS.md, .ai/AGENTS.ru.md, .ai/CLAUDE.md, .claude/CLAUDE.md
specs/README, constitution, _templates/, 000-docs-and-architecture/, 001-local-core-profiles/
docs/README, ROADMAP, OPEN-QUESTIONS, CHANGELOG
docs/architecture/overview, diagrams, data-model, c4/{README,containers,components}
docs/adr/README, ADR-0001 … ADR-0008
docs/runbooks/local-dev, submodules, sdd-workflow
setups/<setup>/README, docs/architecture, docs/runbooks/deploy, specs/001-<setup>-deployment/spec
```

## Phases

1. Review (read-only): git state of the parent and the clones, pins, ignore rules, README against facts.
2. SDD skeleton and agent contract.
3. `.gitmodules` comments and the parent README pair.
4. Architecture: embedded diagrams, C4 views, data model.
5. ADRs, runbooks, ROADMAP, OPEN-QUESTIONS, CHANGELOG.
6. Setup repositories: README pair, architecture, deployment runbook, draft spec.
7. Russian twins, checks, commits.

## Risks

- Diagrams drift from reality once code appears. Limit: every diagram of an unbuilt part is marked
  *planned*, and the spec that builds the part updates the diagram.
- Twins drift apart. Limit: a twin changes in the same commit; the check for missing twins is listed
  as a deferred task to automate.
- The parent pins setup commits that exist only locally until the setup branches are pushed. Limit:
  the submodules runbook orders the pushes; the final report names the branches.
- A parallel session designs the shared core in the same checkout. Limit: this work runs in a
  separate worktree and leaves the core's design as question 1.

## Verification

| "Done when" item | Check |
|---|---|
| Twins and switchers | Script: every paired `*.md` has `*.ru.md`; first and last non-empty lines are the switcher |
| Links | Script: every relative Markdown link target exists |
| `.gitmodules` | `git config -f .gitmodules --list`, `git submodule status` |
| Tasks | No unchecked task outside "Deferred" in [tasks.md](tasks.md) |
| Mermaid | Not verified locally; to be checked on GitHub |
