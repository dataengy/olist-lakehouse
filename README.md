**EN** | [RU](README.ru.md)

# Olist Lakehouse

A local lakehouse over the Olist e-commerce dataset, and the parent project for six optional
deployment setups. The same data path — ingest, lakehouse tables, transformation, serving,
metrics, dashboards — is built once and then adapted to different stacks.

**Status:** the first setup runs. [dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse)
loads the dataset into ClickHouse and builds the marts of the [shared core](https://github.com/dataengy/olist-lakehouse-core).
This repository holds the specifications and the documentation; its own local profiles are not built.
Everything marked *planned* below describes the target, not the present.
What comes next: [ROADMAP](docs/ROADMAP.md). What is undecided: [open questions](docs/OPEN-QUESTIONS.md).

## Mental model

```mermaid
flowchart TB
    subgraph core["Shared core: olist-lakehouse-core, submodule core/"]
        ct["Data contract of the raw tables"]
        ds["CSV check against the contract"]
        dm["dbt package: core and marts"]
        sm["Metric definitions (planned)"]
    end
    core --> lc["Local core (planned)<br/>Compose profiles in this repository"]
    core --> s1["setups/dagster-clickhouse"]
    core -.-> s2["setups/yandex-cloud (planned)"]
    core -.-> s3["setups/gcp (planned)"]
    core -.-> s4["setups/databricks-fe (planned)"]
    core -.-> s5["setups/sqlmesh-kestra-starrocks (planned)"]
    core -.-> s6["setups/dbt2-gcp-duckdb (planned)"]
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

The parent has nothing to run yet. To get the project with the shared core and all setups:

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
```

To run the setup that works, follow the
[README of dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse#quick-start).

Working with submodules and local clones: [docs/runbooks/submodules.md](docs/runbooks/submodules.md).

## Repositories and links

```mermaid
flowchart LR
    parent["olist-lakehouse<br/>parent: local core, specs, docs"]
    parent -->|"submodule core"| core["olist-lakehouse-core<br/>contract, CSV check, dbt package"]
    parent -->|"submodule setups/dagster-clickhouse"| dc["olist-lakehouse-dagster-clickhouse"]
    parent -->|"submodule setups/yandex-cloud"| yc["olist-lakehouse-yandex-cloud"]
    parent -->|"submodule setups/gcp"| gcp["olist-lakehouse-gcp"]
    parent -->|"submodule setups/databricks-fe"| dbx["olist-lakehouse-databricks-fe"]
    parent -->|"submodule setups/sqlmesh-kestra-starrocks"| sks["olist-lakehouse-sqlmesh-kestra-starrocks"]
    parent -->|"submodule setups/dbt2-gcp-duckdb"| d2["olist-lakehouse-dbt2-gcp-duckdb"]
    dc -->|"submodule core"| core
```

Each setup is an independent repository and must also run when cloned alone; a setup with code brings the
shared core as its own submodule ([ADR-0009](docs/adr/ADR-0009-shared-core-repository.md)), today only
dagster-clickhouse. Submodules use their canonical `dataengy` GitHub remotes so they initialise correctly from
a fresh clone. The column "Target" says what a repository is for; what of it exists is in the
[overview](docs/architecture/overview.md#what-exists-today).

| Repository | Owner | Link type | Connected as | Local sibling clone | Target |
|---|---|---|---|---|---|
| [olist-lakehouse](https://github.com/dataengy/olist-lakehouse) | dataengy | parent | — | `olist-lakehouse` | Local core, specs, documentation |
| [olist-lakehouse-core](https://github.com/dataengy/olist-lakehouse-core) | dataengy | submodule | [`core`](core) | `../olist-lakehouse-core` | Shared core: ODCS contract of the raw tables, CSV check, dbt package with the core and mart models |
| [olist-lakehouse-dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse) | dataengy | submodule | [`setups/dagster-clickhouse`](setups) | `../olist-lakehouse-dagster-clickhouse` | Standalone Dagster deployment with Redpanda Kafka API, Spark/Iceberg, ClickHouse, and semantic model evaluation |
| [olist-lakehouse-yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud) | dataengy | submodule | [`setups/yandex-cloud`](setups) | `../olist-lakehouse-yandex-cloud` | Standalone Yandex Cloud deployment with managed Kafka, Airflow/Cosmos, Trino, Spark/Iceberg, ClickHouse, semantic layer evaluation, and Metabase |
| [olist-lakehouse-gcp](https://github.com/dataengy/olist-lakehouse-gcp) | dataengy | submodule | [`setups/gcp`](setups) | `../olist-lakehouse-gcp` | Standalone GCP deployment with Composer, Pub/Sub, BigQuery, ClickHouse Cloud, and Looker/LookML for semantic modeling and BI |
| [olist-lakehouse-databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe) | dataengy | submodule | [`setups/databricks-fe`](setups) | `../olist-lakehouse-databricks-fe` | Standalone Databricks Free Edition setup. Validate edition limits and document optional AWS IAM, Kafka, and Iceberg integrations |
| [olist-lakehouse-sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks) | dataengy | submodule | [`setups/sqlmesh-kestra-starrocks`](setups) | `../olist-lakehouse-sqlmesh-kestra-starrocks` | Standalone deployment with SQLMesh, Kestra, and StarRocks over Iceberg; draft spec, question 15 |
| [olist-lakehouse-dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb) | dataengy | submodule | [`setups/dbt2-gcp-duckdb`](setups) | `../olist-lakehouse-dbt2-gcp-duckdb` | Standalone setup with dbt 2.0 and DuckDB on GCP; draft spec, question 16 |

The pinned commit of each submodule is the one recorded in this repository's tree; `git submodule status`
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
| [`core/`](core) | The shared core as a git submodule |
| [`setups/`](setups) | Deployment setups as git submodules |
| [`scripts/`](scripts) | `docs_check.py`: twins, switchers, links and open tasks |
| [`.ai/`](.ai/AGENTS.md) | Agent contract; the root `AGENTS.md` is a symlink to it |

**EN** | [RU](README.ru.md)
