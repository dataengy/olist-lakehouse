**EN** | [RU](ADR-0012-agent-plugin.ru.md)

# ADR-0012. Agent skills, hooks and subagents are one plugin in the parent

- Status: proposed
- Date: 2027-01-01

## Context

Eleven repositories follow the same rules, and each must work when cloned alone
([ADR-0001](ADR-0001-parent-repo-and-setup-submodules.md)). [Spec 002](../../specs/002-agent-tooling/spec.md) asks for
skills, hooks and subagents in all of them.

## Decision (proposed)

- The parent is a Claude Code marketplace, `olist-lakehouse`, with one plugin, `olist`, in `.ai/plugin/`. It holds the
  skills, the hooks and the subagents of the project.
- Every repository enables `olist`, `superpowers` and `ponytail` in `.claude/settings.json`.
- What an agent must know about one repository is in its own `.ai/AGENTS.md`. It names the rules in short and links to
  the parent for the full text, so it is enough without the plugin.
- The three methods have separate jobs: Spec-Driven Development decides what is built, Superpowers how it is built and
  proven, Ponytail how much. When they disagree, the approved spec wins.

## Alternatives considered

- A copy of the skills in every repository: eleven copies that drift.
- A twelfth repository for the tooling: one more thing to pin, while the parent is already public.

## Consequences

- Plus: a skill is fixed once.
- Minus: the plugin comes from `main` of the parent over the network, so it is available only after the merge, and a
  change reaches a machine when the plugin is updated there.
- Minus: Codex and other agents get the rules, not the skills.

**EN** | [RU](ADR-0012-agent-plugin.ru.md)
