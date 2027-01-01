[EN](README.md) | **RU**

# `specs/` — Spec-Driven Development

В этом репозитории ничего не строится без спецификации. Спецификация говорит, что нужно и зачем,
план — как, задачи — какими шагами. Код, файлы Compose и инфраструктура следуют за утверждённой
спецификацией, а не наоборот ([ADR-0008](../docs/adr/ADR-0008-spec-driven-development.ru.md)).
Тот же цикл действует в общем ядре в [`core/`](../core) и в каждом репозитории сетапа в [`setups/`](../setups).

## Цикл

```mermaid
flowchart LR
    c["constitution.md<br/>principles"] --> s["spec.md<br/>what and why"]
    s --> q{"open<br/>questions?"}
    q -->|yes| cl["clarify with the owner"] --> s
    q -->|no| ap["owner approves"]
    ap --> p["plan.md<br/>how"]
    p --> t["tasks.md<br/>steps"]
    t --> i["implement<br/>one task, one commit"]
    i --> v{"acceptance<br/>criteria met?"}
    v -->|no| t
    v -->|yes| d["done<br/>ROADMAP, CHANGELOG"]
```

| Шаг | Файл | Что содержит | Чего не содержит |
|---|---|---|---|
| Принципы | [`constitution.ru.md`](constitution.ru.md) | Правила, которым подчиняется каждая спецификация и каждый план | Фич |
| Спецификация | `NNN-slug/spec.md` | Пользователи, сценарии, требования, критерии приёмки, открытые вопросы | Выбора технологий |
| План | `NNN-slug/plan.md` | Стек, структура, фазы, риски, ссылки на ADR и представления C4 | Новых требований |
| Задачи | `NNN-slug/tasks.md` | Упорядоченный чек-лист с идентификаторами | Обсуждения дизайна |

Шаблоны: [`_templates/spec.md`](_templates/spec.md), [`_templates/plan.md`](_templates/plan.md),
[`_templates/tasks.md`](_templates/tasks.md). Пошаговая процедура:
[`docs/runbooks/sdd-workflow.ru.md`](../docs/runbooks/sdd-workflow.ru.md).

## Правила

1. Один каталог на фичу: `specs/NNN-short-slug/`. Номера локальны для репозитория и не
   переиспользуются. На спецификацию другого репозитория ссылаются как `<setup>/NNN`, например `gcp/001`.
2. Статус в заголовке спецификации идёт `draft → approved → in progress → in review → done`;
   заменённая спецификация получает `superseded`. Утверждает спецификацию и принимает результат только владелец.
3. Всё неизвестное записывается в спецификации как `[NEEDS CLARIFICATION: вопрос]`. Вопрос, который касается
   нескольких репозиториев, получает ещё и строку в [`docs/OPEN-QUESTIONS.ru.md`](../docs/OPEN-QUESTIONS.ru.md). Спецификация утверждается,
   только когда каждая пометка разрешена, имеет записанное значение по умолчанию или явно передана плану.
4. `plan.md` пишется только для утверждённой спецификации и начинается с проверки по конституции.
   Технологическое решение, которое переживёт фичу, становится ADR.
5. `tasks.md` перечисляет задачи как `- [ ] T001 …`; `[P]` отмечает задачи, которые можно
   выполнять параллельно. Невыполненная задача помечается `deferred` с причиной; молча задачи не исчезают.
6. Коммиты — Conventional Commits с номером спецификации в scope: `feat(001): …`, `docs(000): …`.
7. Трассировка: каждая строка [ROADMAP](../docs/ROADMAP.ru.md) называет свою спецификацию, каждый
   план ссылается на ADR и представления C4, на которые опирается.
8. Языки: у этого файла, конституции и каждого `spec.md` есть русский двойник
   ([ADR-0007](../docs/adr/ADR-0007-bilingual-docs.ru.md)); `plan.md`, `tasks.md` и шаблоны — только на английском.
9. В `specs/` лежат спецификации фич. Контракты данных лежат в `contracts/` общего ядра
   ([ADR-0009](../docs/adr/ADR-0009-shared-core-repository.ru.md)); место семантической модели решает её собственная спецификация.

## Индекс

| ID | Спецификация | Статус |
|---|---|---|
| 000 | [Базовая линия документации и архитектуры](000-docs-and-architecture/spec.ru.md) | in review |
| 001 | [Профили локального ядра](001-local-core-profiles/spec.ru.md) | draft |
| 002 | [Инструменты для агентов в каждом репозитории](002-agent-tooling/spec.ru.md) | in review |

У [общего ядра](https://github.com/dataengy/olist-lakehouse-core) есть `specs/001-shared-core/spec.md`; ссылка на неё — `core/001`.
У репозиториев сетапов свои спецификации; в каждом есть черновик `specs/001-<setup>-deployment/spec.md`:
[dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse),
[yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud),
[gcp](https://github.com/dataengy/olist-lakehouse-gcp),
[databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe),
[sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks),
[dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb).

[EN](README.md) | **RU**
