[EN](local-dev.md) | **RU**

# Runbook: локальная разработка

Запускаемых профилей в родителе пока нет. На этой странице — что работает сегодня и какими будут
команды, когда будет выполнена [спецификация 001](../../specs/001-local-core-profiles/spec.ru.md).

## Работает сегодня

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
cd olist-lakehouse
git submodule status          # ядро и шесть сетапов на закреплённых коммитах
python3 scripts/docs_check.py # двойники, переключатели, ссылки; только стандартная библиотека
make -C core init test        # тесты общего ядра на DuckDB; нужны just и uv
```

Работающий сетап: [dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse/blob/main/README.ru.md#быстрый-старт).

Порядок чтения: [README](../../README.ru.md), [обзор архитектуры](../architecture/overview.ru.md),
[открытые вопросы](../OPEN-QUESTIONS.ru.md), затем [`specs/`](../../specs/README.ru.md).

Изменения документации подчиняются тем же правилам, что и код: ветка, английский файл и его
русский двойник одним коммитом, pull request ([процесс SDD](sdd-workflow.ru.md)).

## Планируемые команды

*План, не проверено:* ни одной из них ещё нет. Это контракт
[ADR-0002](../adr/ADR-0002-compose-profiles-and-make-run.ru.md) и спецификации 001.

| Команда | Что будет делать |
|---|---|
| `make help` | Список целей |
| `make init` | Создать `.env` из `.env.template` |
| `make doctor` | Проверить предусловия профиля |
| `make run` | Запустить профиль, сгенерировать и открыть `scripts/run/index.html` |
| `make test` | Запустить проверки |

Ход `make run`: [запуск профиля](../architecture/diagrams.ru.md#активность-запуск-профиля).

## Данные

Датасета в репозитории нет и не будет ([конституция](../../specs/constitution.ru.md),
принцип 7). Откуда он берётся и куда кладётся: [вопрос 2](../OPEN-QUESTIONS.ru.md).

## Известные ограничения

- `Makefile`, `Justfile`, `.env.template` и файлов Compose пока нет.
- Схемы Mermaid проходят парсер Mermaid 12.4.1, но не отрисовывались; если какая-то выглядит неверно на GitHub,
  сообщите об этом по [спецификации 000](../../specs/000-docs-and-architecture/spec.ru.md).

[EN](local-dev.md) | **RU**
