**EN** | [RU](containers.ru.md)

# C4 level 2 — containers of the local core

*Planned.* The containers are the components named in the README, grouped by what they do.
They never run all at once: Compose profiles start them in groups
([ADR-0002](../../adr/ADR-0002-compose-profiles-and-make-run.md)). Requirements:
[spec 001](../../../specs/001-local-core-profiles/spec.md).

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

| Container | Profile (proposal, [question 4](../../OPEN-QUESTIONS.md)) | Decision |
|---|---|---|
| Run launcher | every profile | [ADR-0002](../../adr/ADR-0002-compose-profiles-and-make-run.md) |
| Processing, lakehouse tables, transformations, serving store, BI | batch (first) | [ADR-0003](../../adr/ADR-0003-lakehouse-stack.md) |
| Event replay, broker | streaming | [ADR-0003](../../adr/ADR-0003-lakehouse-stack.md) |
| Orchestrator | orchestration: Airflow with Cosmos, or Dagster | [ADR-0004](../../adr/ADR-0004-orchestration-per-setup.md) |
| Semantic layer | semantic | [ADR-0005](../../adr/ADR-0005-semantic-layer-and-bi.md) |
| Data contracts | quality | [ADR-0006](../../adr/ADR-0006-data-contracts-odcs.md) |

The models come from the shared core ([ADR-0009](../../adr/ADR-0009-shared-core-repository.md)). Which engine runs dbt here,
and therefore how dbt reaches the Iceberg tables and ClickHouse, is named in the plan of spec 001; the two "Builds" relations show the intent, not the mechanism.

**EN** | [RU](containers.ru.md)
