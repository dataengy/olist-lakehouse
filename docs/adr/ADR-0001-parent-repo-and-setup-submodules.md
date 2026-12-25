**EN** | [RU](ADR-0001-parent-repo-and-setup-submodules.ru.md)

# ADR-0001. Parent repository with standalone setup submodules

- Status: accepted
- Date: 2026-12-25 (records the structure created on 2026-11-25)
- Later: the home of the core is decided in [ADR-0009](ADR-0009-shared-core-repository.md); two more setups were added the same way

## Context

The project shows one data path on several stacks: a local one and four deployments (Yandex
Cloud, Dagster with ClickHouse, GCP, Databricks Free Edition). The deployments differ in tooling,
credentials, cost and pace. Each should be usable by someone who cares about one stack only.

## Decision

- One parent repository, `olist-lakehouse`, holds the local core, the specifications and the
  shared documentation.
- Each deployment is its own repository, `olist-lakehouse-<setup>`, attached to the parent as a
  git submodule under `setups/<setup>`.
- A setup must run when cloned alone: its own `make run`, its own documentation, no dependency on
  the parent being checked out.
- `.gitmodules` uses the canonical GitHub URLs, so a fresh clone initialises without extra steps.
  The local sibling clones are kept there as comments; a machine switches to them through its local
  git configuration, never by editing `.gitmodules` ([runbook](../runbooks/submodules.md)).

## Consequences

- Plus: each setup has its own history, issues, visibility and release pace.
- Plus: a reader of one stack clones one small repository.
- Minus: a change in a setup needs two commits, one in the setup and a pin bump in the parent.
- Minus: the parent can pin a commit that was never pushed; the runbook orders the pushes.
- Minus: "runs alone" conflicts with "the root hosts reusable parts". A setup cloned alone has no
  access to the parent's files, so the stack-independent core needs a home that every setup can
  reach ([question 1](../OPEN-QUESTIONS.md)).

## Alternatives considered

- **One repository with a directory per setup.** Simplest to change atomically; rejected because a
  setup could not be cloned, published or archived on its own.
- **Relative submodule URLs** (`../olist-lakehouse-gcp`). They resolve against the parent's
  `origin`, so the same file would work for GitHub and for sibling clones. Not chosen: the owner
  set absolute GitHub URLs; the relative form is kept as a comment.

**EN** | [RU](ADR-0001-parent-repo-and-setup-submodules.ru.md)
