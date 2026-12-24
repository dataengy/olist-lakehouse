[EN](ROADMAP.md) | **RU**

# ROADMAP

Каждая строка выполняется через спецификацию ([`specs/README.ru.md`](../specs/README.ru.md)). Статусы:
`todo` / `wip` / `in review` / `done`. Порядок внутри M2 и M3 — предложение, пока владелец его не
подтвердил ([вопрос 10](OPEN-QUESTIONS.ru.md)).

## M0 — Основа

| Пункт | Содержание | Спецификация | Статус |
|---|---|---|---|
| Базовая линия | Процесс SDD, конституция, архитектура, представления C4, ADR, runbooks, документация EN/RU в родителе и четырёх сетапах | [000](../specs/000-docs-and-architecture/spec.ru.md) | in review (2026-12-25) |
| Гигиена репозиториев | Ветка `main` родителя и первый push, remote у локальных клонов, правила игнорирования в сетапах | отложенные задачи [000](../specs/000-docs-and-architecture/tasks.md) | todo |

## M1 — Локальное ядро: первый запускаемый профиль

| Пункт | Содержание | Спецификация | Статус |
|---|---|---|---|
| Общее ядро | Решить, где живёт независимое от стека ядро и как сетапы его получают ([вопрос 1](OPEN-QUESTIONS.ru.md)) | предстоит написать | todo |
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
| dagster-clickhouse | Самостоятельное развёртывание Dagster | `dagster-clickhouse/001` | todo |
| yandex-cloud | Самостоятельное развёртывание в Yandex Cloud | `yandex-cloud/001` | todo |
| gcp | Самостоятельное развёртывание в GCP | `gcp/001` | todo |
| databricks-fe | Сетап на Databricks Free Edition | `databricks-fe/001` | todo |

[EN](ROADMAP.md) | **RU**
