**EN** | [RU](ADR-0002-compose-profiles-and-make-run.ru.md)

# ADR-0002. Compose profiles and one `make run` entry point with a generated run page

- Status: accepted
- Date: 2026-12-25 (records the README)
- Later: the text counts the five repositories that existed when it was written; the current list is in the [roadmap](../ROADMAP.md).

## Context

The local core names a dozen components: two brokers, two orchestrators, Spark with Iceberg,
ClickHouse, dbt, two semantic layers, contracts, a BI tool. A laptop cannot hold them all at once,
and a reader who wants one part should not have to start the rest. A stack this wide is also easy
to get lost in: which services are up, on which ports, what to do next.

## Decision

- Local components are grouped into Compose profiles. Each profile starts on its own.
- Every runnable profile, in the parent and in each setup, has the same entry point: `make run`.
- A run generates `scripts/run/index.html` with concise instructions and the URLs of the started
  services, and opens it in a browser.
- `Makefile` targets are thin and user-facing (`init`, `doctor`, `run`, `test`); the logic lives
  in a `Justfile`. Settings come from `.env`, created from `.env.template`.

## Consequences

- Plus: the machine is asked only for what the current scenario needs.
- Plus: one habit works in five repositories; the run page replaces a wall of README text.
- Minus: profiles multiply the combinations to test. Each profile needs its own check.
- Minus: the run page is generated, so it must list only services that actually answered,
  otherwise it lies.

## Open points

- The grouping into profiles and the first profile: [question 4](../OPEN-QUESTIONS.md).
- The memory budget of a profile: [question 3](../OPEN-QUESTIONS.md).

Views: [containers](../architecture/c4/containers.md), [components of the run launcher](../architecture/c4/components.md).

**EN** | [RU](ADR-0002-compose-profiles-and-make-run.ru.md)
