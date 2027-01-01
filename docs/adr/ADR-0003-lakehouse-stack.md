**EN** | [RU](ADR-0003-lakehouse-stack.ru.md)

# ADR-0003. Lakehouse stack: Kafka-API ingestion, Iceberg on Spark, ClickHouse for serving

- Status: accepted for the technologies; catalog and storage are open
- Date: 2026-12-25 (records the README)
- Later: the layer names are fixed by [ADR-0009](ADR-0009-shared-core-repository.md); the text counts the four setups that existed when it was written. dagster-clickhouse keeps its raw tables in ClickHouse so far: [question 18](../OPEN-QUESTIONS.md)

## Context

The project needs a storage and processing backbone that exists both on a laptop and on the
target platforms, so that the same path can be compared across setups. The README names the
technologies; this record explains how they fit and what is still undecided.

## Decision

- **Ingestion.** Files are loaded in batch. Events travel through a broker that speaks the Kafka
  API: Redpanda or Kafka locally, Redpanda in the dagster-clickhouse setup, managed Kafka on
  Yandex Cloud. GCP uses Pub/Sub instead.
- **Lakehouse tables.** Iceberg tables written by Spark hold the landed and the cleaned data in
  the local core and in the dagster-clickhouse and yandex-cloud setups. On GCP the same role is
  played by BigQuery; on Databricks Free Edition by the platform's own tables, with Iceberg as an
  optional integration (to be validated, [question 11](../OPEN-QUESTIONS.md)).
- **Serving.** ClickHouse serves the marts to the semantic layer and to BI; ClickHouse Cloud on GCP.
- **Transformation.** dbt builds the core and mart models, checked by dbt_project_evaluator.

## Consequences

- Plus: open table format and a Kafka-compatible protocol keep the local core close to three of
  the four setups.
- Plus: serving is separated from storage, so heavy interactive queries do not touch the lakehouse engine.
- Minus: two engines hold data (Iceberg and ClickHouse); the marts must be moved or built twice.
- Minus: Spark is the heaviest local component and puts pressure on the memory budget.
- Minus: GCP and Databricks deviate from the common stack, so "the same path" there means the
  same model and metrics, not the same engines.

## Open points

- Iceberg catalog and storage in the local core: [question 7](../OPEN-QUESTIONS.md).
- ~~Layer names and the engine that runs dbt~~: closed by [ADR-0009](ADR-0009-shared-core-repository.md).
- What the events are: [question 5](../OPEN-QUESTIONS.md); Kafka next to Redpanda: [question 6](../OPEN-QUESTIONS.md).

Views: [data path](../architecture/diagrams.md#mental-model-the-data-path), [layers](../architecture/data-model.md#layers).

**EN** | [RU](ADR-0003-lakehouse-stack.ru.md)
