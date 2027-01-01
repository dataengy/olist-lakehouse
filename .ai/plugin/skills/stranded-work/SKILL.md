---
name: stranded-work
description: Use when a session starts with "Commits that only this machine has", before reviewing the olist-lakehouse repositories or describing what is done in them, before removing a worktree or a clone, or when a document mentions a change that the code does not have.
---

# Commits that no remote has

A commit in a submodule of a worktree is invisible to `git status` of the parent, to GitHub and to every other clone.

## Steps

1. List them: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/stranded.py"` (add the folder that holds the clones when run from
   elsewhere). It compares with the last fetch; run `git fetch` in a clone that looks wrong.
2. Find the owner of each: another live session may be working on it. Ask that session, or the user. Leave branches named
   `wip/…` to their author.
3. Bring yours to the clone next to the parent, without touching the worktree:
   `git -C <clone> fetch <checkout from the list> <branch>:<branch>`
4. Look for conflicts with open branches before merging: `git merge-tree --write-tree <branch> <other branch>`
5. Run the checks of that repository, push the branch, open a draft pull request.
6. Run step 1 again. Remove a worktree or a clone only when it is no longer listed and its `git status` is clean.

Commits of someone else are reported, not pushed.
