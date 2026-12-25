[EN](README.md) | **RU**

# Документация Olist Lakehouse

Olist Lakehouse — локальный lakehouse на датасете интернет-торговли Olist с шестью
необязательными сетапами развёртывания. Общее ядро и пакетный путь одного сетапа уже есть
([что уже есть](architecture/overview.ru.md#что-уже-есть)); остальное в этих документах описывает
согласованную цель и путь к ней. То, чего ещё нет, помечено *план*; процедуры, которые не
запускались, помечены *не проверено*.

## Оглавление

| Файл | Что это |
|---|---|
| [architecture/overview.ru.md](architecture/overview.ru.md) | Цели, ограничения, атрибуты качества, строительные блоки, риски |
| [architecture/diagrams.ru.md](architecture/diagrams.ru.md) | Ментальные модели, диаграммы потоков данных, активности и последовательности |
| [architecture/data-model.ru.md](architecture/data-model.ru.md) | Исходные таблицы датасета и планируемые слои |
| [architecture/c4/](architecture/c4/README.ru.md) | Представления C4: контекст, контейнеры, компоненты |
| [adr/](adr/README.ru.md) | Architecture Decision Records |
| [runbooks/local-dev.ru.md](runbooks/local-dev.ru.md) | Локальная разработка |
| [runbooks/submodules.ru.md](runbooks/submodules.ru.md) | Клонирование, обновление пинов, локальные клоны |
| [runbooks/sdd-workflow.ru.md](runbooks/sdd-workflow.ru.md) | От идеи до слитого изменения |
| [ROADMAP.ru.md](ROADMAP.ru.md) | Вехи и спецификации, которые за ними стоят |
| [OPEN-QUESTIONS.ru.md](OPEN-QUESTIONS.ru.md) | Нерешённые вопросы со значениями по умолчанию |
| [CHANGELOG.ru.md](CHANGELOG.ru.md) | Одна запись на завершённую спецификацию, новые сверху |

Спецификации лежат вне `docs/`: [`specs/`](../specs/README.ru.md). У каждого сетапа свои
`docs/architecture.md` и `docs/runbooks/deploy.md`.

## Главный принцип

Одно ядро — N сетапов. То, что не зависит от стека, описывается один раз; локальное ядро и каждый
сетап это адаптируют ([конституция](../specs/constitution.ru.md), принцип 2).

## Соглашения

- Раскладка: обзор в стиле arc42, представления C4, ADR и runbooks.
- Язык: английский оригинал и русский двойник `<name>.ru.md` ([ADR-0007](adr/ADR-0007-bilingual-docs.ru.md)).
- Схемы: Mermaid внутри Markdown; подписи остаются английскими в обоих двойниках.

[EN](README.md) | **RU**
