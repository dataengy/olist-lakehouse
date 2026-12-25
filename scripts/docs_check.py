#!/usr/bin/env python3
"""Check the bilingual documentation of the parent and of every submodule that is checked out.

Usage: python3 scripts/docs_check.py [root]

Rules (ADR-0007, .ai/AGENTS.md): every paired Markdown file has its twin, the language switcher
is the first and the last line, both twins carry the same Mermaid blocks, relative links and
anchors resolve, a Russian file links to Russian twins, and tasks.md has no open task outside
"Deferred". Exit code 1 when a rule is broken. Standard library only.
"""
import re
import subprocess
import sys
from pathlib import Path

ENGLISH_ONLY = {"plan.md", "tasks.md", "CLAUDE.md"}
TEMPLATES = "_templates"

FENCE = re.compile(r"```.*?```", re.S)
MERMAID = re.compile(r"```mermaid\n.*?\n```", re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$", re.M)


def markdown_files(repo):
    """Tracked and new Markdown files of one repository; ignored files and symlinks are left out."""
    out = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md"],
        check=True, capture_output=True, text=True,
    ).stdout
    paths = sorted({repo / name for name in out.split("\0") if name})
    return [p for p in paths if p.is_file() and not p.is_symlink() and TEMPLATES not in p.parts]


def anchors(text):
    """Heading anchors the way GitHub builds them, with -1, -2 for repeated headings."""
    result, seen = set(), {}
    for heading in HEADING.findall(FENCE.sub("", text)):
        heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        result.add(slug if count == 0 else "%s-%d" % (slug, count))
    return result


def twin_errors(path, text):
    russian = path.name.endswith(".ru.md")
    stem = path.name[: -len(".ru.md" if russian else ".md")]
    twin = path.with_name(stem + (".md" if russian else ".ru.md"))
    if not twin.exists():
        return ["twin %s is missing" % twin.name]
    errors = []
    mark = "**RU**" if russian else "**EN**"
    lines = [line for line in text.splitlines() if line.strip()] or [""]
    for where, line in (("first", lines[0]), ("last", lines[-1])):
        if mark not in line or twin.name + ")" not in line:
            errors.append("%s line is not the language switcher" % where)
    if not russian and MERMAID.findall(text) != MERMAID.findall(twin.read_text(encoding="utf-8")):
        errors.append("Mermaid blocks differ from %s" % twin.name)
    return errors


def link_errors(repo, path, text):
    errors = []
    for target in LINK.findall(INLINE_CODE.sub("", FENCE.sub("", text))):
        if re.match(r"[a-z]+:", target):  # http:, mailto:
            continue
        name, _, anchor = target.partition("#")
        dest = path if not name else (repo / name.lstrip("/") if name.startswith("/") else path.parent / name)
        if not dest.exists():
            errors.append("broken link %s" % target)
        elif dest.suffix == ".md":
            if anchor and anchor not in anchors(dest.read_text(encoding="utf-8")):
                errors.append("broken anchor %s" % target)
            own_twin = dest.name == path.name[: -len(".ru.md")] + ".md"
            if (path.name.endswith(".ru.md") and not dest.name.endswith(".ru.md") and not own_twin
                    and dest.with_name(dest.stem + ".ru.md").exists()):
                errors.append("link to the English file although a twin exists: %s" % target)
    return errors


def check(root):
    """All broken rules as "path: message"; submodules that are not checked out are skipped."""
    root = Path(root).resolve()
    repos = [root] + [p for p in [root / "core", *sorted(root.glob("setups/*"))] if (p / ".git").exists()]
    errors, count = [], 0
    for repo in repos:
        for path in markdown_files(repo):
            count += 1
            text = path.read_text(encoding="utf-8")
            found = link_errors(repo, path, text)
            if path.name not in ENGLISH_ONLY:
                found += twin_errors(path, text)
            if path.name == "tasks.md":
                done_part = text.split("## Deferred")[0]
                found += ["open task outside Deferred: %s" % line.strip()
                          for line in done_part.splitlines() if line.lstrip().startswith("- [ ]")]
            errors += ["%s: %s" % (path.relative_to(root), e) for e in found]
    return errors, count, len(repos)


if __name__ == "__main__":
    problems, files, repositories = check(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent)
    print("\n".join(problems + ["%d files in %d repositories, %d errors" % (files, repositories, len(problems))]))
    sys.exit(1 if problems else 0)
