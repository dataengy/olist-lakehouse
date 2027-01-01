**EN** | [RU](README.ru.md)

# `specs/` — Spec-Driven Development

Nothing is built in this repository without a specification. A spec says what is needed and why,
a plan says how, tasks say in which steps. Code, Compose files and infrastructure follow an
approved spec, never the other way round ([ADR-0008](../docs/adr/ADR-0008-spec-driven-development.md)).
The same cycle applies inside the shared core in [`core/`](../core) and every setup repository under [`setups/`](../setups).

## Cycle

```mermaid
flowchart LR
    c["constitution.md<br/>principles"] --> s["spec.md<br/>what and why"]
    s --> q{"open<br/>questions?"}
    q -->|yes| cl["clarify with the owner"] --> s
    q -->|no| ap["owner approves"]
    ap --> p["plan.md<br/>how"]
    p --> t["tasks.md<br/>steps"]
    t --> i["implement<br/>one task, one commit"]
    i --> v{"acceptance<br/>criteria met?"}
    v -->|no| t
    v -->|yes| d["done<br/>ROADMAP, CHANGELOG"]
```

| Step | File | Holds | Must not hold |
|---|---|---|---|
| Principles | [`constitution.md`](constitution.md) | Rules every spec and plan obeys | Features |
| Specify | `NNN-slug/spec.md` | Users, scenarios, requirements, acceptance criteria, open questions | Technology choices |
| Plan | `NNN-slug/plan.md` | Stack, structure, phases, risks, links to ADRs and C4 views | New requirements |
| Tasks | `NNN-slug/tasks.md` | Ordered checklist with IDs | Design discussion |

Templates: [`_templates/spec.md`](_templates/spec.md), [`_templates/plan.md`](_templates/plan.md),
[`_templates/tasks.md`](_templates/tasks.md). Step-by-step procedure:
[`docs/runbooks/sdd-workflow.md`](../docs/runbooks/sdd-workflow.md).

## Rules

1. One directory per feature: `specs/NNN-short-slug/`. Numbers are local to a repository and never
   reused. A spec of another repository is referenced as `<setup>/NNN`, for example `gcp/001`.
2. The status in the spec header moves `draft → approved → in progress → in review → done`;
   a replaced spec becomes `superseded`. Only the owner approves a spec and accepts the result.
3. Anything unknown is written as `[NEEDS CLARIFICATION: question]` in the spec. A question that concerns more than
   one repository also gets a row in [`docs/OPEN-QUESTIONS.md`](../docs/OPEN-QUESTIONS.md). A spec is approved only when every marker
   is resolved, has a recorded default or is explicitly assigned to the plan.
4. `plan.md` is written only for an approved spec and starts with a constitution check.
   A technology decision that outlives the feature becomes an ADR.
5. `tasks.md` lists tasks as `- [ ] T001 …`; `[P]` marks tasks that may run in parallel. A task
   that is not done is marked `deferred` with a reason; tasks are never dropped silently.
6. Commits use Conventional Commits with the spec number as the scope: `feat(001): …`, `docs(000): …`.
7. Traceability: every [ROADMAP](../docs/ROADMAP.md) row names its spec, every plan links the ADRs
   and C4 views it relies on.
8. Languages: this file, the constitution and every `spec.md` have a Russian twin
   ([ADR-0007](../docs/adr/ADR-0007-bilingual-docs.md)); `plan.md`, `tasks.md` and the templates are English only.
9. `specs/` holds feature specifications. Data contracts live in `contracts/` of the shared core
   ([ADR-0009](../docs/adr/ADR-0009-shared-core-repository.md)); the place of the semantic model is decided with its own spec.

## Index

| ID | Spec | Status |
|---|---|---|
| 000 | [Documentation and architecture baseline](000-docs-and-architecture/spec.md) | in review |
| 001 | [Local core profiles](001-local-core-profiles/spec.md) | draft |
| 002 | [Agent tooling for every repository](002-agent-tooling/spec.md) | in review |

The [shared core](https://github.com/dataengy/olist-lakehouse-core) has `specs/001-shared-core/spec.md`, referenced as `core/001`.
Setup repositories keep their own specs; each has a draft `specs/001-<setup>-deployment/spec.md`:
[dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse),
[yandex-cloud](https://github.com/dataengy/olist-lakehouse-yandex-cloud),
[gcp](https://github.com/dataengy/olist-lakehouse-gcp),
[databricks-fe](https://github.com/dataengy/olist-lakehouse-databricks-fe),
[sqlmesh-kestra-starrocks](https://github.com/dataengy/olist-lakehouse-sqlmesh-kestra-starrocks),
[dbt2-gcp-duckdb](https://github.com/dataengy/olist-lakehouse-dbt2-gcp-duckdb).

**EN** | [RU](README.ru.md)
