[EN](CHANGELOG.md) | **RU**

# CHANGELOG

Одна запись на завершённую спецификацию, новые сверху.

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
