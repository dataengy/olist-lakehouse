**EN** | [RU](README.ru.md)

# Olist Lakehouse

A local lakehouse over the Olist e-commerce dataset, and the parent project for four optional
deployment setups. The same data path — ingest, lakehouse tables, transformation, serving,
metrics, dashboards — is built once and then adapted to different stacks.

**Status:** foundation. The repositories hold specifications, architecture and documentation;
nothing is runnable yet. Everything marked *planned* below describes the target, not the present.
What comes next: [ROADMAP](docs/ROADMAP.md). What is undecided: [open questions](docs/OPEN-QUESTIONS.md).

## Mental model

```mermaid
flowchart TB
    subgraph core["Stack-independent core (location open, question 1)"]
        dm["Data model and transformations"]
        ct["Data contracts"]
        sm["Metric definitions"]
        ds["Dataset access and event replay"]
    end
    core --> lc["Local core<br/>Compose profiles in this repository"]
    core --> s1["setups/dagster-clickhouse"]
    core --> s2["setups/yandex-cloud"]
    core --> s3["setups/gcp"]
    core --> s4["setups/databricks-fe"]
    core --> s5["setups/sqlmesh-kestra-starrocks"]
    core --> s6["setups/dbt2-gcp-duckdb"]
```

One core, N setups: what does not depend on a stack is defined once; the local core and each setup
adapt it. More views: [architecture overview](docs/architecture/overview.md),
[diagrams](docs/architecture/diagrams.md), [C4](docs/architecture/c4/README.md).

## Local profiles (planned)

The root project will host reusable local profiles for Kafka, Redpanda, Airflow with Cosmos,
Dagster, Spark with Iceberg, ClickHouse, dbt with dbt_project_evaluator, MetricFlow, Cube,
Apache Ossie semantic-model exchange, ODCS data contracts and Metabase. Compose profiles
will let components start independently on constrained hardware.

Each runnable profile will expose `make run`, generate `scripts/run/index.html` with concise
instructions and service URLs, and open the page in a browser. Specification:
[specs/001-local-core-profiles](specs/001-local-core-profiles/spec.md).

## Quick start

There is nothing to run yet. To read the project with all setups:

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
```

Working with submodules and local clones: [docs/runbooks/submodules.md](docs/runbooks/submodules.md).

## Repositories and links

```mermaid
flowchart LR
    parent["olist-lakehouse<br/>parent: local core, specs, docs"]
    parent -->|"submodule setups/dagster-clickhouse"| dc["olist-lakehouse-dagster-clickhouse"]
    parent -->|"submodule setups/yandex-cloud"| yc["olist-lakehouse-yandex-cloud"]
    parent -->|"submodule setups/gcp"| gcp["olist-lakehouse-gcp"]
    parent -->|"submodule setups/databricks-fe"| dbx["olist-lakehouse-databricks-fe"]
    parent -->|"submodule setups/sqlmesh-kestra-starrocks"| sks["olist-lakehouse-sqlmesh-kestra-starrocks"]
    parent -->|"submodule setups/dbt2-gcp-duckdb"| d2["olist-lakehouse-dbt2-gcp-duckdb"]
```

Each setup is an independent repository and must also run when cloned alone. Submodules use
their canonical `dataengy` GitHub remotes so they initialise correctly from a fresh clone.

| Repository | Owner | Link type | Connected as | Local sibling clone | Purpose |
|---|---|---|---|---|---|
| [olist-lakehouse](https://github.com/dataengy/olist-lakehouse) | dataengy | parent | — | `olist-lakehouse` | Local core, specs, documentation |
| [olist-lakehouse-dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse) | dataengy | submodule | [`setups/dagster-clickhouse`](setups) | `../olist-lakehouse-dagster-clickhouse` | Standalone Dagster deployment with Redpanda Kafka API, Spark/Iceberg, ClickHouse, and semantic model evaluation |
| [olist-lakehouse-yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud) | dataengy | submodule | [`setups/yandex-cloud`](setups) | `../olist-lakehouse-yandex-cloud` | Standalone Yandex Cloud deployment with managed Kafka, Airflow/Cosmos, Trino, Spark/Iceberg, ClickHouse, semantic layer evaluation, and Metabase |
| [olist-lakehouse-gcp](https://github.com/dataengy/olist-lakehouse-gcp) | dataengy | submodule | [`setups/gcp`](setups) | `../olist-lakehouse-gcp` | Standalone GCP deployment with Composer, Pub/Sub, BigQuery, ClickHouse Cloud, and Looker/LookML for semantic modeling and BI |
| [olist-lakehouse-databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe) | dataengy | submodule | [`setups/databricks-fe`](setups) | `../olist-lakehouse-databricks-fe` | Standalone Databricks Free Edition setup. Validate edition limits and document optional AWS IAM, Kafka, and Iceberg integrations |
| [olist-lakehouse-sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks) | dataengy | submodule | [`setups/sqlmesh-kestra-starrocks`](setups) | `../olist-lakehouse-sqlmesh-kestra-starrocks` | Standalone deployment with SQLMesh, Kestra, and StarRocks over Iceberg; a stub, question 15 |
| [olist-lakehouse-dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb) | dataengy | submodule | [`setups/dbt2-gcp-duckdb`](setups) | `../olist-lakehouse-dbt2-gcp-duckdb` | Standalone setup with dbt 2.0 and DuckDB on GCP; a stub, question 16 |

The pinned commit of each setup is the one recorded in this repository's tree; `git submodule status`
prints it. Why the project is split this way: [ADR-0001](docs/adr/ADR-0001-parent-repo-and-setup-submodules.md).

## How work proceeds

Spec-Driven Development: a specification first, then a plan, then tasks, then code
([`specs/README.md`](specs/README.md), [constitution](specs/constitution.md)). Coding agents follow
[`.ai/AGENTS.md`](.ai/AGENTS.md).

## Structure

| Path | What it is |
|---|---|
| [`specs/`](specs/README.md) | Constitution, templates and feature specifications |
| [`docs/`](docs/README.md) | Architecture, ADRs, runbooks, roadmap, open questions |
| [`setups/`](setups) | Deployment setups as git submodules |
| [`.ai/`](.ai/AGENTS.md) | Agent contract; the root `AGENTS.md` is a symlink to it |

**EN** | [RU](README.ru.md)
