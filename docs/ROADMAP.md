**EN** | [RU](ROADMAP.ru.md)

# ROADMAP

Every row is delivered through a spec ([`specs/README.md`](../specs/README.md)). Statuses:
`todo` / `wip` / `in review` / `done`. The order inside M2 and M3 is a proposal until the owner
confirms it ([question 10](OPEN-QUESTIONS.md)).

## M0 — Foundation

| Item | Content | Spec | Status |
|---|---|---|---|
| Baseline | SDD process, constitution, architecture, C4 views, ADRs, runbooks, EN/RU documentation in the parent and the four setups | [000](../specs/000-docs-and-architecture/spec.md) | in review (2026-12-25) |
| Follow-up | Shared core and six setups in the documentation, ADR-0009 and ADR-0010, `scripts/docs_check.py`; review of the eight repositories | [000](../specs/000-docs-and-architecture/spec.md), T070–T075 | in review (2027-01-01) |
| Agent tooling | Contract, settings and one plugin with skills, hooks and subagents for the eleven repositories ([ADR-0012](adr/ADR-0012-agent-plugin.md), proposed) | [002](../specs/002-agent-tooling/spec.md) | in review (2027-01-01) |
| Repository hygiene | Ignore rules in five setups, a look at the diagrams on GitHub | deferred tasks of [000](../specs/000-docs-and-architecture/tasks.md) | wip |

## M1 — Local core: first runnable profile

| Item | Content | Spec | Status |
|---|---|---|---|
| Shared core | Contract of the raw tables, CSV check, dbt package with the core and mart layers ([ADR-0009](adr/ADR-0009-shared-core-repository.md)) | `core/001`, written after the code | in review (2026-12-25) |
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
| dagster-clickhouse | Standalone Dagster deployment; the batch path runs | `dagster-clickhouse/001` | wip |
| dagster-clickhouse: ingest | Postgres as the source, batch load and change data capture into ClickHouse; the code is on a branch, the spec is a draft | `dagster-clickhouse/002` | wip |
| yandex-cloud | Standalone Yandex Cloud deployment | `yandex-cloud/001` | todo |
| gcp | Standalone GCP deployment; the first code is not on `main` | `gcp/001` | wip |
| databricks-fe | Databricks Free Edition setup | `databricks-fe/001` | todo |
| sqlmesh-kestra-starrocks | Kestra, SQLMesh and StarRocks over Iceberg ([ADR-0010](adr/ADR-0010-kestra-and-sqlmesh.md), proposed) | `sqlmesh-kestra-starrocks/001` | todo |
| dbt2-gcp-duckdb | dbt 2.0 and DuckDB on GCP | `dbt2-gcp-duckdb/001` | todo |
| aws | AWS: S3 Tables or Iceberg on S3, Glue catalog, Athena or Spark; the repository is private ([ADR-0011](adr/ADR-0011-three-more-setups.md), proposed) | `aws/001` | todo |
| azure-dbx | Azure Databricks with Unity Catalog over ADLS Gen2; the repository is private ([ADR-0011](adr/ADR-0011-three-more-setups.md), proposed) | `azure-dbx/001` | todo |
| iceberg-trino-local | Iceberg with a REST catalog and Trino on a laptop; the repository is private ([ADR-0011](adr/ADR-0011-three-more-setups.md), proposed) | `iceberg-trino-local/001` | todo |

**EN** | [RU](ROADMAP.ru.md)
