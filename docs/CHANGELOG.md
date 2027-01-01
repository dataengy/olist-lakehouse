**EN** | [RU](CHANGELOG.ru.md)

# CHANGELOG

One entry per finished spec, newest first.

## 002 — Agent tooling for every repository (2027-01-01, in review)

- [Spec 002](../specs/002-agent-tooling/spec.md) and [ADR-0012](adr/ADR-0012-agent-plugin.md), proposed: one Claude Code plugin in `.ai/plugin/` with three skills,
  two read-only subagents and two hooks. Every repository has its own `.ai/AGENTS.md` and offers the plugin together with Superpowers and Ponytail.
- Commits of the first review that had stayed on one machine are pushed: eight commits in seven repositories, as draft pull requests.
  The entry "Review of the eight repositories" below described them before they were on GitHub.
- **Shared core, `core/001`:** run on ClickHouse 25.8 with the full dataset: 38 of 38 dbt steps. Only `fct_orders.is_delivered_late` changes its values.
  The separate tests of key parts from the second review are gone: the test of a composite key covers them.
- **gcp:** `teardown` also removes what `deploy` put into Composer; `load_raw` has a test.
- **Checked:** the tests of the hooks, of the documentation check, of the core, of gcp and of dagster-clickhouse; both hooks in a real
  session of Claude Code. **Not checked:** the installation of the plugin from `main`, anything on Google Cloud, the core with Postgres and CDC.

## 000 — Second review and three more setups (2027-01-01, in review)

- [ADR-0011](adr/ADR-0011-three-more-setups.md), proposed: three more setups, aws, azure-dbx and iceberg-trino-local. Each is a private repository
  with a draft spec 001, an architecture page with a table of what runs on macOS, and a runbook stub. No code, not a submodule yet.
- [Questions](OPEN-QUESTIONS.md) 19 to 22 are new: pins of the core, the overlap of iceberg-trino-local with the local core,
  the engines the core is proven on, azure-dbx next to databricks-fe.
- **Shared core, `core/001`:** the parts of composite keys are tested for missing values; the README says how coordinates
  are typed in the contract and when ClickHouse was last run.
- databricks-fe and dbt2-gcp-duckdb cite what parent questions 11 and 16 found on 2027-01-01.
- [ADR-0002](adr/ADR-0002-compose-profiles-and-make-run.md) notes that its count of repositories is the one of its date.
- **Checked:** the documentation check in the parent, the core and the five changed or new setup repositories; 4 tests of the
  core; all Mermaid blocks of the three new repositories parse. **Not checked:** anything in AWS, Azure or Databricks, any
  container of the local setup, the core on Trino, Athena or Databricks SQL, how the diagrams look on GitHub.

## 000 — Review of the eight repositories (2027-01-01, in review)

- **Shared core, `core/001`:** an order delivered on the promised day no longer counts as late: 6,535 late orders instead
  of 7,827 in the published files. The test of a composite key fails on a missing value; an empty CSV gives a clear error.
- [ADR-0010](adr/ADR-0010-kestra-and-sqlmesh.md): SQLMesh 0.237.0 rejects a dbt project on StarRocks; three options for the owner.
- [ADR-0005](adr/ADR-0005-semantic-layer-and-bi.md): MetricFlow documents experimental support of ClickHouse, so a copy of the marts may not be needed: *not verified*, nothing was run.
- [Questions](OPEN-QUESTIONS.md) 7, 9, 10, 11, 13, 15 and 16 are narrowed; 17 (contracts of the marts) and 18 (raw tables of dagster-clickhouse) are new.
- `scripts/docs_check.py`: a spec in progress may have open tasks; links to ignored files, other repositories and wrong case are found.
- [Submodules runbook](runbooks/submodules.md): with a local clone as `origin` a push does not reach GitHub; safe commands and the way back.
- Diagrams and the data model agree with each other and with the published files.
- **Checked:** 8 tests of the script, 4 of the core, the core on the full dataset on DuckDB (38 of 38). **Not checked:** the core change
  on ClickHouse and BigQuery, anything in a cloud, how the diagrams look on GitHub.

## 000 — Follow-up: shared core, six setups, documentation check (2026-12-25, in review)

- [ADR-0009](adr/ADR-0009-shared-core-repository.md), accepted: the shared core is the repository
  `olist-lakehouse-core`, attached as `core/`; layers raw, core, marts. Questions 1 and 8 are closed.
- [ADR-0010](adr/ADR-0010-kestra-and-sqlmesh.md), proposed: Kestra and SQLMesh in one setup.
- [ADR-0005](adr/ADR-0005-semantic-layer-and-bi.md), still proposed: MetricFlow does not list ClickHouse.
- `scripts/docs_check.py` with tests: twins, switchers, Mermaid blocks, links and open tasks, in the parent
  and in every checked-out submodule (task T900).
- Architecture, runbooks and the roadmap follow what exists: the core, the batch path of dagster-clickhouse, six setups.
- Core: README in both languages and spec `core/001`. dagster-clickhouse: documents of the running batch path,
  draft spec 002 for the ingest. Architecture, runbook and draft spec for the two new setups.
- **Checked:** the tests of the core (4) and of dagster-clickhouse (2) pass. The full load into ClickHouse was
  **not repeated** for this entry; the code of gcp was never run on GCP.
- **Out of order:** the code of the core, of dagster-clickhouse and of gcp (on a branch) came before its specs.

## 000 — Documentation and architecture baseline (2026-12-25, in review)

- Spec-Driven Development: [`specs/README.md`](../specs/README.md), the [constitution](../specs/constitution.md),
  templates, [spec 000](../specs/000-docs-and-architecture/spec.md) with its plan and tasks, the draft
  [spec 001](../specs/001-local-core-profiles/spec.md); the agent contract [`.ai/AGENTS.md`](../.ai/AGENTS.md).
- Architecture: [overview](architecture/overview.md), [embedded diagrams](architecture/diagrams.md),
  [source data model](architecture/data-model.md), [C4 views](architecture/c4/README.md).
- Decisions: [ADR-0001](adr/ADR-0001-parent-repo-and-setup-submodules.md) … [ADR-0008](adr/ADR-0008-spec-driven-development.md).
- Runbooks: [local development](runbooks/local-dev.md), [submodules](runbooks/submodules.md), [SDD workflow](runbooks/sdd-workflow.md).
- `.gitmodules`: canonical GitHub URLs with the local sibling clones kept as comments; `.gitignore` for IDE files, agent runtime folders and `.env`.
- Each setup repository: README, `docs/architecture.md`, `docs/runbooks/deploy.md`, a draft deployment spec.
- Russian twins for every paired document.
- **Not done:** nothing is runnable; the Mermaid diagrams pass the Mermaid 12.4.1 parser but were
  not rendered, so their look on GitHub is not verified; the repository hygiene found by the review is deferred ([tasks](../specs/000-docs-and-architecture/tasks.md)).

**EN** | [RU](CHANGELOG.ru.md)
