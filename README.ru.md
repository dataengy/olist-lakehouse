[EN](README.md) | **RU**

# Olist Lakehouse

Локальный lakehouse на датасете интернет-торговли Olist и родительский проект для четырёх
необязательных сетапов развёртывания. Один и тот же путь данных — загрузка, таблицы lakehouse,
трансформации, витрины, метрики, дашборды — строится один раз и затем адаптируется к разным стекам.

**Статус:** фундамент. В репозиториях лежат спецификации, архитектура и документация;
запускать пока нечего. Всё, что ниже помечено *план*, описывает цель, а не текущее состояние.
Что дальше: [ROADMAP](docs/ROADMAP.ru.md). Что не решено: [открытые вопросы](docs/OPEN-QUESTIONS.ru.md).

## Ментальная модель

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

Одно ядро — N сетапов: то, что не зависит от стека, описывается один раз; локальное ядро и каждый
сетап это адаптируют. Другие представления: [обзор архитектуры](docs/architecture/overview.ru.md),
[схемы](docs/architecture/diagrams.ru.md), [C4](docs/architecture/c4/README.ru.md).
Подписи внутри схем оставлены английскими: это имена компонентов и команд.

## Локальные профили (план)

В корневом проекте появятся переиспользуемые локальные профили для Kafka, Redpanda, Airflow с Cosmos,
Dagster, Spark с Iceberg, ClickHouse, dbt с dbt_project_evaluator, MetricFlow, Cube,
обмена семантическими моделями Apache Ossie, контрактов данных ODCS и Metabase. Профили Compose
позволят запускать компоненты независимо на слабом железе.

Каждый запускаемый профиль даст `make run`, сгенерирует `scripts/run/index.html` с краткими
инструкциями и адресами сервисов и откроет страницу в браузере. Спецификация:
[specs/001-local-core-profiles](specs/001-local-core-profiles/spec.ru.md).

## Быстрый старт

Запускать пока нечего. Чтобы прочитать проект вместе со всеми сетапами:

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
```

Работа с сабмодулями и локальными клонами: [docs/runbooks/submodules.ru.md](docs/runbooks/submodules.ru.md).

## Репозитории и связи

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

Каждый сетап — самостоятельный репозиторий и должен запускаться, будучи склонированным отдельно.
Сабмодули ссылаются на канонические репозитории `dataengy` на GitHub, поэтому свежий клон
инициализируется без дополнительных шагов.

| Репозиторий | Владелец | Тип связи | Как подключён | Локальный соседний клон | Назначение |
|---|---|---|---|---|---|
| [olist-lakehouse](https://github.com/dataengy/olist-lakehouse) | dataengy | родитель | — | `olist-lakehouse` | Локальное ядро, спецификации, документация |
| [olist-lakehouse-dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse) | dataengy | submodule | [`setups/dagster-clickhouse`](setups) | `../olist-lakehouse-dagster-clickhouse` | Самостоятельное развёртывание Dagster с Redpanda (Kafka API), Spark/Iceberg, ClickHouse и оценкой семантической модели |
| [olist-lakehouse-yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud) | dataengy | submodule | [`setups/yandex-cloud`](setups) | `../olist-lakehouse-yandex-cloud` | Самостоятельное развёртывание в Yandex Cloud: управляемая Kafka, Airflow/Cosmos, Trino, Spark/Iceberg, ClickHouse, оценка семантического слоя и Metabase |
| [olist-lakehouse-gcp](https://github.com/dataengy/olist-lakehouse-gcp) | dataengy | submodule | [`setups/gcp`](setups) | `../olist-lakehouse-gcp` | Самостоятельное развёртывание в GCP: Composer, Pub/Sub, BigQuery, ClickHouse Cloud и Looker/LookML для семантического моделирования и BI |
| [olist-lakehouse-databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe) | dataengy | submodule | [`setups/databricks-fe`](setups) | `../olist-lakehouse-databricks-fe` | Самостоятельный сетап на Databricks Free Edition. Проверить ограничения редакции и описать необязательные интеграции с AWS IAM, Kafka и Iceberg |
| [olist-lakehouse-sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks) | dataengy | submodule | [`setups/sqlmesh-kestra-starrocks`](setups) | `../olist-lakehouse-sqlmesh-kestra-starrocks` | Самостоятельное развёртывание: SQLMesh, Kestra и StarRocks поверх Iceberg; заготовка, вопрос 15 |
| [olist-lakehouse-dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb) | dataengy | submodule | [`setups/dbt2-gcp-duckdb`](setups) | `../olist-lakehouse-dbt2-gcp-duckdb` | Самостоятельный сетап: dbt 2.0 и DuckDB в GCP; заготовка, вопрос 16 |

Закреплённый коммит (пин) каждого сетапа записан в дереве этого репозитория; его печатает
`git submodule status`. Почему проект разбит именно так: [ADR-0001](docs/adr/ADR-0001-parent-repo-and-setup-submodules.ru.md).

## Как идёт работа

Spec-Driven Development: сначала спецификация, затем план, затем задачи, затем код
([`specs/README.ru.md`](specs/README.ru.md), [конституция](specs/constitution.ru.md)). Агенты следуют
[`.ai/AGENTS.ru.md`](.ai/AGENTS.ru.md) (оригинал, который читают агенты, — `.ai/AGENTS.md`).

## Структура

| Путь | Что это |
|---|---|
| [`specs/`](specs/README.ru.md) | Конституция, шаблоны и спецификации фич |
| [`docs/`](docs/README.ru.md) | Архитектура, ADR, runbooks, дорожная карта, открытые вопросы |
| [`setups/`](setups) | Сетапы развёртывания как git-сабмодули |
| [`.ai/`](.ai/AGENTS.ru.md) | Контракт для агентов; `AGENTS.md` в корне — симлинк на него |

[EN](README.md) | **RU**
