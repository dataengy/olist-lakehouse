**EN** | [RU](CHANGELOG.ru.md)

# CHANGELOG

One entry per finished spec, newest first.

## 000 — Documentation and architecture baseline (2026-12-25, in review)

- Spec-Driven Development: [`specs/README.md`](../specs/README.md), the [constitution](../specs/constitution.md),
  templates, [spec 000](../specs/000-docs-and-architecture/spec.md) with its plan and tasks, the draft
  [spec 001](../specs/001-local-core-profiles/spec.md); the agent contract [`.ai/AGENTS.md`](../.ai/AGENTS.md).
- Architecture: [overview](architecture/overview.md), [embedded diagrams](architecture/diagrams.md),
  [source data model](architecture/data-model.md), [C4 views](architecture/c4/README.md).
- Decisions: [ADR-0001](adr/ADR-0001-parent-repo-and-setup-submodules.md) … [ADR-0008](adr/ADR-0008-spec-driven-development.md).
- Runbooks: [local development](runbooks/local-dev.md), [submodules](runbooks/submodules.md), [SDD workflow](runbooks/sdd-workflow.md).
- `.gitmodules`: canonical GitHub URLs with the local sibling clones kept as comments; `.gitignore` for IDE files, agent runtime folders and `.env`.
- Each setup repository: README, `docs/architecture.md`, `docs/runbooks/deploy.md`, a draft deployment spec.
- Russian twins for every paired document.
- **Not done:** nothing is runnable; the Mermaid diagrams pass the Mermaid 12.4.1 parser but were
  not rendered, so their look on GitHub is not verified; the repository hygiene found by the review is deferred ([tasks](../specs/000-docs-and-architecture/tasks.md)).

**EN** | [RU](CHANGELOG.ru.md)
