#!/usr/bin/env python3
"""List the commits that only this machine has, in every clone, worktree and submodule checkout of the project.

Usage: python3 stranded.py [folder that holds the clones]   # default: the folder above the current clone
Read-only. It compares with the remote branches known since the last fetch. Standard library only.
"""
import subprocess
import sys
from pathlib import Path


def git(repo, *args):
    """Output of a git command, None when it fails."""
    run = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return run.stdout.strip() if run.returncode == 0 else None


def checkouts(folder):
    """Clones named olist-lakehouse*, their worktrees, and the submodules checked out in any of them."""
    queue, seen = [p.parent for p in sorted(Path(folder).glob("olist-lakehouse*/.git"))], []
    while queue:
        path = queue.pop(0).resolve()
        if path in seen or not (path / ".git").exists():
            continue
        seen.append(path)
        for line in (git(path, "worktree", "list", "--porcelain") or "").splitlines():
            if line.startswith("worktree "):
                queue.append(Path(line[len("worktree "):]))
        # the index, not `git submodule`: that one stops at a broken .gitmodules
        for line in (git(path, "ls-files", "--stage") or "").splitlines():
            if line.startswith("160000 "):
                queue.append(path / line.split("\t", 1)[1])
    return seen


def project(repo):
    """Name of the GitHub repository; a clone without a remote goes by its folder."""
    url = git(repo, "remote", "get-url", "origin") or str(repo)
    return url.rstrip("/").removesuffix(".git").rsplit("/", 1)[-1]


def stranded(folder):
    """(checkout, branch, number of commits, last commit) for every branch that no remote has."""
    repos = {repo: project(repo) for repo in checkouts(folder)}
    found, reported = [], set()
    for repo, name in repos.items():
        unpushed = set((git(repo, "rev-list", "--branches", "HEAD", "--not", "--remotes") or "").split())
        if not unpushed:
            continue
        refs = [line.split() for line in git(repo, "for-each-ref", "--format=%(objectname) %(refname:short)", "refs/heads").splitlines()]
        if git(repo, "symbolic-ref", "-q", "HEAD") is None:
            refs.append([git(repo, "rev-parse", "HEAD"), "HEAD"])
        for sha, ref in refs:
            if sha not in unpushed or (name, ref, sha) in reported:
                continue
            # pushed from another clone: this one only has not fetched since
            others = [other for other in repos if repos[other] == name and other != repo]
            if any(git(other, "rev-list", "--count", sha, "--not", "--remotes") == "0" for other in others):
                continue
            reported.add((name, ref, sha))
            count = git(repo, "rev-list", "--count", sha, "--not", "--remotes")
            found.append((repo, ref, int(count), git(repo, "log", "-1", "--format=%h %s", sha)))
    return found


def main():
    parent = git(Path.cwd(), "rev-parse", "--show-superproject-working-tree") or Path.cwd()  # started in a submodule
    top = git(parent, "rev-parse", "--path-format=absolute", "--git-common-dir")
    folder = sys.argv[1] if len(sys.argv) > 1 else Path(top).parent.parent if top else Path.cwd()
    lines = ["  %s [%s] %d commit(s), last: %s" % row for row in stranded(folder)]
    if lines:
        print("Commits that only this machine has (skill olist:stranded-work):", *lines, sep="\n")


if __name__ == "__main__":
    main()
