**EN** | [RU](ADR-0007-bilingual-docs.ru.md)

# ADR-0007. Documentation in English with Russian twins

- Status: accepted
- Date: 2026-12-25

## Context

The repositories are public and serve readers of both languages. The owner's general rule for
project documentation is Russian text with files numbered `01-…`; the owner's other data platform
project uses an English original with a Russian twin for every file. For this project the owner
chose the second pattern.

## Decision

- The English file `<name>.md` is the original. Its Russian twin `<name>.ru.md` sits next to it
  and changes in the same commit.
- Every pair carries a switcher, `**EN** | [RU](<name>.ru.md)` in the original and
  `[EN](<name>.md) | **RU**` in the twin, on the first line, after every later level-1 heading and on the last line.
- Links inside a twin point to twins where they exist. Identifiers (`ADR-NNNN`, spec numbers,
  file names, commands) are not translated.
- Text inside diagrams stays English in both twins: it names components and commands.
- Paired: `README.md`, everything under `docs/`, `specs/README.md`, the constitution, every
  `spec.md`, `.ai/AGENTS.md`. English only: `plan.md`, `tasks.md`, templates, the agent pointer files.
- Files are named by topic, without numeric prefixes.

## Consequences

- Plus: the public face of the project is English; Russian readers lose nothing.
- Minus: every change is written twice. A missing or stale twin is a defect.
- `python3 scripts/docs_check.py` in the parent checks the twins, the switchers and the links of the parent
  and of every checked-out submodule. It is run by hand; there is no CI yet.

**EN** | [RU](ADR-0007-bilingual-docs.ru.md)
