**EN** | [RU](spec.ru.md)

# 002 — Agent tooling for every repository

- Status: in review
- Created: 2027-01-01
- Owner: repository owner
- Related: [ADR-0012](../../docs/adr/ADR-0012-agent-plugin.md), ADR-0007, ADR-0008, `.ai/AGENTS.md`

The owner asked for this work directly on 2027-01-01: skills, hooks, subagents and the combination of Spec-Driven
Development, Superpowers and Ponytail in every repository. Merging the pull request is the approval of this spec.

## Why

Only the parent has a contract for agents. An agent that opens a setup or the core alone sees no rules. On 2027-01-01
a review also found commits in seven repositories that had been described as done in the parent and never pushed: they
sat in the submodules of a worktree. Nothing warned about them.

## Users and scenarios

### S1 — One repository opened alone (P1)

As an agent working in a lone clone of the core or of a setup, I want the rules and the state of that repository, so
that I do not need the parent checkout to work by them.

Acceptance:
- Given any of the eleven repositories cloned alone, when an agent reads the root `AGENTS.md`, then it finds what the
  repository is, its state, its commands and the way of working.

### S2 — The same skills everywhere (P1)

As the owner, I want one copy of the project skills, hooks and subagents, so that they do not drift between repositories.

Acceptance:
- Given a repository trusted in Claude Code, when a session starts, then the plugins `olist`, `superpowers` and
  `ponytail` are offered by its `.claude/settings.json`.

### S3 — No work stays on one machine (P1)

As the owner, I want to hear about commits that no remote has, so that a review does not describe work nobody else can see.

Acceptance:
- Given a commit on a local branch of a clone, of a worktree or of a submodule inside one, when a session starts, then
  the session is told the checkout, the branch and the commit.
- Given the same commit pushed from another clone, then nothing is reported.

### S4 — Documents are checked before a commit (P2)

As the owner, I want a commit stopped when a Markdown file changed in it breaks a documentation rule.

Acceptance:
- Given a changed Markdown file without its twin, when the agent runs `git commit`, then the commit is stopped with the error.
- Given errors only in files that did not change, then the commit goes through.

## Requirements

- **FR-001** Every repository has `.ai/AGENTS.md` with a Russian twin, a root `AGENTS.md` symlink and the Claude Code pointer files.
- **FR-002** Skills, hooks and subagents live once, as a Claude Code plugin in `.ai/plugin/` of the parent.
- **FR-003** Every repository names the three plugins in `.claude/settings.json`; personal settings stay in `settings.local.json`, out of git.
- **FR-004** The way of working has one order: spec and approval, plan, tests first, the smallest complete change, proof, commit and push.
- **FR-005** Hooks use the Python standard library only, and never change a file or a branch.
- **FR-006** Agents other than Claude Code follow the same rules through `AGENTS.md`; the scripts of the plugin also run by hand.

## Out of scope

- Merging, tagging and moving submodule pins: these stay decisions of the owner.
- Continuous integration on GitHub.
- Skills for a cloud or a warehouse: vendor plugins already have them.

## Open questions

| # | Question | Default if nobody decides |
|---|---|---|
| 1 | [NEEDS CLARIFICATION: Should GitHub Actions run the documentation check and the tests of the core on every pull request?] | Not yet; the hook and the local commands are the only check |

## Done when

- [x] The tests of the plugin scripts pass, and `claude plugin validate` accepts the plugin and the marketplace.
- [x] `scripts/docs_check.py` reports no error in any repository that got the files.
- [ ] The pull requests are merged, and the plugin is installed from `main` in a fresh clone.

**EN** | [RU](spec.ru.md)
