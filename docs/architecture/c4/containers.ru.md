[EN](containers.md) | **RU**

# C4, уровень 2 — контейнеры локального ядра

*План.* Контейнеры — это компоненты, названные в README, сгруппированные по назначению.
Все сразу они не работают никогда: профили Compose запускают их группами
([ADR-0002](../../adr/ADR-0002-compose-profiles-and-make-run.ru.md)). Требования:
[спецификация 001](../../../specs/001-local-core-profiles/spec.ru.md).
Подписи внутри схемы оставлены английскими: это имена компонентов и команд.

```mermaid
C4Container
    title Olist Lakehouse — containers of the local core (planned)
    Person(eng, "Engineer")
    Person(analyst, "Analyst")
    System_Ext(src, "Olist dataset")
    System_Ext(compose, "Compose runtime", "Starts the services of the selected profile")
    System_Boundary(core, "Local core (Compose profiles)") {
        Container(run, "Run launcher", "Makefile, Justfile", "Starts one profile, generates and opens scripts/run/index.html")
        Container(replay, "Event replay", "technology open", "Publishes order events built from the source files")
        ContainerQueue(broker, "Broker", "Redpanda or Kafka", "Topics with order events")
        Container(spark, "Processing", "Spark", "Loads files and topics into tables")
        ContainerDb(ice, "Lakehouse tables", "Iceberg", "Raw tables and core models; catalog and storage open (question 7)")
        Container(dbt, "Transformations", "dbt, dbt_project_evaluator", "Models, tests, project evaluation")
        ContainerDb(ch, "Serving store", "ClickHouse", "Marts for interactive queries")
        Container(orc, "Orchestrator", "Airflow with Cosmos or Dagster", "Schedules loads and dbt runs; two alternative profiles")
        Container(sem, "Semantic layer", "MetricFlow, Cube", "Metric definitions served to BI; exchange through Ossie (question 9)")
        Container(ctr, "Data contracts", "ODCS", "Contracts of the source datasets and the served marts")
        Container(bi, "BI", "Metabase", "Dashboards")
    }
    Rel(eng, run, "make run")
    Rel(run, compose, "Starts the selected profile")
    Rel(eng, spark, "Triggers a load when no orchestrator runs", "make target")
    Rel(eng, dbt, "Triggers a build when no orchestrator runs", "make target")
    Rel(replay, src, "Reads source files")
    Rel(replay, broker, "Produces events")
    Rel(spark, src, "Reads source files", "batch")
    Rel(spark, broker, "Consumes events", "stream")
    Rel(spark, ice, "Writes raw tables")
    Rel(orc, spark, "Triggers loads")
    Rel(orc, dbt, "Triggers builds")
    Rel(dbt, ice, "Reads raw tables, builds core models")
    Rel(dbt, ch, "Builds marts")
    Rel(ice, ctr, "Checked against")
    Rel(ch, ctr, "Checked against")
    Rel(sem, ch, "Queries marts")
    Rel(bi, sem, "Reads metrics")
    Rel(bi, ch, "Reads marts")
    Rel(analyst, bi, "Views dashboards")
```

| Контейнер | Профиль (предложение, [вопрос 4](../../OPEN-QUESTIONS.ru.md)) | Решение |
|---|---|---|
| Run launcher (запуск профиля) | каждый профиль | [ADR-0002](../../adr/ADR-0002-compose-profiles-and-make-run.ru.md) |
| Processing, lakehouse tables, transformations, serving store, BI | пакетный (первый) | [ADR-0003](../../adr/ADR-0003-lakehouse-stack.ru.md) |
| Event replay, broker | стриминг | [ADR-0003](../../adr/ADR-0003-lakehouse-stack.ru.md) |
| Orchestrator | оркестрация: Airflow с Cosmos или Dagster | [ADR-0004](../../adr/ADR-0004-orchestration-per-setup.ru.md) |
| Semantic layer | семантика | [ADR-0005](../../adr/ADR-0005-semantic-layer-and-bi.ru.md) |
| Data contracts | качество | [ADR-0006](../../adr/ADR-0006-data-contracts-odcs.ru.md) |

Модели приходят из общего ядра ([ADR-0009](../../adr/ADR-0009-shared-core-repository.ru.md)). На каком движке здесь работает dbt и,
значит, как он добирается до таблиц Iceberg и до ClickHouse, назовёт план спецификации 001; две связи «Builds» показывают намерение, а не механизм.

[EN](containers.md) | **RU**
