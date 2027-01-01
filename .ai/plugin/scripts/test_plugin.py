"""python3 .ai/plugin/scripts/test_plugin.py: what the two hooks report and what they let through."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from stranded import stranded

HERE = Path(__file__).parent


def git(repo, *args):
    identity = ["-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "protocol.file.allow=always"]
    subprocess.run(["git", "-C", str(repo), *identity, *args], check=True, capture_output=True)


class Plugin(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        for name in ("olist-lakehouse", "olist-lakehouse-core"):
            git(self.root, "init", "-q", "--bare", "-b", "main", "remote/%s.git" % name)
            git(self.root, "clone", "-q", "remote/%s.git" % name, name)
            self.commit(self.root / name, "a.txt")
            git(self.root / name, "push", "-q", "origin", "HEAD:main")
        self.parent, self.core = self.root / "olist-lakehouse", self.root / "olist-lakehouse-core"

    def commit(self, repo, name):
        (repo / name).write_text(name)
        git(repo, "add", "-A")
        git(repo, "commit", "-q", "-m", "add " + name)

    def gate(self, command, cwd):
        data = json.dumps({"tool_input": {"command": command}, "cwd": str(cwd)})
        return subprocess.run([sys.executable, str(HERE / "commit_gate.py")], input=data, capture_output=True, text=True)

    def test_everything_pushed(self):
        self.assertEqual(stranded(self.root), [])

    def test_commit_in_a_submodule_of_a_worktree(self):
        git(self.parent, "submodule", "add", "-q", str(self.root / "remote/olist-lakehouse-core.git"), "core")
        git(self.parent, "commit", "-q", "-m", "core")
        git(self.parent, "push", "-q", "origin", "HEAD:main")
        git(self.parent, "worktree", "add", "-q", "-b", "review", "tree")
        git(self.parent / "tree", "submodule", "update", "-q", "--init")
        lost = self.parent / "tree" / "core"
        git(lost, "switch", "-q", "-c", "fixes")
        self.commit(lost, "fix.txt")
        (self.parent / "tree" / ".gitmodules").write_text("")  # as it was found on 2027-01-01
        self.assertEqual([(row[0], row[1], row[2]) for row in stranded(self.root)], [(lost, "fixes", 1)])
        git(self.core, "fetch", "-q", str(lost), "fixes:fixes")  # rescued and pushed from the other clone
        git(self.core, "push", "-q", "origin", "fixes")
        self.assertEqual(stranded(self.root), [])

    def test_gate_stops_only_errors_of_changed_files(self):
        (self.parent / "old.md").write_text("no twin")
        git(self.parent, "add", "-A")
        git(self.parent, "commit", "-q", "-m", "old error")
        self.assertEqual(self.gate("git commit -m x", self.parent).returncode, 0)
        (self.parent / "new.md").write_text("no twin")
        for command, cwd in (("git add -A && git commit -m x", self.parent), ("cd olist-lakehouse && git commit", self.root),
                             ("git -C olist-lakehouse commit -m x", self.root)):
            result = self.gate(command, cwd)
            self.assertEqual(result.returncode, 2, command)
            self.assertIn("new.md: twin new.ru.md is missing", result.stderr)
            self.assertNotIn("old.md", result.stderr)
        for command in ("git status", "git log --grep commit", "echo commit"):
            self.assertEqual(self.gate(command, self.parent).returncode, 0, command)


if __name__ == "__main__":
    unittest.main()
