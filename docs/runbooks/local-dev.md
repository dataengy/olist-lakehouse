**EN** | [RU](local-dev.ru.md)

# Runbook: local development

The parent has no runnable profile yet. This page says what works today and what the commands will be
once [spec 001](../../specs/001-local-core-profiles/spec.md) is delivered.

## Works today

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
cd olist-lakehouse
git submodule status          # the core and six setups at their pinned commits
python3 scripts/docs_check.py # twins, switchers, links; standard library only
make -C core init test        # tests of the shared core on DuckDB; needs just and uv
```

The setup that runs: [dagster-clickhouse](https://github.com/dataengy/olist-lakehouse-dagster-clickhouse#quick-start).

Reading order: the [README](../../README.md), the [architecture overview](../architecture/overview.md),
the [open questions](../OPEN-QUESTIONS.md), then [`specs/`](../../specs/README.md).

Documentation changes follow the same rules as code: a branch, the English file and its Russian
twin in one commit, a pull request ([SDD workflow](sdd-workflow.md)).

## Planned commands

*Planned, not verified:* none of these exist. They are the contract of
[ADR-0002](../adr/ADR-0002-compose-profiles-and-make-run.md) and spec 001.

| Command | Will do |
|---|---|
| `make help` | List the targets |
| `make init` | Create `.env` from `.env.template` |
| `make doctor` | Check the prerequisites of a profile |
| `make run` | Start a profile, generate and open `scripts/run/index.html` |
| `make test` | Run the checks |

Flow of `make run`: [launching a profile](../architecture/diagrams.md#activity-launching-a-profile).

## Data

The dataset is not in the repository and will not be ([constitution](../../specs/constitution.md),
principle 7). Where it comes from and where it is put: [question 2](../OPEN-QUESTIONS.md).

## Known limits

- No `Makefile`, `Justfile`, `.env.template` or Compose files yet.
- The Mermaid diagrams pass the Mermaid 12.4.1 parser but were not rendered; if one looks wrong on GitHub, report it
  against [spec 000](../../specs/000-docs-and-architecture/spec.md).

**EN** | [RU](local-dev.ru.md)
