**EN** | [RU](ADR-0005-semantic-layer-and-bi.ru.md)

# ADR-0005. Semantic layer and BI: evaluate MetricFlow and Cube, dashboards in Metabase

- Status: proposed
- Date: 2026-12-25

## Context

The README lists MetricFlow, Cube and an "Apache Ossie semantic-model exchange" for the local
core, "semantic model evaluation" for two setups, and Looker with LookML on GCP. It names several
tools and an intent to evaluate, not a choice. Dashboards are in Metabase locally and on Yandex Cloud.

## Decision (proposed)

- Metrics are defined once, as files, independent of the tool that serves them.
- The local core exposes the same metrics through MetricFlow and through Cube, as an evaluation:
  the two are compared on the same questions.
- An exchange format carries the definitions between tools, so that a setup can load them into its
  own semantic layer (LookML on GCP).
- Metabase is the BI tool wherever the README names it; Looker on GCP.

## Consequences

- Plus: the comparison is fair, since both layers answer from the same marts and definitions.
- Minus: two semantic layers double the configuration until one is chosen.
- Minus: an exchange format limits the definitions to what all targets can express.

## Open points

- Which project and version "Apache Ossie" is, and whether it is the exchange format above:
  [question 9](../OPEN-QUESTIONS.md). Nothing is built on it until this is confirmed.
- Whether one layer becomes primary after the evaluation: the same question.
- Looker access for LookML on GCP: [question 12](../OPEN-QUESTIONS.md).

This record becomes `accepted` when question 9 is closed.

**EN** | [RU](ADR-0005-semantic-layer-and-bi.ru.md)
