**EN** | [RU](ROADMAP.ru.md)

# ROADMAP

Every row is delivered through a spec ([`specs/README.md`](../specs/README.md)). Statuses:
`todo` / `wip` / `in review` / `done`. The order inside M2 and M3 is a proposal until the owner
confirms it ([question 10](OPEN-QUESTIONS.md)).

## M0 — Foundation

| Item | Content | Spec | Status |
|---|---|---|---|
| Baseline | SDD process, constitution, architecture, C4 views, ADRs, runbooks, EN/RU documentation in the parent and the four setups | [000](../specs/000-docs-and-architecture/spec.md) | in review (2026-12-25) |
| Repository hygiene | Parent `main` branch and first push, remotes of the local clones, ignore rules in the setups | deferred tasks of [000](../specs/000-docs-and-architecture/tasks.md) | todo |

## M1 — Local core: first runnable profile

| Item | Content | Spec | Status |
|---|---|---|---|
| Shared core | Decide where the stack-independent core lives and how setups consume it ([question 1](OPEN-QUESTIONS.md)) | to be written | todo |
| Project shell | `Makefile`, `Justfile`, `.env.template`, `make init / doctor / run` | [001](../specs/001-local-core-profiles/spec.md) | todo |
| First profile | Smallest end-to-end path with the run page | [001](../specs/001-local-core-profiles/spec.md), S1–S3 | todo |

## M2 — Local core: remaining profiles

| Item | Content | Spec | Status |
|---|---|---|---|
| Streaming | Broker with the Kafka API and event replay | [001](../specs/001-local-core-profiles/spec.md), S4 | todo |
| Orchestration | Airflow with Cosmos and Dagster as alternative profiles | [001](../specs/001-local-core-profiles/spec.md), S5 | todo |
| Quality gates | dbt_project_evaluator, ODCS data contracts | [001](../specs/001-local-core-profiles/spec.md), S6 | todo |
| Metrics and BI | MetricFlow, Cube, Metabase | [001](../specs/001-local-core-profiles/spec.md), S7 | todo |

## M3 — Setups

| Item | Content | Spec | Status |
|---|---|---|---|
| dagster-clickhouse | Standalone Dagster deployment | `dagster-clickhouse/001` | todo |
| yandex-cloud | Standalone Yandex Cloud deployment | `yandex-cloud/001` | todo |
| gcp | Standalone GCP deployment | `gcp/001` | todo |
| databricks-fe | Databricks Free Edition setup | `databricks-fe/001` | todo |

**EN** | [RU](ROADMAP.ru.md)
