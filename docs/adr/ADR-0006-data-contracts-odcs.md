**EN** | [RU](ADR-0006-data-contracts-odcs.ru.md)

# ADR-0006. Data contracts in ODCS

- Status: accepted
- Date: 2026-12-25 (records the README)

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

- The ODCS version and the checking tool are fixed by the spec that introduces the contracts.
- Where the contract files live follows from [question 1](../OPEN-QUESTIONS.md); the directory name
  `spec/` is reserved for them ([`specs/README.md`](../../specs/README.md), rule 9).

**EN** | [RU](ADR-0006-data-contracts-odcs.ru.md)
