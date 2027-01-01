---
name: core-change
description: Use when changing olist-lakehouse-core (dbt models, macros, tests, the ODCS contract, olist_core Python code), when moving a `core` submodule pin in a setup, or when a core model passes on DuckDB and fails or gives other numbers on ClickHouse or another warehouse.
---

# Changing the shared core

The tests of the core run on DuckDB only, and every setup runs the same SQL on another engine. A core change is
proven when it has also run on ClickHouse through `olist-lakehouse-dagster-clickhouse`.

## Steps

1. Work in the clone of `olist-lakehouse-core`, never inside `core/` of a setup. A new or changed column, table, test or
   rule goes into `specs/001-shared-core/spec.md` and its Russian twin first, and the owner approves it: **REQUIRED**
   `olist:sdd`. Only a bug against the approved spec skips this.
2. Read "Rules of portable SQL" in the README of the core. Add a fixture row that fails without the change.
3. `uv run pytest -q` in the core, then commit.
4. Run the same commit on ClickHouse with the full dataset. It takes a few minutes, uses its own container and temporary
   clones, and removes both:

   ```bash
   bash "${CLAUDE_PLUGIN_ROOT}/scripts/core_on_clickhouse.sh" <core clone> <dagster-clickhouse clone> <folder with the CSV files> \
     "select countIf(is_delivered_late), count() from olist.fct_orders"
   ```

   The last argument is optional: a query on the numbers the change is meant to move. Run it on `main` of the core too,
   to have the numbers before the change.
5. Write in the pull request which columns change their values and by how much, or that none do. This is what a setup
   has to expect when it moves its pin.
6. Push and open a draft pull request. The owner merges it; only then each setup moves its pin to the merged commit, with its
   own run. Pins are commits, not tags, until question 19 in `docs/OPEN-QUESTIONS.md` of the parent is decided.

## Common mistakes

| Mistake | Instead |
|---|---|
| "It passed on DuckDB" in the pull request, nothing about ClickHouse | Run step 4, or write *not verified on ClickHouse* |
| `cast(x as date)` on a column that may be null | `dbt.date_trunc('day', x)`; ClickHouse does not cast `NULL` to a date |
| A left join expected to give `NULL` | It does on ClickHouse only with `join_use_nulls = 1`, which the setup sets |
| The pin of a setup points at an unmerged commit | Merge the core first |
