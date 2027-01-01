**EN** | [RU](spec.ru.md)

# 000 — Documentation and architecture baseline

- Status: in review
- Created: 2026-12-25
- Owner: repository owner
- Related: [ADR-0001](../../docs/adr/ADR-0001-parent-repo-and-setup-submodules.md) … [ADR-0008](../../docs/adr/ADR-0008-spec-driven-development.md),
  [C4 views](../../docs/architecture/c4/README.md), [ROADMAP M0](../../docs/ROADMAP.md#m0--foundation)

## Why

The parent repository and its four setup repositories hold one README each. The README promises a
local lakehouse and four deployments, but nothing says how the parts fit together, which decisions
are already taken, what is still open, or how work is supposed to proceed. Code written now would
encode guesses. This spec creates the agreed baseline: a working process, a target architecture
drawn at several zoom levels, the decisions behind it and the list of open questions.

## Users and scenarios

### S1 — Understand the system in ten minutes (P1)

As the owner or a visitor, I want one page with the mental model and links to deeper views,
so that I can tell what the project is and what state it is in.

Acceptance:
- Given a fresh clone, when I open the README, then I find the purpose, the status, a mental-model
  diagram, the table of repositories and links into `docs/`.
- Given any statement about a part that is not built, then it is marked *planned*.

### S2 — Know how to change the project (P1)

As a contributor or a coding agent, I want the working process written down, so that I start with
the right file and do not build on guesses.

Acceptance:
- Given a new feature idea, when I read `specs/README.md`, then I know which file to write first,
  who approves it and where open questions go.

### S3 — See the decisions (P2)

As a reviewer, I want each decision with its context and consequences, so that I can challenge it
without archaeology.

Acceptance:
- Given a technology named in the README, when I open the ADR register, then I find either the
  decision that covers it or an open question.

### S4 — Read the architecture at the right zoom (P2)

As an engineer, I want general diagrams inside the documents and separate C4 views, so that I can
go from context to components without reading everything.

Acceptance:
- Given `docs/architecture/`, then it holds mental models, data flow diagrams of levels 0 and 1,
  activity diagrams, one sequence diagram and the source data model, embedded in Markdown.
- Given `docs/architecture/c4/`, then it holds the context, the containers of the local core and
  one component view; each setup repository holds its own container and deployment views.

### S5 — Work with submodules and local clones (P2)

As the owner, I want the local sibling clones recorded next to the canonical URLs, so that I can
switch a machine to local clones without guessing paths.

Acceptance:
- Given `.gitmodules`, then each submodule keeps its GitHub URL and, commented out, the local clone.
- Given the submodules runbook, then it explains cloning, initialising, bumping a pin and using local clones.

### S6 — Read in Russian (P2)

As a Russian-speaking reader, I want every document in Russian as well, so that I do not depend on
translation tools.

Acceptance:
- Given any paired Markdown file, then a `.ru.md` twin sits next to it and both carry a language switcher.

### S7 — Start work on a setup (P3)

As an engineer picking up one setup, I want its own README, architecture page, deployment runbook
and draft spec, so that the setup repository is understandable when cloned alone.

## Requirements

- **FR-001** SDD skeleton: `specs/README.md`, the constitution, templates, this spec with its plan and tasks.
- **FR-002** `.gitmodules` keeps the canonical GitHub URLs and the local sibling clones as comments.
- **FR-003** Diagrams embedded in Markdown: mental models, DFD levels 0 and 1, activity diagrams
  (SDD cycle, profile launch, submodule pin bump), a sequence of one batch load, the ERD of the source dataset.
- **FR-004** Separate C4 views: context and landscape, containers of the local core, components
  where behaviour is already specified; containers and deployment for each setup, in its repository.
- **FR-005** Documentation set: index, architecture overview (goals, constraints, quality
  attributes, building blocks, risks), data model, ADR register with the decisions already stated
  in the README, runbooks (local development, submodules, SDD workflow), ROADMAP, OPEN-QUESTIONS, CHANGELOG.
- **FR-006** Two languages: English original and Russian twin for the README, `docs/`, the
  constitution, `specs/README.md` and every `spec.md`.
- **FR-007** Each setup repository gets a README pair, `docs/architecture.md`,
  `docs/runbooks/deploy.md` and a draft `specs/001-<setup>-deployment/spec.md`.
- **FR-008** Honesty marks: *planned* for what is not built, *not verified* for procedures that were
  not run, a row in OPEN-QUESTIONS for what is unknown.
- **FR-009** An agent contract in `.ai/AGENTS.md` that makes the SDD cycle binding for coding agents.

## Out of scope

- Any implementation: code, Compose files, Terraform, `Makefile`, `Justfile`, CI.
- Creating or changing GitHub repositories. Branches are pushed only after the owner confirms.
- Repository hygiene found by the review; it is listed as deferred tasks in [tasks.md](tasks.md).
- The design of the shared core; it has its own record, [ADR-0009](../../docs/adr/ADR-0009-shared-core-repository.md), and its own spec, `core/001`.

## Open questions

The rows of [`docs/OPEN-QUESTIONS.md`](../../docs/OPEN-QUESTIONS.md) were raised while writing and reviewing this
baseline. None of them blocks it: each affected document names the question instead of guessing.

## Done when

- [x] Every paired Markdown file has a `.ru.md` twin and a switcher at the top and at the end (script check).
- [x] Every relative link in the Markdown files resolves to an existing file (script check).
- [x] `git config -f .gitmodules --list` parses and lists the shared core and the six setups.
- [x] Every task in [tasks.md](tasks.md) is checked or explicitly deferred.
- [ ] The Mermaid diagrams render. Syntax checked on 2027-01-01: the Mermaid parser accepts every diagram. Rendering on GitHub is not verified.
- [ ] The owner accepts the constitution and the ADR statuses.

**EN** | [RU](spec.ru.md)
