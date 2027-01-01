**EN** | [RU](/.ai/AGENTS.ru.md)

# AGENTS.md — Olist Lakehouse

The contract for every coding agent in this repository. Links start at the repository root because
the file is read from two places: the root `AGENTS.md` is a symlink to this file.
The shared core in [`core/`](/core) and the setup repositories under [`setups/`](/setups) follow the same rules.

## Read first

- [`specs/constitution.md`](/specs/constitution.md): the principles every change obeys.
- [`specs/README.md`](/specs/README.md): the Spec-Driven Development cycle.
- [`docs/README.md`](/docs/README.md): the documentation index; start with [`docs/architecture/overview.md`](/docs/architecture/overview.md).

## Rules

1. **Spec first.** Do not write code, Compose files or infrastructure without an approved spec.
   If a request has no spec, write or extend `specs/NNN-slug/spec.md` and stop for the owner's approval.
2. **Do not guess.** Write `[NEEDS CLARIFICATION: …]` in the spec; if it concerns more than one repository, add a row to
   [`docs/OPEN-QUESTIONS.md`](/docs/OPEN-QUESTIONS.md).
3. **Two languages.** Every paired Markdown file (`README.md`, `docs/**`, `specs/README.md`, the
   constitution, every `spec.md`, this file) has a Russian twin `<name>.ru.md`, changed in the same
   commit, with an `EN | RU` switcher at the top and at the end. English only: `plan.md`,
   `tasks.md`, templates, [`.ai/CLAUDE.md`](/.ai/CLAUDE.md), `.claude/CLAUDE.md`. Before a commit run
   `python3 scripts/docs_check.py`; for a clone of the core or of a setup, give the path of the clone as the argument.
4. **Diagrams** are Mermaid inside Markdown. Parts that are not built are marked *planned*.
   Labels stay English in both twins.
5. **Decisions** that outlive a feature are ADRs in [`docs/adr/`](/docs/adr/README.md). Numbers are
   never reused; an accepted ADR is superseded, not rewritten.
6. **Submodules.** The core and each setup are their own repositories: commit and push there first, then
   bump the pin in each consumer that is ready ([runbook](/docs/runbooks/submodules.md)). Never point `.gitmodules` at local clones.
7. **Configuration** comes from `.env` files only, without defaults in code. Secrets and data are never committed.
8. **Git.** Feature branches, Conventional Commits with the spec number as the scope
   (`feat(001): …`), `main` only through a pull request.
9. **Agent files** live in `.ai/`. Edit this file, never the root symlink; do not add a root `CLAUDE.md`.
10. **Report honestly.** Mark what was not run as *not verified*.

**EN** | [RU](/.ai/AGENTS.ru.md)
