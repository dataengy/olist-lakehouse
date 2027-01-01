[EN](README.md) | **RU**

# ADR

Architecture Decision Records: контекст, решение, последствия. Нумерация сквозная, номера не
переиспользуются. Принятое решение не переписывается; его заменяет новый ADR. Строка `Позже`
под датой указывает на записи, которые закрыли открытый пункт. Первые записи
фиксируют то, что уже сказано в README; их статусы владелец подтверждает вместе со
[спецификацией 000](../../specs/000-docs-and-architecture/spec.ru.md).

| ADR | Тема | Статус |
|---|---|---|
| [0001](ADR-0001-parent-repo-and-setup-submodules.ru.md) | Родительский репозиторий и самостоятельные сетапы-сабмодули | accepted |
| [0002](ADR-0002-compose-profiles-and-make-run.ru.md) | Профили Compose и единая точка входа `make run` со сгенерированной страницей запуска | accepted |
| [0003](ADR-0003-lakehouse-stack.ru.md) | Стек lakehouse: приём через Kafka API, Iceberg на Spark, ClickHouse для витрин | accepted; каталог открыт |
| [0004](ADR-0004-orchestration-per-setup.ru.md) | Оркестрация своя в каждом сетапе, трансформации общие | accepted |
| [0005](ADR-0005-semantic-layer-and-bi.ru.md) | Семантический слой и BI: оценка MetricFlow и Cube, дашборды в Metabase | proposed |
| [0006](ADR-0006-data-contracts-odcs.ru.md) | Контракты данных в ODCS | accepted |
| [0007](ADR-0007-bilingual-docs.ru.md) | Документация на английском с русскими двойниками | accepted |
| [0008](ADR-0008-spec-driven-development.ru.md) | Spec-Driven Development | accepted |
| [0009](ADR-0009-shared-core-repository.ru.md) | Общее ядро — отдельный репозиторий, подключённый сабмодулем `core/`; слои raw, core, marts | accepted |
| [0010](ADR-0010-kestra-and-sqlmesh.ru.md) | Kestra и SQLMesh в одном сетапе | proposed |
| [0011](ADR-0011-three-more-setups.ru.md) | Ещё три сетапа: aws, azure-dbx, iceberg-trino-local | proposed |
| [0012](ADR-0012-agent-plugin.ru.md) | Скиллы, хуки и субагенты — один плагин в родителе | proposed |

Формат записи: `Статус`, `Дата`, `Контекст`, `Решение`, `Последствия` и, где это полезно,
`Рассмотренные альтернативы` и `Открытые пункты`. Имя файла: `ADR-NNNN-short-slug.md`, двойник —
`ADR-NNNN-short-slug.ru.md`.

[EN](README.md) | **RU**
