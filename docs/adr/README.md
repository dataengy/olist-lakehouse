**EN** | [RU](README.ru.md)

# ADR

Architecture Decision Records: context, decision, consequences. Numbering is global and never
reused. An accepted decision is not rewritten; a new ADR supersedes it. A line `Later` under the date
points to records that closed an open point. The first records write
down what the README already states; the owner confirms their statuses with
[spec 000](../../specs/000-docs-and-architecture/spec.md).

| ADR | Topic | Status |
|---|---|---|
| [0001](ADR-0001-parent-repo-and-setup-submodules.md) | Parent repository with standalone setup submodules | accepted |
| [0002](ADR-0002-compose-profiles-and-make-run.md) | Compose profiles and one `make run` entry point with a generated run page | accepted |
| [0003](ADR-0003-lakehouse-stack.md) | Lakehouse stack: Kafka-API ingestion, Iceberg on Spark, ClickHouse for serving | accepted; catalog open |
| [0004](ADR-0004-orchestration-per-setup.md) | Orchestration differs per setup, transformations do not | accepted |
| [0005](ADR-0005-semantic-layer-and-bi.md) | Semantic layer and BI: evaluate MetricFlow and Cube, dashboards in Metabase | proposed |
| [0006](ADR-0006-data-contracts-odcs.md) | Data contracts in ODCS | accepted |
| [0007](ADR-0007-bilingual-docs.md) | Documentation in English with Russian twins | accepted |
| [0008](ADR-0008-spec-driven-development.md) | Spec-Driven Development | accepted |
| [0009](ADR-0009-shared-core-repository.md) | The shared core is its own repository, consumed as the submodule `core/`; layers raw, core, marts | accepted |
| [0010](ADR-0010-kestra-and-sqlmesh.md) | Kestra and SQLMesh in one setup | proposed |
| [0011](ADR-0011-three-more-setups.md) | Three more setups: aws, azure-dbx, iceberg-trino-local | proposed |
| [0012](ADR-0012-agent-plugin.md) | Agent skills, hooks and subagents are one plugin in the parent | proposed |

Format of a record: `Status`, `Date`, `Context`, `Decision`, `Consequences`, and where it helps
`Alternatives considered` and `Open points`. File name: `ADR-NNNN-short-slug.md` with a twin
`ADR-NNNN-short-slug.ru.md`.

**EN** | [RU](README.ru.md)
