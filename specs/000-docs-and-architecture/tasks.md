# Tasks: 000 — Documentation and architecture baseline

- Plan: [plan.md](plan.md)
- Rules: `[P]` means the task may run in parallel with its neighbours. A task that is not done
  moves to "Deferred" with a reason.

## Phase 1 — Review

- [x] T001 Inventory the parent repository: index, working tree, submodule pins, ignore rules
- [x] T002 Inventory the four local setup clones: HEAD, branches, remotes, tracked files
- [x] T003 Compare the pins with the clone heads and with the `main` branches on GitHub
- [x] T004 Compare the README statements with what exists

## Phase 2 — SDD skeleton and agent contract

- [x] T010 Process description (`specs/README.md`)
- [x] T011 [P] Constitution (`specs/constitution.md`)
- [x] T012 [P] Templates (`specs/_templates/`)
- [x] T013 This spec, its plan and tasks (`specs/000-docs-and-architecture/`)
- [x] T014 Draft spec of the local core (`specs/001-local-core-profiles/spec.md`)
- [x] T015 Agent contract and pointers (`.ai/AGENTS.md`, `.ai/CLAUDE.md`, `.claude/CLAUDE.md`, root `AGENTS.md` symlink)

## Phase 3 — Submodule paths and README

- [x] T020 Canonical URLs and commented local clones (`.gitmodules`)
- [x] T021 Parent README with the mental model and the repositories table (`README.md`)
- [x] T022 Ignore rules for IDE files, agent runtime folders and `.env` (`.gitignore`)

## Phase 4 — Architecture

- [x] T030 Overview in arc42 style (`docs/architecture/overview.md`)
- [x] T031 [P] Embedded diagrams: mental models, DFD 0 and 1, activity, sequence, spec lifecycle (`docs/architecture/diagrams.md`)
- [x] T032 [P] Source data model with the ERD (`docs/architecture/data-model.md`)
- [x] T033 [P] C4 context and landscape (`docs/architecture/c4/README.md`)
- [x] T034 [P] C4 containers of the local core (`docs/architecture/c4/containers.md`)
- [x] T035 [P] C4 components of the run launcher (`docs/architecture/c4/components.md`)

## Phase 5 — Decisions, runbooks, tracking

- [x] T040 ADR register and ADR-0001 … ADR-0008 (`docs/adr/`)
- [x] T041 [P] Runbooks: local development, submodules, SDD workflow (`docs/runbooks/`)
- [x] T042 [P] Index, ROADMAP, OPEN-QUESTIONS, CHANGELOG (`docs/`)

## Phase 6 — Setup repositories

- [x] T050 [P] dagster-clickhouse: README, architecture, deployment runbook, draft spec
- [x] T051 [P] yandex-cloud: the same set
- [x] T052 [P] gcp: the same set
- [x] T053 [P] databricks-fe: the same set

## Phase 7 — Twins and checks

- [x] T060 Russian twins of every paired file
- [x] T061 Check twins, switchers and relative links by script
- [x] T062 Check `.gitmodules` parsing and submodule status
- [x] T063 Commit in the setups, then record the new pins in the parent

## Phase 8 — Follow-up and review

- [x] T070 Shared core and the two later setups in the documents, ADR-0009 and ADR-0010 (2026-12-25)
- [x] T071 `scripts/docs_check.py` with tests, was T900 (2026-12-25)
- [x] T072 `main` of the parent on GitHub, was T902 (2026-12-25, pull request 1)
- [x] T073 GitHub `origin` in every local sibling clone, was T903 (seen on 2027-01-01)
- [x] T074 Second empty clone of the parent, was T905 (gone on 2027-01-01)
- [x] T075 Review of the eight repositories: documents against code, data and the documentation of the tools (2027-01-01)

## Deferred

Found by the review, outside this spec. Each needs the owner's decision or its own spec.

- T900 The recipe `just docs-check`. Deferred: no `Justfile` yet; belongs to spec 001.
- T901 Render-check the Mermaid diagrams on GitHub. Deferred: the documents are on GitHub, nobody has looked at every diagram there yet. Every diagram passes the Mermaid parser (run by hand on 2027-01-01); a headless browser could not run locally.
- T904 Add `.gitignore` to the five setup repositories that have none on `main`. Deferred: each gets it with its first code; dagster-clickhouse has one.
- T906 Remove the untracked `setups/.gitkeep` from the main checkout. Deferred: the file is not in this worktree.
- T907 Project shell by the owner's standard (`Makefile`, `Justfile`, `.env.template`). Deferred: belongs to spec 001.
