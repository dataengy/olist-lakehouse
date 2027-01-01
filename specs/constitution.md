**EN** | [RU](constitution.ru.md)

# Constitution

- Status: draft, written on 2026-12-25 from the README and the owner's working rules; the owner reviews it together with [spec 000](000-docs-and-architecture/spec.md)
- Applies to: this repository, the shared core in [`core/`](../core) and every setup repository under [`setups/`](../setups)

Every spec and every plan is checked against these principles. A plan that breaks one says so
openly and explains why. Changing a principle takes an ADR.

## Principles

1. **Spec before code.** No code, Compose file or infrastructure without an approved spec
   ([`specs/README.md`](README.md)).
2. **One core, N setups.** Whatever does not depend on a stack (the data model, transformations,
   contracts, metric definitions) is defined once, in the shared core repository
   ([ADR-0009](../docs/adr/ADR-0009-shared-core-repository.md)). A setup only adapts it to its stack.
3. **Every setup runs alone.** A setup repository cloned by itself starts with its own `make run`;
   it never needs the parent checked out.
4. **Constrained hardware first.** Local components start independently through Compose profiles.
   No scenario requires the whole stack at once.
5. **One entry point.** `make run` starts a profile, generates `scripts/run/index.html` with
   instructions and service URLs, and opens it. `Makefile` targets stay thin; logic lives in the `Justfile`.
6. **Configuration from `.env` files only.** No defaults in code or configs. A missing key fails
   fast and names the key and the template to fill. Secrets never enter a repository.
7. **Data stays out of git.** Datasets and derived artefacts are not committed, neither directly
   nor through LFS. A repository holds only a link to the data and an ignore rule.
8. **Decisions are recorded.** A decision that outlives one feature is an ADR. An accepted ADR is
   superseded by a new one, not rewritten.
9. **Two languages.** The English file is the original; its Russian twin changes in the same commit.
10. **Say what is not verified.** Things that are not built are marked *planned*; procedures that
    were not run are marked *not verified*. No document claims more than was checked.
11. **Cloud costs are bounded.** A cloud setup documents its cost drivers and its teardown before
    the first deployment. Nothing is left running by default.

**EN** | [RU](constitution.ru.md)
