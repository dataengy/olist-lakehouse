**EN** | [RU](ADR-0006-data-contracts-odcs.ru.md)

# ADR-0006. Data contracts in ODCS

- Status: accepted
- Date: 2026-12-25 (records the README)
- Later: [ADR-0009](ADR-0009-shared-core-repository.md) puts the contracts into the shared core; the first one covers the raw tables

## Context

The same datasets are produced on five stacks. Without a written agreement on what a dataset
contains, "the same path" cannot be checked: each setup would be correct by its own definition.

## Decision

- The source datasets and the served marts are described by data contracts in the Open Data
  Contract Standard (ODCS).
- Contracts are files in the repository, part of the stack-independent core. A setup validates its
  output against the same contracts as the local core.
- A run fails when a dataset breaks its contract.

## Consequences

- Plus: one definition of "correct" for every setup.
- Plus: contracts are reviewable text and versioned with the models.
- Minus: each engine needs its own way to check a contract; the check is part of each setup's adaptation.

## Open points

- ~~The ODCS version, the checking tool and the place of the files~~: `contracts/` of the shared core, in ODCS 3.2.0. No separate
  checking tool is chosen: the core compares CSV headers with the contract, the dbt tests check the keys.
- Who writes the contracts of the marts and when: [question 17](../OPEN-QUESTIONS.md).

**EN** | [RU](ADR-0006-data-contracts-odcs.ru.md)
