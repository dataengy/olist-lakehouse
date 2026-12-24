**EN** | [RU](ADR-0004-orchestration-per-setup.ru.md)

# ADR-0004. Orchestration differs per setup, transformations do not

- Status: accepted
- Date: 2026-12-25 (records the README)

## Context

Every target platform has its natural orchestrator, and comparing orchestrators is one of the
things the project is for. If the business logic lived in orchestrator code, each setup would
reimplement it.

## Decision

- The orchestrator is chosen per setup: Airflow with Cosmos and Dagster as alternative profiles in
  the local core, Dagster in the dagster-clickhouse setup, Airflow with Cosmos on Yandex Cloud,
  Composer on GCP. The README of the databricks-fe setup names none.
- The orchestrator only schedules and observes. Transformations stay in dbt; loads stay in jobs
  the orchestrator triggers.
- In the local core the two orchestrators run the same dbt project.

## Consequences

- Plus: a setup can be compared with another on orchestration alone.
- Plus: replacing an orchestrator does not touch the models.
- Minus: two orchestration definitions are maintained in the local core.
- Minus: orchestrator-specific features (asset lineage, sensors, dataset scheduling) are used only
  where they do not hide logic from the other setups.

**EN** | [RU](ADR-0004-orchestration-per-setup.ru.md)
