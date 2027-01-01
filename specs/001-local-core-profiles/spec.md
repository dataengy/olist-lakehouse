**EN** | [RU](spec.ru.md)

# 001 — Local core profiles

- Status: draft
- Created: 2026-12-25
- Owner: repository owner
- Related: [ADR-0002](../../docs/adr/ADR-0002-compose-profiles-and-make-run.md), [ADR-0003](../../docs/adr/ADR-0003-lakehouse-stack.md),
  [containers of the local core](../../docs/architecture/c4/containers.md), [ROADMAP M1](../../docs/ROADMAP.md#m1--local-core-first-runnable-profile)

## Why

The README promises a lakehouse that runs on a constrained machine, one group of components at a
time. Today nothing is runnable. An engineer who clones the repository cannot load the dataset,
see a table or open a dashboard. This spec defines what "runnable" means for the local core,
before any technology detail is fixed.

## Users and scenarios

### S1 — Run the smallest end-to-end path (P1)

As an engineer with a laptop, I want one command that loads the source data, transforms it,
serves it and shows one dashboard, so that I see the whole path working before adding anything.

Acceptance:
- Given a filled `.env` and the dataset in place, when I run `make run` for the first profile,
  then only the services of that profile start and `scripts/run/index.html` opens in a browser.
- Given the opened page, then it lists each service URL and the next steps.
- [NEEDS CLARIFICATION: which components form the first profile; question 4]

### S2 — Start components independently (P1)

As an engineer with limited memory, I want each profile to start without the others, so that the
machine is never asked for the whole stack.

Acceptance:
- Given one running profile, when I list the running containers, then none belongs to another profile.
- [NEEDS CLARIFICATION: the hardware budget in numbers; question 3]

### S3 — Stop and clean up (P1)

As an engineer, I want one command that stops a profile and frees its resources.

### S4 — Streaming path (P2)

As an engineer, I want order events to flow through a Kafka-API broker into the lakehouse tables,
so that the same data can be studied as a stream.

- [NEEDS CLARIFICATION: what the events are and how they are produced; question 5]
- [NEEDS CLARIFICATION: the roles of Kafka and Redpanda; question 6]

### S5 — Orchestrated runs (P2)

As an engineer, I want the same pipeline to run under Airflow with Cosmos and under Dagster,
as alternative profiles, so that the two orchestrators can be compared on one project.

### S6 — Quality gates (P2)

As an engineer, I want the dbt project checked by dbt_project_evaluator and the datasets checked
against ODCS data contracts, so that a run fails when the model or the data breaks the rules.

### S7 — Metrics and dashboards (P3)

As an analyst, I want metrics defined once and exposed through MetricFlow and through Cube,
with dashboards in Metabase, so that the semantic layers can be compared on the same numbers.

- [NEEDS CLARIFICATION: what "Apache Ossie semantic-model exchange" refers to and its role, and whether MetricFlow answers the metrics on ClickHouse; question 9]

## Requirements

- **FR-001** The local core provides profiles that together cover the components named in the
  README: Kafka, Redpanda, Airflow with Cosmos, Dagster, Spark with Iceberg, ClickHouse, dbt with
  dbt_project_evaluator, MetricFlow, Cube, the Ossie semantic-model exchange, ODCS data contracts, Metabase.
- **FR-002** Every profile starts independently of the others.
- **FR-003** `make run` is the entry point of every runnable profile.
- **FR-004** A run generates `scripts/run/index.html` with concise instructions and the service
  URLs, and opens it in a browser.
- **FR-005** Settings come from `.env`, created from `.env.template` by `make init`. A missing key
  stops the run and names the key and the template.
- **FR-006** `make doctor` reports whether the prerequisites of a profile are met.
- **FR-007** The dataset is not stored in git; the documentation says how to obtain it.
  [NEEDS CLARIFICATION: the source, the way to obtain it and its licence; question 2]
- **FR-008** The stack-independent parts are usable by the setup repositories without the parent
  checked out: they come from the shared core repository (ADR-0009).
- **FR-009** The Iceberg catalog and storage of the local core are named in the plan.
  The plan also says how the marts reach ClickHouse. [NEEDS CLARIFICATION: question 7]
- **FR-010** The local core uses the layers raw, core and marts and the dbt package of the shared core
  (ADR-0009). The plan names the engine that runs dbt.

## Out of scope

- Cloud deployments: they belong to the setup repositories.
- Production concerns: high availability, backups, access control beyond local defaults.
- CI/CD.

## Open questions

Questions 2 to 7 and 9 of [`docs/OPEN-QUESTIONS.md`](../../docs/OPEN-QUESTIONS.md). Question 7 has no default:
the plan of this spec decides it. The others have defaults.

## Done when

- [ ] `make init`, `make doctor` and `make run` work on a fresh clone for the first profile.
- [ ] The run page opens and every URL on it answers.
- [ ] Starting the first profile starts no service of another profile.
- [ ] Stopping the profile leaves no container of it running.
- [ ] The documentation states the measured memory use of each delivered profile.

**EN** | [RU](spec.ru.md)
