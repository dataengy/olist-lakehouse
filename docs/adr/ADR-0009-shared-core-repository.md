**EN** | [RU](ADR-0009-shared-core-repository.ru.md)

# ADR-0009. The shared core is its own repository, consumed as the submodule `core/`

- Status: accepted
- Date: 2026-12-25

## Context

Two rules pull in different directions: what does not depend on a stack is defined once
([constitution](../../specs/constitution.md), principle 2), and a setup runs when cloned alone
(principle 3, [ADR-0001](ADR-0001-parent-repo-and-setup-submodules.md)). A setup cloned alone cannot
reach files that live in the parent, so the core needs a home that every setup can reach. This was
[question 1](../OPEN-QUESTIONS.md). The names of the layers were [question 8](../OPEN-QUESTIONS.md).

## Decision

- **Home.** The stack-independent core is the repository
  [olist-lakehouse-core](https://github.com/dataengy/olist-lakehouse-core).
- **Connection.** The parent and every setup that uses the core attach it as a git submodule at
  `core/`. Each consumer pins its own commit and moves the pin when it is ready.
- **Content.** The ODCS contract of the raw tables, a Python reader that checks a CSV header against
  the contract, and the dbt package `olist_core` with portable SQL. Metric definitions join it when
  [ADR-0005](ADR-0005-semantic-layer-and-bi.md) is decided.
- **Layers.** `raw` holds the source tables as landed, `core` the cleaned entities (`core_*`), `marts`
  the served facts and dimensions (`fct_*`, `dim_*`).
- **What a setup adds.** A map from the logical types of the contract to its warehouse types, the
  load of the raw tables, a dbt project with its own profile that imports the package, the
  orchestration, and `make run`.
- **Engine.** dbt runs on the engine that holds the raw tables of that setup, through that engine's
  adapter. The local core and the setups without code name the engine in the plan of their spec.

## Consequences

- Plus: a setup cloned with `--recurse-submodules` has everything it needs, without the parent.
- Plus: one test suite checks the contract and builds the models on DuckDB, without any warehouse.
- Minus: a change in the core reaches a setup only after a pin bump there, and the parent then needs
  bumps of its own ([runbook](../runbooks/submodules.md)).
- Minus: consumers can sit on different core commits. A full clone of the parent holds the core
  several times: `core/` and `setups/<name>/core/`.
- Minus: the SQL is limited to what every engine accepts. It was run on DuckDB and ClickHouse only.
- The core has no release tags yet; a pin is a commit.

## Alternatives considered

- **The core in the parent root, setups vendor a released copy.** No extra repository, but every
  setup carries a copy that can be edited in place and drift.
- **Each setup embeds the parent as a submodule.** A setup would pull the specs, the documentation
  and, recursively, itself.
- **A published package.** Clean for the Python part, but the contract and the dbt package would need
  their own release channels. It stays possible later: the content does not change.

**EN** | [RU](ADR-0009-shared-core-repository.ru.md)
