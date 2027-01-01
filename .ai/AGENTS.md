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
   `tasks.md`, templates, [`.ai/CLAUDE.md`](/.ai/CLAUDE.md), `.claude/CLAUDE.md`, the plugin in `.ai/plugin/`. Before a commit run
   `python3 scripts/docs_check.py`; for a clone of the core or of a setup, give the path of the clone as the argument.
4. **Diagrams** are Mermaid inside Markdown. Parts that are not built are marked *planned*.
   Labels stay English in both twins.
5. **Decisions** that outlive a feature are ADRs in [`docs/adr/`](/docs/adr/README.md). Numbers are
   never reused; an accepted ADR is superseded, not rewritten.
6. **Submodules.** The core and each setup are their own repositories: commit and push there first, then
   bump the pin in each consumer that is ready ([runbook](/docs/runbooks/submodules.md)). Never point `.gitmodules` at local clones.
7. **Configuration** comes from `.env` files only, without defaults in code. Secrets and data are never committed.
8. **Git.** Feature branches, Conventional Commits with the spec number as the scope
   (`feat(001): …`), `main` only through a pull request. Commit after every finished task and push the branch straight
   away; the owner merges, tags and moves pins.
9. **Agent files** live in `.ai/`. Edit this file, never the root symlink; do not add a root `CLAUDE.md`.
10. **Report honestly.** Mark what was not run as *not verified*.

## Way of working

Spec-Driven Development decides what is built, [Superpowers](https://github.com/obra/superpowers) how it is built and
proven, [Ponytail](https://github.com/DietrichGebert/ponytail) how much. When they disagree, the approved spec wins.

In Claude Code the plugin `olist` ([`.ai/plugin/`](/.ai/plugin), [ADR-0012](/docs/adr/ADR-0012-agent-plugin.md)) adds:

| Part | Name | Use |
|---|---|---|
| Skill | `olist:sdd` | The order of work, from the spec to the pull request |
| Skill | `olist:core-change` | Changing the shared core and proving it on ClickHouse |
| Skill | `olist:stranded-work` | Commits that only this machine has |
| Subagent | `olist:setup-reviewer` | Code against spec, documents and rules; read-only |
| Subagent | `olist:core-portability-reviewer` | SQL of the core on other engines; read-only |
| Hook | session start | Lists commits that no remote has |
| Hook | before `git commit` | Stops a commit whose changed Markdown breaks a documentation rule |

`.claude/settings.json` offers the three plugins; before the merge to `main` start with `claude --plugin-dir .ai/plugin`.
Other agents follow this file and run by hand `python3 .ai/plugin/scripts/stranded.py` and the documentation check.

**EN** | [RU](/.ai/AGENTS.ru.md)
