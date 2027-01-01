**EN** | [RU](ADR-0008-spec-driven-development.ru.md)

# ADR-0008. Spec-Driven Development

- Status: accepted
- Date: 2026-12-25
- Later: the cycle also applies in the shared core, which appeared with [ADR-0009](ADR-0009-shared-core-repository.md)

## Context

The repositories start empty and the README names many technologies at once. Most of the work will
be done with coding agents. An agent given a broad README builds a plausible stack quickly, and
the result encodes guesses nobody approved: which components come first, what "constrained
hardware" means, where shared code lives.

## Decision

- Work follows the cycle constitution → spec → plan → tasks → implementation
  ([`specs/README.md`](../../specs/README.md)).
- A spec states what and why, with scenarios, requirements and acceptance criteria, and without
  technology. Unknowns are marked `[NEEDS CLARIFICATION]` and collected in
  [`OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md).
- Only the owner approves a spec. A plan and tasks are written for approved specs only.
- The layout follows spec-kit (`specs/NNN-slug/{spec,plan,tasks}.md`) as plain Markdown, without
  installing the tool.
- The rule is binding for agents through [`.ai/AGENTS.md`](../../.ai/AGENTS.md).
- The same cycle applies in every setup repository.

## Consequences

- Plus: disagreements surface in a one-page spec, not in a thousand-line diff.
- Plus: acceptance criteria exist before the code and can be checked by a command.
- Minus: small changes pay a fixed cost. A fix inside an approved spec needs no new spec, only a task.
- Minus: specs go stale unless the change that alters behaviour also alters the spec.

## Alternatives considered

- **README-driven, code first.** Fast start; rejected for the reason in the context.
- **Installing spec-kit.** Adds a tool and generated agent commands for a process that a few
  Markdown files express; can be adopted later without moving files.

**EN** | [RU](ADR-0008-spec-driven-development.ru.md)
