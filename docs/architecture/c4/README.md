**EN** | [RU](README.ru.md)

# C4 views

The architecture at four zoom levels, following the C4 model: context, containers, components;
the code level is not drawn. The views are *planned*: they show the target described by the READMEs
and the ADRs. What already exists: [overview](../overview.md#what-exists-today).

| Level | View | Where |
|---|---|---|
| 1 | System context | this page |
| 1 | System landscape: the parent, the shared core and the six setups | this page |
| 2 | Containers of the local core | [containers.md](containers.md) |
| 3 | Components of the run launcher | [components.md](components.md) |
| 2 | Containers of each setup | `docs/architecture.md` in the setup repository |
| — | Deployment of each setup | `docs/architecture.md` in the setup repository |

Setup repositories: [dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse),
[yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud),
[gcp](https://github.com/dataengy/olist-lakehouse-gcp),
[databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe),
[sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks),
[dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb).

Notation: a person is a user role; a system is something that delivers value on its own; a
container is a separately running or separately deployed part (a service, a store, a tool);
a component is a part of one container. Diagrams are written in Mermaid's C4 syntax.

## Level 1 — system context

```mermaid
C4Context
    title Olist Lakehouse — system context
    Person(eng, "Engineer", "Runs profiles, deploys setups, develops the pipelines")
    Person(analyst, "Analyst", "Reads dashboards, asks for metrics")
    System(olh, "Olist Lakehouse", "Lakehouse over the Olist e-commerce dataset: local core and optional setups")
    System_Ext(src, "Olist dataset", "Public CSV files; source to be confirmed (question 2)")
    System_Ext(gh, "GitHub", "Hosts the parent, the shared core and the six setup repositories")
    System_Ext(clouds, "Cloud platforms", "Yandex Cloud, GCP, Databricks Free Edition, ClickHouse Cloud; used by the setups")
    Rel(eng, olh, "Starts profiles, runs loads", "make run")
    Rel(analyst, olh, "Views dashboards and metrics", "browser")
    Rel(olh, src, "Reads source files")
    Rel(eng, gh, "Clones, pushes, bumps submodule pins", "git")
    Rel(olh, clouds, "Optional setups run on")
```

## Level 1 — system landscape

```mermaid
C4Context
    title Olist Lakehouse — system landscape
    Person(eng, "Engineer")
    System_Ext(src, "Olist dataset")
    Enterprise_Boundary(olh, "Olist Lakehouse repositories") {
        System(core, "Local core", "Parent repository: Compose profiles, specs, documentation")
        System(shc, "Shared core", "olist-lakehouse-core: raw data contract, CSV check, dbt package")
        System(dc, "dagster-clickhouse setup", "Dagster, Redpanda, Spark with Iceberg, ClickHouse")
        System(yc, "yandex-cloud setup", "Managed Kafka, Airflow with Cosmos, Trino, Spark with Iceberg, ClickHouse, Metabase")
        System(gcp, "gcp setup", "Composer, Pub/Sub, BigQuery, ClickHouse Cloud, Looker")
        System(dbx, "databricks-fe setup", "Databricks Free Edition; optional AWS IAM, Kafka, Iceberg")
        System(sks, "sqlmesh-kestra-starrocks setup", "Kestra, SQLMesh, StarRocks over Iceberg")
        System(d2, "dbt2-gcp-duckdb setup", "dbt 2.0 and DuckDB on GCP")
    }
    Rel(eng, core, "Runs locally")
    Rel(eng, dc, "Deploys")
    Rel(eng, yc, "Deploys")
    Rel(eng, gcp, "Deploys")
    Rel(eng, dbx, "Deploys")
    Rel(eng, sks, "Deploys")
    Rel(eng, d2, "Deploys")
    Rel(core, src, "Reads")
    Rel(dc, src, "Reads")
    Rel(core, dc, "Pins as a submodule")
    Rel(core, yc, "Pins as a submodule")
    Rel(core, gcp, "Pins as a submodule")
    Rel(core, dbx, "Pins as a submodule")
    Rel(core, sks, "Pins as a submodule")
    Rel(core, d2, "Pins as a submodule")
    Rel(core, shc, "Pins as a submodule")
    Rel(dc, shc, "Pins as a submodule")
```

A setup reuses the shared core through its own submodule `core/` ([ADR-0009](../../adr/ADR-0009-shared-core-repository.md)).
Today only dagster-clickhouse does; the other setups follow when they get code.

**EN** | [RU](README.ru.md)
