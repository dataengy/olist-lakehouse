**EN** | [RU](overview.ru.md)

# Architecture overview

The target architecture of Olist Lakehouse, in the order of an arc42 document. Everything here is
*planned* unless stated otherwise. Sources of the statements: the README of the parent and of each
setup, and the decisions in [`../adr/`](../adr/README.md).

## What exists today

As of 2027-01-01, on the `main` branches:

| Part | Exists | Does not exist |
|---|---|---|
| Shared core, `core/` | Contract of nine raw tables, CSV check, dbt package with 8 `core_*` views and 6 marts, tests on DuckDB | Metric definitions, contracts of the marts |
| dagster-clickhouse | Batch path: CSV into ClickHouse, the dbt package of the core, Dagster assets, `make run` | The ingest of its spec 002 (the code is on a branch), Redpanda, Spark with Iceberg, semantic model evaluation, BI |
| gcp | Documentation; the first code is on a branch, not on `main` | Everything else |
| yandex-cloud, databricks-fe, sqlmesh-kestra-starrocks, dbt2-gcp-duckdb | Documentation | Everything else |
| Local core in the parent | Specifications, documentation, `scripts/docs_check.py` | Every profile |

## 1. Goals

| # | Goal | Measured by |
|---|---|---|
| G1 | Show one data path end to end: ingest, lakehouse tables, transformation, serving, metrics, dashboards | The first profile of [spec 001](../../specs/001-local-core-profiles/spec.md) runs |
| G2 | Run on a constrained machine, one group of components at a time | Memory budget per profile ([question 3](../OPEN-QUESTIONS.md)) |
| G3 | Adapt the same path to six stacks without rewriting what does not depend on the stack | A setup changes only its adapter layer ([ADR-0009](../adr/ADR-0009-shared-core-repository.md)) |
| G4 | Make every step explainable: decisions, specs and diagrams precede code | SDD artefacts exist for each delivered item |

## 2. Constraints

- Each setup is a separate repository and must run when cloned alone ([ADR-0001](../adr/ADR-0001-parent-repo-and-setup-submodules.md)).
- Local components start independently through Compose profiles ([ADR-0002](../adr/ADR-0002-compose-profiles-and-make-run.md)).
- The entry point of every runnable profile is `make run`, which generates and opens `scripts/run/index.html`.
- Configuration comes from `.env` files without defaults; data and secrets stay out of git ([constitution](../../specs/constitution.md), principles 6 and 7).
- Documentation is written in English with Russian twins ([ADR-0007](../adr/ADR-0007-bilingual-docs.md)).

## 3. Context

Two kinds of people use the system: an engineer who runs profiles and deploys setups, and an
analyst who reads dashboards and asks for metrics. The only data source is the Olist dataset.
Diagram: [C4 context](c4/README.md).

## 4. Solution strategy

```mermaid
flowchart LR
    src[/"Olist dataset<br/>CSV files"/] --> ing["Ingest<br/>batch load, event replay"]
    ing --> brk[["Broker<br/>Kafka API"]]
    ing --> lh[("Lakehouse tables<br/>Iceberg")]
    brk --> lh
    lh --> tr["Transform<br/>dbt"]
    tr --> srv[("Serving<br/>ClickHouse")]
    srv --> sem["Semantic layer<br/>metrics"]
    sem --> bi["BI<br/>dashboards"]
    orc["Orchestrator"] -.-> ing
    orc -.-> tr
    ctr["Contracts and quality checks"] -.-> lh
    ctr -.-> srv
```

The path is a chain of capabilities. Each capability has one or more technologies in the local core
and may have another in a setup. The table lists only what the READMEs state; "not stated" means the
README is silent and a spec has to decide.

| Capability | Local core | dagster-clickhouse | yandex-cloud | gcp | databricks-fe | sqlmesh-kestra-starrocks | dbt2-gcp-duckdb |
|---|---|---|---|---|---|---|---|
| Broker | Kafka, Redpanda | Redpanda (Kafka API) | Managed Kafka | Pub/Sub | Kafka, optional | not stated | not stated |
| Orchestration | Airflow with Cosmos, Dagster | Dagster | Airflow with Cosmos | Composer | not stated | Kestra | not stated |
| Processing and tables | Spark with Iceberg | Spark with Iceberg | Spark with Iceberg, Trino | BigQuery | Databricks; Iceberg optional | Iceberg; the writer is not stated | DuckDB |
| Serving | ClickHouse | ClickHouse | ClickHouse | ClickHouse Cloud | not stated | StarRocks | not stated |
| Transformation | dbt with dbt_project_evaluator | dbt package of the core | dbt through Cosmos | dbt package of the core | dbt package of the core | SQLMesh or dbt: open | dbt 2.0 |
| Semantic layer | MetricFlow, Cube, Ossie exchange | semantic model evaluation | semantic layer evaluation | Looker / LookML | not stated | not stated | not stated |
| BI | Metabase | not stated | Metabase | Looker | not stated | not stated | not stated |
| Data contracts | ODCS | ODCS contract of the core | not stated | not stated | not stated | not stated | not stated |

Where a setup uses the [shared core](https://github.com/dataengy/olist-lakehouse-core), the core settles two
rows for it: transformation is the dbt package of the core, and the raw tables follow its ODCS contract.

## 5. Building blocks

- **Parent repository**: the local core, the specs and this documentation. Containers of the local
  core: [C4 containers](c4/containers.md); the run launcher in detail: [C4 components](c4/components.md).
- **Setup repositories**: one per stack, each with its own containers and deployment view in its
  `docs/architecture.md`.
- **Shared core**: the stack-independent part, in the repository [olist-lakehouse-core](https://github.com/dataengy/olist-lakehouse-core).
  The parent and the setups attach it as the submodule `core/` ([ADR-0009](../adr/ADR-0009-shared-core-repository.md)).

## 6. Runtime and deployment

- Runtime scenarios (profile launch, one batch load, a submodule pin bump): [diagrams](diagrams.md).
- Deployment of the local core: one machine with a Compose runtime. Deployment of each setup: its own repository.

## 7. Data

Source tables and layers: [data model](data-model.md).

## 8. Quality attributes

| Attribute | What it means here | How it is kept |
|---|---|---|
| Runnable on small hardware | A profile fits the agreed memory budget | Independent Compose profiles; measured memory use in the docs |
| Reproducible | A fresh clone reaches a working profile with documented commands only | `make init`, `make doctor`, `make run`; `.env.template` |
| Portable | The stack-independent core is not rewritten per setup | One core, N setups; contracts and metric definitions as files |
| Explainable | Each technology has a decision record and a diagram | ADRs, C4 views, specs |
| Cost-safe | A cloud setup cannot run unnoticed | Cost drivers and teardown documented before the first deployment |
| Honest | Documents do not claim more than was checked | *planned* and *not verified* marks |

## 9. Decisions

The register with statuses: [`../adr/README.md`](../adr/README.md).

## 10. Risks and technical debt

| Risk | Consequence | Mitigation |
|---|---|---|
| Consumers pin different commits of the shared core | The setups answer the same question differently | Pins move through pull requests; the [runbook](../runbooks/submodules.md#change-the-shared-core) lists the order |
| The code of the core and of dagster-clickhouse was written before its spec | The process exists on paper only | The specs were written after the fact; new work starts from a spec ([constitution](../../specs/constitution.md), principle 1) |
| dagster-clickhouse keeps its raw tables in ClickHouse, not in Iceberg | The setup differs from [ADR-0003](../adr/ADR-0003-lakehouse-stack.md) | Its spec 001 decides: add Spark with Iceberg, or record the deviation in an ADR |
| The component list of the local core is long | The local core never reaches a working state | Deliver the first profile ([question 4](../OPEN-QUESTIONS.md)) before any other |
| Free-tier and managed-service limits are unknown | A setup is designed around a feature that does not exist | Validate limits before design ([questions 11–13](../OPEN-QUESTIONS.md)) |
| Diagrams precede code | Documents drift from what is built | The spec that builds a part updates its diagram; *planned* marks are removed only then |
| Two orchestrators and two semantic layers | Double maintenance | They are alternative profiles over one dbt project and one set of metrics |
| The dataset's licence | Samples in a public repository may not be allowed | [Question 2](../OPEN-QUESTIONS.md); data stays outside git by default |

## 11. Glossary

| Term | Meaning |
|---|---|
| Local core | The Compose profiles in the parent repository |
| Shared core | The repository `olist-lakehouse-core`: what does not depend on a stack |
| Setup | A deployment of the same data path on one stack, in its own repository under `setups/` |
| Profile | A group of local services that starts on its own |
| Run page | `scripts/run/index.html`, generated by `make run` |
| GSMC | A local clone of a git submodule's repository, kept next to the parent |
| SDD | Spec-Driven Development: spec, plan, tasks, then code |
| ODCS | Open Data Contract Standard, the format of the data contracts |

**EN** | [RU](overview.ru.md)
