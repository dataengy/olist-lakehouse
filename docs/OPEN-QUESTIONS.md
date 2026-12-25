**EN** | [RU](OPEN-QUESTIONS.ru.md)

# Open questions

Every question has a default where one is reasonable: if nobody decides, the default applies and
is recorded in an ADR or in the spec. A closed question stays in the table, struck through, with
a link to the decision. Numbers are never reused.

| # | Question | Default | Raised by | Blocks |
|---|---|---|---|---|
| 1 | Where does the stack-independent core live, and how does a setup that is cloned alone get it? The README asks both for reusable profiles in the root and for setups that run without the parent. Candidates: (a) the parent root, with setups vendoring a released copy; (b) a separate core repository consumed by the parent and by every setup as a package or submodule; (c) each setup embeds the parent as its own submodule. | None; being designed as a separate task | [000](../specs/000-docs-and-architecture/spec.md), [ADR-0001](adr/ADR-0001-parent-repo-and-setup-submodules.md) | Plan of [001](../specs/001-local-core-profiles/spec.md), every setup spec |
| 2 | Source data: is it the public Olist Brazilian E-Commerce dataset, how is it obtained, and what does its licence allow for samples kept in a repository? | That dataset, downloaded by the engineer into a data folder outside git; only small synthetic fixtures in the repositories | [001](../specs/001-local-core-profiles/spec.md) FR-007, [data model](architecture/data-model.md) | First profile |
| 3 | "Constrained hardware" in numbers: total memory of the machine and the budget of one profile. | A 16 GB machine; any single profile fits in 8 GB | [001](../specs/001-local-core-profiles/spec.md) S2 | Acceptance of every profile |
| 4 | Which components form the first runnable profile? | The batch path without a broker and an orchestrator: Spark with Iceberg, dbt, ClickHouse, Metabase | [001](../specs/001-local-core-profiles/spec.md) S1 | M1 |
| 5 | What do the streams carry and what produces them? | A replay of the order tables as order events in the order of their timestamps | [001](../specs/001-local-core-profiles/spec.md) S4 | Streaming |
| 6 | Kafka and Redpanda are both listed for the local core. What is the role of each? | Redpanda by default; Kafka as an alternative profile that proves the pipeline needs only the Kafka API | [001](../specs/001-local-core-profiles/spec.md) S4 | Streaming |
| 7 | Iceberg catalog and storage in the local core. | None; decided in the plan of 001 and recorded in an ADR | [001](../specs/001-local-core-profiles/spec.md) FR-009, [ADR-0003](adr/ADR-0003-lakehouse-stack.md) | First profile |
| 8 | Layer names, and the engine that runs dbt in the local core and in each setup. | Three layers: raw (as landed), core (cleaned and conformed), marts (served); names fixed by an ADR before the first model | [001](../specs/001-local-core-profiles/spec.md) FR-010, [ADR-0003](adr/ADR-0003-lakehouse-stack.md) | First model |
| 9 | Semantic layer: is one of MetricFlow and Cube primary, and what exactly is the "Apache Ossie semantic-model exchange" named in the README (project, version, role)? | Both layers are evaluated on the same metrics; nothing is built on Ossie until the project and its version are confirmed | [001](../specs/001-local-core-profiles/spec.md) S7, [ADR-0005](adr/ADR-0005-semantic-layer-and-bi.md) | Metrics and BI |
| 10 | In which order are the setups built? | dagster-clickhouse (closest to the local core, no cloud cost), then yandex-cloud, gcp, databricks-fe | [ROADMAP](ROADMAP.md) | M3 |
| 11 | Databricks Free Edition: which limits apply to external storage, Kafka connectivity, Iceberg and AWS IAM? | Limits are tested and written down before any design; every integration is treated as optional | `databricks-fe/001` | databricks-fe |
| 12 | GCP: the roles of BigQuery and ClickHouse Cloud next to each other, and access to a Looker instance for LookML. | BigQuery holds and transforms the data, ClickHouse Cloud serves it for comparison with the other setups; LookML is kept in the repository and validated where an instance is available | `gcp/001` | gcp |
| 13 | Yandex Cloud: the role of Trino next to Spark and ClickHouse, which components are managed services, and the monthly cost ceiling. | Spark writes the tables, Trino queries them interactively, ClickHouse serves the marts; the ceiling is set before the first deployment | `yandex-cloud/001` | yandex-cloud |
| 14 | ~~Documentation layout and language: the owner's general rule (Russian documents numbered `01-…`) or the English and Russian twin pattern?~~ | **Decided** in [ADR-0007](adr/ADR-0007-bilingual-docs.md): English original with a Russian twin | [000](../specs/000-docs-and-architecture/spec.md) | closed |
| 15 | sqlmesh-kestra-starrocks: who writes the Iceberg tables that StarRocks reads, which Iceberg catalog and storage are used, how SQLMesh models relate to the shared dbt package of the core, and what the deployment target is. | None; decided in the setup's spec 001 | owner's request, 2026-12-25 | sqlmesh-kestra-starrocks |
| 16 | dbt2-gcp-duckdb: what "dbt 2.0" means here while the core pins `dbt-core` below 2, where DuckDB runs, which GCP services the setup uses, and how it differs from the gcp setup. | None; decided in the setup's spec 001 | owner's request, 2026-12-25 | dbt2-gcp-duckdb |

**EN** | [RU](OPEN-QUESTIONS.ru.md)
