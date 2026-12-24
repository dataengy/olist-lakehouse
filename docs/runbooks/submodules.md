**EN** | [RU](submodules.ru.md)

# Runbook: submodules and local clones

The four setups are git submodules under `setups/` ([ADR-0001](../adr/ADR-0001-parent-repo-and-setup-submodules.md)).
The parent records one commit of each setup: the pin.

Verified on 2026-12-25 with git 2.50 in a scratch repository: the override of a submodule URL,
the `protocol.file.allow` requirement and `git submodule sync`. The push and pull-request steps
were *not verified*: the parent repository has not been pushed yet.

## Clone

```bash
git clone --recurse-submodules https://github.com/dataengy/olist-lakehouse.git
# in a clone made without the flag
git submodule update --init
```

## See the state

```bash
git submodule status
```

| First character | Meaning |
|---|---|
| space | The setup is checked out at the pinned commit |
| `+` | The setup is at another commit than the pin |
| `-` | The setup is not initialised |

## Change a setup and bump its pin

Order matters: the setup's commit is pushed before the parent points at it. Diagram:
[bumping a submodule pin](../architecture/diagrams.md#activity-bumping-a-submodule-pin).

```bash
cd setups/gcp
git switch -c feat/topic            # a submodule is checked out detached: branch first
# edit, commit
git push -u origin feat/topic       # then a pull request in the setup repository

# after the merge into the setup's main
git fetch origin
git switch --detach origin/main
cd ../..
git switch -c chore/bump-gcp
git add setups/gcp
git commit -m "chore(setups): bump gcp"
# then a pull request in the parent
```

## Use local clones

`.gitmodules` lists, as comments, the local sibling clone of each setup: the setup repositories
checked out next to the parent. Leave those lines commented, because `.gitmodules` is tracked and
shared. A machine switches to its local clones in its own git configuration.

In a fresh clone, before the first update:

```bash
git submodule init
git config submodule.setups/gcp.url "$(cd ../olist-lakehouse-gcp && pwd)"
git -c protocol.file.allow=always submodule update
```

`protocol.file.allow=always` is required: git refuses to clone a submodule from a local path by default.

In a clone where the setup is already checked out:

```bash
git config submodule.setups/gcp.url "$(cd ../olist-lakehouse-gcp && pwd)"
git -C setups/gcp remote set-url origin "$(cd ../olist-lakehouse-gcp && pwd)"
```

Back to the canonical URLs from `.gitmodules`:

```bash
git submodule sync
```

## Pitfalls

- **A pin to a commit that was never pushed.** Everyone else's `git submodule update` fails. Push
  the setup branch first; check with `git -C setups/gcp branch -r --contains HEAD`.
- **A local clone without the pinned commit.** With local URLs, the update fails if the sibling
  clone does not have the commit: `git -C ../olist-lakehouse-gcp cat-file -e <commit>`.
- **Committing on a detached HEAD.** The commit is easy to lose; create a branch before editing.
- **`git submodule sync` on a machine that uses local clones** switches it back to GitHub. That is
  what the command is for; re-apply the local URLs if needed.
- **A sibling clone is not the submodule checkout.** `setups/gcp` and `../olist-lakehouse-gcp` are
  two working copies of one repository; a commit made in one reaches the other only through a fetch or a push.

**EN** | [RU](submodules.ru.md)
