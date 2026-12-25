**EN** | [RU](ADR-0010-kestra-and-sqlmesh.ru.md)

# ADR-0010. Kestra and SQLMesh in one setup

- Status: proposed
- Date: 2026-12-25

## Context

The setup sqlmesh-kestra-starrocks brings three technologies that no accepted record covers: Kestra
as the orchestrator, SQLMesh as the transformation tool, StarRocks as the serving store.
[ADR-0004](ADR-0004-orchestration-per-setup.md) lets every setup choose its orchestrator, but says
that transformations stay in dbt. [ADR-0009](ADR-0009-shared-core-repository.md) puts them into one
dbt package. Models rewritten for SQLMesh would be a second definition of the same logic.

What the tools document (read on 2026-12-25, nothing was run):

- SQLMesh lists StarRocks among its engines and can run an existing dbt project.
- Kestra has a task for the SQLMesh CLI and one for the dbt CLI.
- StarRocks reads Iceberg through an external catalog and, since 3.1, creates Iceberg tables and
  writes to them.

## Decision (proposed)

- Kestra is the orchestrator of this setup only. It schedules and observes; it holds no business logic.
- SQLMesh runs the dbt package of the shared core. The models are not rewritten.
- StarRocks takes the serving role that ClickHouse has in [ADR-0003](ADR-0003-lakehouse-stack.md),
  in this setup only.
- ADR-0004 stays as it is. If this record is accepted, it adds Kestra to the list of orchestrators
  and SQLMesh as a second way to run the same models.

## Consequences

- Plus: the setups can be compared on the transformation tool while the models stay the same.
- Minus: the SQL of the core has to be portable to one more engine.
- Minus: if SQLMesh cannot run the package on StarRocks, the setup needs its own models. That breaks
  principle 2 of the [constitution](../../specs/constitution.md) and needs a separate decision of the owner.

## Open points

- Whether SQLMesh accepts a dbt project whose target is StarRocks: *not verified*; the first task of
  the setup's plan.
- Who writes the Iceberg tables, their catalog and storage, and the deployment target:
  [question 15](../OPEN-QUESTIONS.md).

The record becomes `accepted` when the owner confirms it and the first open point is checked.

**EN** | [RU](ADR-0010-kestra-and-sqlmesh.ru.md)
