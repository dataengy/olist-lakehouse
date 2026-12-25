[EN](CHANGELOG.md) | **RU**

# CHANGELOG

Одна запись на завершённую спецификацию, новые сверху.

## 000 — Продолжение: общее ядро, шесть сетапов, проверка документации (2026-12-25, in review)

- [ADR-0009](adr/ADR-0009-shared-core-repository.ru.md), accepted: общее ядро — репозиторий
  `olist-lakehouse-core`, подключённый как `core/`; слои raw, core, marts. Вопросы 1 и 8 закрыты.
- [ADR-0010](adr/ADR-0010-kestra-and-sqlmesh.ru.md), proposed: Kestra и SQLMesh в одном сетапе.
- [ADR-0005](adr/ADR-0005-semantic-layer-and-bi.ru.md), по-прежнему proposed: в списке MetricFlow нет ClickHouse.
- `scripts/docs_check.py` с тестами: двойники, переключатели, блоки Mermaid, ссылки и открытые задачи в
  родителе и в каждом полученном сабмодуле (задача T900).
- Архитектура, runbooks и дорожная карта соответствуют тому, что есть: ядро, пакетный путь dagster-clickhouse, шесть сетапов.
- Ядро: README на двух языках и спецификация `core/001`. dagster-clickhouse: документы работающего
  пакетного пути, черновик спецификации 002 для ingest. Архитектура, runbook и черновик спецификации для двух новых сетапов.
- **Проверено:** тесты ядра (4) и dagster-clickhouse (2) проходят. Полная загрузка в ClickHouse для этой
  записи **не повторялась**; код gcp ни разу не запускался в GCP.
- **Не по порядку:** код ядра и dagster-clickhouse появился раньше спецификаций.

## 000 — Базовая линия документации и архитектуры (2026-12-25, in review)

- Spec-Driven Development: [`specs/README.ru.md`](../specs/README.ru.md), [конституция](../specs/constitution.ru.md),
  шаблоны, [спецификация 000](../specs/000-docs-and-architecture/spec.ru.md) с планом и задачами, черновик
  [спецификации 001](../specs/001-local-core-profiles/spec.ru.md); контракт для агентов [`.ai/AGENTS.ru.md`](../.ai/AGENTS.ru.md).
- Архитектура: [обзор](architecture/overview.ru.md), [встроенные схемы](architecture/diagrams.ru.md),
  [модель исходных данных](architecture/data-model.ru.md), [представления C4](architecture/c4/README.ru.md).
- Решения: [ADR-0001](adr/ADR-0001-parent-repo-and-setup-submodules.ru.md) … [ADR-0008](adr/ADR-0008-spec-driven-development.ru.md).
- Runbooks: [локальная разработка](runbooks/local-dev.ru.md), [сабмодули](runbooks/submodules.ru.md), [процесс SDD](runbooks/sdd-workflow.ru.md).
- `.gitmodules`: канонические URL GitHub и локальные соседние клоны в виде комментариев; `.gitignore` для файлов IDE, служебных каталогов агентов и `.env`.
- В каждом репозитории сетапа: README, `docs/architecture.md`, `docs/runbooks/deploy.md`, черновик спецификации развёртывания.
- Русские двойники для каждого парного документа.
- **Не сделано:** запускать нечего; схемы Mermaid проходят парсер Mermaid 12.4.1, но не
  отрисовывались, поэтому их вид на GitHub не проверен; гигиена репозиториев, найденная при ревью, отложена ([задачи](../specs/000-docs-and-architecture/tasks.md)).

[EN](CHANGELOG.md) | **RU**
