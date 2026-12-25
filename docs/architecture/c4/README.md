**EN** | [RU](README.ru.md)

# C4 views

The architecture at four zoom levels, following the C4 model: context, containers, components;
the code level is not drawn. All views are *planned*: they show the target described by the
READMEs and the ADRs, not something that runs.

| Level | View | Where |
|---|---|---|
| 1 | System context | this page |
| 1 | System landscape: the parent and the four setups | this page |
| 2 | Containers of the local core | [containers.md](containers.md) |
| 3 | Components of the run launcher | [components.md](components.md) |
| 2 | Containers of each setup | `docs/architecture.md` in the setup repository |
| — | Deployment of each setup | `docs/architecture.md` in the setup repository |

Setup repositories: [dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse),
[yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud),
[gcp](https://github.com/dataengy/olist-lakehouse-gcp),
[databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe).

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
    System_Ext(gh, "GitHub", "Hosts the parent repository and the four setup repositories")
    System_Ext(clouds, "Cloud platforms", "Yandex Cloud, GCP, Databricks Free Edition, ClickHouse Cloud; used by the setups")
    Rel(eng, olh, "Starts profiles, runs loads", "make run")
    Rel(analyst, olh, "Views dashboards and metrics", "browser")
    Rel(olh, src, "Reads source files")
    Rel(eng, gh, "Clones, pushes, bumps submodule pins", "git")
    Rel(olh, clouds, "Deploys the optional setups")
```

## Level 1 — system landscape

```mermaid
C4Context
    title Olist Lakehouse — system landscape
    Person(eng, "Engineer")
    System_Ext(src, "Olist dataset")
    Enterprise_Boundary(olh, "Olist Lakehouse repositories") {
        System(core, "Local core", "Parent repository: Compose profiles, specs, documentation")
        System(dc, "dagster-clickhouse setup", "Dagster, Redpanda, Spark with Iceberg, ClickHouse")
        System(yc, "yandex-cloud setup", "Managed Kafka, Airflow with Cosmos, Trino, Spark with Iceberg, ClickHouse, Metabase")
        System(gcp, "gcp setup", "Composer, Pub/Sub, BigQuery, ClickHouse Cloud, Looker")
        System(dbx, "databricks-fe setup", "Databricks Free Edition; optional AWS IAM, Kafka, Iceberg")
    }
    Rel(eng, core, "Runs locally")
    Rel(eng, dc, "Deploys")
    Rel(eng, yc, "Deploys")
    Rel(eng, gcp, "Deploys")
    Rel(eng, dbx, "Deploys")
    Rel(core, src, "Reads")
    Rel(core, dc, "Pins as a submodule")
    Rel(core, yc, "Pins as a submodule")
    Rel(core, gcp, "Pins as a submodule")
    Rel(core, dbx, "Pins as a submodule")
```

How a setup reuses the stack-independent core is not drawn: it is open ([question 1](../../OPEN-QUESTIONS.md)).

**EN** | [RU](README.ru.md)
