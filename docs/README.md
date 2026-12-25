**EN** | [RU](README.ru.md)

# Olist Lakehouse documentation

Olist Lakehouse is a local lakehouse over the Olist e-commerce dataset with six optional
deployment setups. The shared core and the batch path of one setup exist
([what exists today](architecture/overview.md#what-exists-today)); the rest of these documents describes
the agreed target and the way to reach it. Parts that do not exist are marked *planned*; procedures that were not run are marked
*not verified*.

## Index

| File | What it is |
|---|---|
| [architecture/overview.md](architecture/overview.md) | Goals, constraints, quality attributes, building blocks, risks |
| [architecture/diagrams.md](architecture/diagrams.md) | Mental models, data flow diagrams, activity and sequence diagrams |
| [architecture/data-model.md](architecture/data-model.md) | Source tables of the dataset and the planned layers |
| [architecture/c4/](architecture/c4/README.md) | C4 views: context, containers, components |
| [adr/](adr/README.md) | Architecture Decision Records |
| [runbooks/local-dev.md](runbooks/local-dev.md) | Local development |
| [runbooks/submodules.md](runbooks/submodules.md) | Cloning, pin bumps, local clones |
| [runbooks/sdd-workflow.md](runbooks/sdd-workflow.md) | From an idea to a merged change |
| [ROADMAP.md](ROADMAP.md) | Milestones and the specs behind them |
| [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) | Undecided points with defaults |
| [CHANGELOG.md](CHANGELOG.md) | One entry per finished spec, newest first |

Specifications live outside `docs/`: [`specs/`](../specs/README.md). Each setup repository keeps
its own `docs/architecture.md` and `docs/runbooks/deploy.md`.

## Key principle

One core, N setups. What does not depend on a stack is defined once; the local core and each
setup adapt it ([constitution](../specs/constitution.md), principle 2).

## Conventions

- Layout: an arc42-style overview, C4 views, ADRs and runbooks.
- Language: English original with a Russian twin `<name>.ru.md` ([ADR-0007](adr/ADR-0007-bilingual-docs.md)).
- Diagrams: Mermaid inside Markdown; labels stay English in both twins.

**EN** | [RU](README.ru.md)
