#!/usr/bin/env python3
"""PreToolUse hook: stop `git commit` when a changed Markdown file breaks a documentation rule.

Reads the hook input from stdin; exit code 2 stops the command and shows stderr to the agent.
Errors in files that did not change never stop a commit.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from docs_check import check

# only options may stand between `git` and `commit`, so `git log --grep commit` is not a commit
COMMIT = re.compile(r"""\bgit(?:\s+-[cC]\s+(?:"[^"]*"|'[^']*'|\S+)|\s+--?[\w-]+(?:=\S+)?)*\s+commit(?![\w-])""")
FOLDER = re.compile(r"""(?:\bcd|\s-C)\s+["']?([^\s"';&|]+)""")


def git(repo, *args):
    run = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return run.stdout if run.returncode == 0 else ""


def repository(command, cwd):
    """Repository the commit goes to: the last `cd` or `-C` before it, else the folder of the session."""
    folder = Path(cwd)
    for name in FOLDER.findall(command[: COMMIT.search(command).end()]):
        if (folder / Path(name).expanduser()).is_dir():  # a name with a shell variable is skipped
            folder = folder / Path(name).expanduser()
    top = git(folder, "rev-parse", "--show-toplevel").strip()
    return Path(top) if top and "olist-lakehouse" in git(top, "remote", "get-url", "origin") else None


def english(name):
    return re.sub(r"\.ru\.md$", ".md", name)


def errors_in_changes(repo):
    status = git(repo, "status", "--porcelain", "-z", "--untracked-files=all", "--no-renames").split("\0")
    changed = {english(entry[3:]) for entry in status if entry.endswith(".md")}
    return [e for e in check(repo)[0] if english(e.split(": ", 1)[0]) in changed] if changed else []


def main():
    data = json.load(sys.stdin)
    command = data.get("tool_input", {}).get("command", "")
    repo = repository(command, data["cwd"]) if COMMIT.search(command) else None
    errors = errors_in_changes(repo) if repo else []
    if errors:
        print("Documentation rules broken in %s, fix them and commit again:" % repo.name, *errors, sep="\n", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
