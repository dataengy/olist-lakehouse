**EN** | [RU](sdd-workflow.ru.md)

# Runbook: SDD workflow

From an idea to a merged change. Rules: [`specs/README.md`](../../specs/README.md); the reasons:
[ADR-0008](../adr/ADR-0008-spec-driven-development.md); the picture:
[the SDD cycle](../architecture/diagrams.md#activity-the-sdd-cycle).

## 1. Find or create the spec

Look in the index of [`specs/README.md`](../../specs/README.md) (or of the setup repository).

- The change fits an approved spec: skip to step 5 and add a task.
- It does not: create the next number.

```bash
git switch -c docs/NNN-short-slug
mkdir specs/NNN-short-slug
cp specs/_templates/spec.md specs/NNN-short-slug/spec.md
```

Only the parent has the templates and an index file. In the core or in a setup, copy the template from the
parent; the `specs/` directory itself is the index.

## 2. Write the spec

- Why, users and scenarios, requirements, out of scope, "Done when". No technology.
- Every unknown becomes `[NEEDS CLARIFICATION: …]` and a row in [`OPEN-QUESTIONS.md`](../OPEN-QUESTIONS.md), with a default where one is reasonable.
- Write the Russian twin `spec.ru.md` in the same commit.
- Add the spec to the index and to the [ROADMAP](../ROADMAP.md).

## 3. Get it approved

Open a pull request with the spec only. The owner answers the questions or accepts the defaults,
then sets `Status: approved`. A marker
without a default is either resolved or explicitly assigned to the plan; otherwise the spec is not approved.

## 4. Plan

```bash
cp specs/_templates/plan.md specs/NNN-short-slug/plan.md
```

- Start with the constitution check; a "no" needs a reason.
- Name the stack here, not in the spec. A choice that outlives the feature becomes an ADR:
  copy the format of an existing record in [`../adr/`](../adr/README.md), take the next number,
  add it to the register, write the twin.
- List the C4 views and diagrams the change will alter.

## 5. Tasks

```bash
cp specs/_templates/tasks.md specs/NNN-short-slug/tasks.md
```

Small steps with IDs, ordered; `[P]` for those that can run in parallel.

## 6. Implement

- One task, one commit: `feat(NNN): …`, `fix(NNN): …`, `docs(NNN): …`. Tick the task in the same commit.
- A task that will not be done moves to "Deferred" with a reason.
- A change in a setup follows the [submodules runbook](submodules.md).

## 7. Close

- Every "Done when" item is proven by its command or review step; the result goes into the pull request.
- Update the diagrams and remove *planned* marks only for what now exists.
- Set the spec to `in review`, add a [CHANGELOG](../CHANGELOG.md) entry, update the ROADMAP status.
- After the owner accepts: `done`.

## Checks before a pull request

```bash
python3 scripts/docs_check.py
```

It covers the parent and every checked-out submodule and exits with code 1 when a rule is broken:

- every paired Markdown file has its `.ru.md` twin, and both have the switcher on the first and the last line;
- both twins contain the same Mermaid blocks;
- relative links and anchors resolve to files of the same repository, and a Russian file links to Russian twins;
- once a spec is `in review` or `done`, its `tasks.md` has no unchecked task outside "Deferred".

It does not check that the Russian text says the same as the English one, that Mermaid renders, that
external links open, or links written as `[text][ref]` or HTML. The tests of the script itself: `python3 scripts/test_docs_check.py`.

**EN** | [RU](sdd-workflow.ru.md)
