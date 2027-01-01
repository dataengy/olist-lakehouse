[EN](ROADMAP.md) | **RU**

# ROADMAP

Каждая строка выполняется через спецификацию ([`specs/README.ru.md`](../specs/README.ru.md)). Статусы:
`todo` / `wip` / `in review` / `done`. Порядок внутри M2 и M3 — предложение, пока владелец его не
подтвердил ([вопрос 10](OPEN-QUESTIONS.ru.md)).

## M0 — Основа

| Пункт | Содержание | Спецификация | Статус |
|---|---|---|---|
| Базовая линия | Процесс SDD, конституция, архитектура, представления C4, ADR, runbooks, документация EN/RU в родителе и четырёх сетапах | [000](../specs/000-docs-and-architecture/spec.ru.md) | in review (2026-12-25) |
| Продолжение | Общее ядро и шесть сетапов в документации, ADR-0009 и ADR-0010, `scripts/docs_check.py`; ревью восьми репозиториев | [000](../specs/000-docs-and-architecture/spec.ru.md), T070–T075 | in review (2027-01-01) |
| Инструменты для агентов | Контракт, настройки и один плагин со скиллами, хуками и субагентами для одиннадцати репозиториев ([ADR-0012](adr/ADR-0012-agent-plugin.ru.md), proposed) | [002](../specs/002-agent-tooling/spec.ru.md) | in review (2027-01-01) |
| Гигиена репозиториев | Правила игнорирования в пяти сетапах, просмотр схем на GitHub | отложенные задачи [000](../specs/000-docs-and-architecture/tasks.md) | wip |

## M1 — Локальное ядро: первый запускаемый профиль

| Пункт | Содержание | Спецификация | Статус |
|---|---|---|---|
| Общее ядро | Контракт сырых таблиц, сверка CSV, dbt-пакет со слоями core и marts ([ADR-0009](adr/ADR-0009-shared-core-repository.ru.md)) | `core/001`, написана после кода | in review (2026-12-25) |
| Оболочка проекта | `Makefile`, `Justfile`, `.env.template`, `make init / doctor / run` | [001](../specs/001-local-core-profiles/spec.ru.md) | todo |
| Первый профиль | Самый короткий сквозной путь со страницей запуска | [001](../specs/001-local-core-profiles/spec.ru.md), S1–S3 | todo |

## M2 — Локальное ядро: остальные профили

| Пункт | Содержание | Спецификация | Статус |
|---|---|---|---|
| Стриминг | Брокер с Kafka API и воспроизведение событий | [001](../specs/001-local-core-profiles/spec.ru.md), S4 | todo |
| Оркестрация | Airflow с Cosmos и Dagster как альтернативные профили | [001](../specs/001-local-core-profiles/spec.ru.md), S5 | todo |
| Контроль качества | dbt_project_evaluator, контракты данных ODCS | [001](../specs/001-local-core-profiles/spec.ru.md), S6 | todo |
| Метрики и BI | MetricFlow, Cube, Metabase | [001](../specs/001-local-core-profiles/spec.ru.md), S7 | todo |

## M3 — Сетапы

| Пункт | Содержание | Спецификация | Статус |
|---|---|---|---|
| dagster-clickhouse | Самостоятельное развёртывание Dagster; пакетный путь работает | `dagster-clickhouse/001` | wip |
| dagster-clickhouse: ingest | Postgres как источник, пакетная загрузка и захват изменений (CDC) в ClickHouse | `dagster-clickhouse/002` | wip |
| yandex-cloud | Самостоятельное развёртывание в Yandex Cloud | `yandex-cloud/001` | todo |
| gcp | Самостоятельное развёртывание в GCP; первый код ещё не в `main` | `gcp/001` | wip |
| databricks-fe | Сетап на Databricks Free Edition | `databricks-fe/001` | todo |
| sqlmesh-kestra-starrocks | Kestra, SQLMesh и StarRocks поверх Iceberg ([ADR-0010](adr/ADR-0010-kestra-and-sqlmesh.ru.md), предложение) | `sqlmesh-kestra-starrocks/001` | todo |
| dbt2-gcp-duckdb | dbt 2.0 и DuckDB в GCP | `dbt2-gcp-duckdb/001` | todo |
| aws | AWS: S3 Tables или Iceberg в S3, каталог Glue, Athena или Spark; репозиторий пока приватный ([ADR-0011](adr/ADR-0011-three-more-setups.ru.md), proposed) | `aws/001` | todo |
| azure-dbx | Azure Databricks с Unity Catalog поверх ADLS Gen2; репозиторий пока приватный ([ADR-0011](adr/ADR-0011-three-more-setups.ru.md), proposed) | `azure-dbx/001` | todo |
| iceberg-trino-local | Iceberg с REST-каталогом и Trino на ноутбуке; репозиторий пока приватный ([ADR-0011](adr/ADR-0011-three-more-setups.ru.md), proposed) | `iceberg-trino-local/001` | todo |

[EN](ROADMAP.md) | **RU**
