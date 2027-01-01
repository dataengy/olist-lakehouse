[EN](README.md) | **RU**

# Представления C4

Архитектура на четырёх уровнях приближения по модели C4: контекст, контейнеры, компоненты;
уровень кода не рисуется. Представления — *план*: они показывают цель, описанную в README и
ADR. Что уже есть: [обзор](../overview.ru.md#что-уже-есть). Подписи внутри схем оставлены английскими: это имена компонентов и команд.

| Уровень | Представление | Где |
|---|---|---|
| 1 | Контекст системы | эта страница |
| 1 | Ландшафт: родитель, общее ядро и шесть сетапов | эта страница |
| 2 | Контейнеры локального ядра | [containers.ru.md](containers.ru.md) |
| 3 | Компоненты запуска профиля | [components.ru.md](components.ru.md) |
| 2 | Контейнеры каждого сетапа | `docs/architecture.md` в репозитории сетапа |
| — | Развёртывание каждого сетапа | `docs/architecture.md` в репозитории сетапа |

Репозитории сетапов: [dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse),
[yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud),
[gcp](https://github.com/dataengy/olist-lakehouse-gcp),
[databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe),
[sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks),
[dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb).

Нотация: person — роль пользователя; system — то, что приносит пользу само по себе; container —
отдельно работающая или отдельно развёртываемая часть (сервис, хранилище, инструмент);
component — часть одного контейнера. Схемы написаны в синтаксисе C4 для Mermaid.

## Уровень 1 — контекст системы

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

## Уровень 1 — ландшафт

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

Сетап использует общее ядро через свой сабмодуль `core/` ([ADR-0009](../../adr/ADR-0009-shared-core-repository.ru.md)).
Сейчас так делает только dagster-clickhouse; остальные сетапы подключат ядро, когда в них появится код.

[EN](README.md) | **RU**
