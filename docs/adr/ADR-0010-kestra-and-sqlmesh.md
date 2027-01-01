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

What the tools document (read on 2026-12-25 and 2027-01-01, nothing was run):

- SQLMesh lists StarRocks among its engines and can run an existing dbt project, but not both at once: the
  [list of dbt targets](https://github.com/SQLMesh/sqlmesh/blob/v0.237.0/sqlmesh/dbt/target.py) in 0.237.0, the latest
  release, and on its `main` has no `starrocks`; any other type ends with "not supported".
- SQLMesh cannot keep its own state in StarRocks; it recommends Postgres for that.
- A dbt adapter for StarRocks exists: `dbt-starrocks` 1.12.3, 2026-11-30.
- Kestra has a task for the SQLMesh CLI and one for the dbt CLI.
- StarRocks reads Iceberg through an external catalog and, since 3.1, creates Iceberg tables and
  writes to them.

## Decision (proposed)

- Kestra is the orchestrator of this setup only. It schedules and observes; it holds no business logic.
- SQLMesh runs the dbt package of the shared core. The models are not rewritten. **Not possible with SQLMesh
  0.237.0**; the owner chooses one of the options below before this record can be accepted.
- StarRocks takes the serving role that ClickHouse has in [ADR-0003](ADR-0003-lakehouse-stack.md),
  in this setup only. It also runs the transformations and reads the raw Iceberg tables through an external catalog.
- ADR-0004 stays as it is. If this record is accepted, it adds Kestra to the list of orchestrators
  and SQLMesh as a second way to run the same models.

## Options for the transformation

| Option | Keeps one set of models | Keeps SQLMesh |
|---|---|---|
| (a) Kestra runs the package with dbt and `dbt-starrocks` | yes | no |
| (b) A StarRocks target is added to the dbt support of SQLMesh, upstream or in a fork | yes | yes |
| (c) Own SQLMesh models in the setup | no, breaks principle 2 of the [constitution](../../specs/constitution.md) | yes |

Recommended: (a), the only one that needs neither a fork nor a second definition of the models. The setup would then lose
the comparison of transformation tools, which is its point; (b) keeps it at the price of code in another project.

## Consequences

- Plus: the setups can be compared on the transformation tool while the models stay the same.
- Minus: the SQL of the core has to be portable to one more engine.
- Minus: if SQLMesh stays, the setup also needs a database for its state.
- Minus: on StarRocks SQLMesh does not replace a fully rebuilt table in one step, so a reader can see an empty or
  partial mart; its documentation calls the adapter a community contribution.

## Open points

- ~~Whether SQLMesh accepts a dbt project whose target is StarRocks~~: it does not (source of 0.237.0 read on
  2027-01-01). Open instead: which option of the table above.
- Whether the SQL of the core runs on StarRocks: *not verified*.
- Who writes the Iceberg tables, their catalog and storage, and the deployment target:
  [question 15](../OPEN-QUESTIONS.md).

The record becomes `accepted` when the owner has chosen an option.

**EN** | [RU](ADR-0010-kestra-and-sqlmesh.ru.md)
