# Olist Lakehouse

Standalone local lakehouse and parent project for optional deployment submodules.

## Local profiles

The root project will host reusable local profiles for Kafka, Redpanda, Airflow with Cosmos,
Dagster, Spark with Iceberg, ClickHouse, dbt with dbt_project_evaluator, MetricFlow, Cube,
Apache Ossie semantic-model exchange, ODCS data contracts, and Metabase. Compose profiles
will allow components to start independently on constrained hardware.

Each runnable profile will expose make run, generate scripts/run/index.html with concise
instructions and service URLs, and open the page in a browser.

## Deployment submodules

Each setup is an independent repository and must also run when cloned alone. Until canonical
hosting remotes are assigned, submodules use relative paths to sibling local Git repositories.

| Setup | Purpose |
| yandex-cloud | Standalone Yandex Cloud deployment with managed Kafka, Airflow/Cosmos, Trino, Spark/Iceberg, ClickHouse, semantic layer evaluation, and Metabase. |
| dagster-clickhouse | Standalone Dagster deployment with Redpanda Kafka API, Spark/Iceberg, ClickHouse, and semantic model evaluation. |
| gcp | Standalone GCP deployment with Composer, Pub/Sub, BigQuery, ClickHouse Cloud, and Looker/LookML for semantic modeling and BI. |
| databricks-fe | Standalone Databricks Free Edition setup. Validate edition limits and document optional AWS IAM, Kafka, and Iceberg integrations. |
