"""python3 scripts/test_docs_check.py: a clean tree passes, each broken rule is reported."""
import subprocess
import tempfile
import unittest
from pathlib import Path

from docs_check import check

EN = "**EN** | [RU](a.ru.md)\n\n# Title\n\n%s\n\n**EN** | [RU](a.ru.md)\n"
RU = "[EN](a.md) | **RU**\n\n# Заголовок\n\n%s\n\n[EN](a.md) | **RU**\n"
DIAGRAM = "```mermaid\nflowchart LR\n    a --> b\n```"


class DocsCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write("a.md", EN % DIAGRAM)
        self.write("a.ru.md", RU % DIAGRAM)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def errors(self):
        return "\n".join(check(self.root)[0])

    def test_clean_tree(self):
        self.write("a.ru.md", RU % (DIAGRAM + "\n\n[сюда](#заголовок)"))
        self.assertEqual(self.errors(), "")

    def test_ignored_files_are_skipped(self):
        self.write(".gitignore", "vendor/\n")
        self.write("vendor/x.md", "no twin")
        self.assertEqual(self.errors(), "")

    def test_each_rule(self):
        cases = {
            "twin b.ru.md is missing": ("b.md", "# B"),
            "first line is not the language switcher": ("a.md", "# Title\n" + EN % DIAGRAM),
            "Mermaid blocks differ": ("a.md", EN % DIAGRAM.replace("a --> b", "b --> a")),
            "broken link nowhere.md": ("a.md", EN % (DIAGRAM + "\n[x](nowhere.md)")),
            "broken anchor a.md#none": ("a.md", EN % (DIAGRAM + "\n[x](a.md#none)")),
            "open task outside Deferred": ("tasks.md", "- [ ] T001 open\n\n## Deferred\n\n- [ ] T900 later\n"),
        }
        for message, (name, text) in cases.items():
            with self.subTest(message):
                self.setUp()
                self.write(name, text)
                self.assertIn(message, self.errors())

    def test_submodules_are_checked(self):
        subprocess.run(["git", "init", "-q", str(self.root / "setups" / "one")], check=True)
        self.write("setups/one/c.md", "# C")
        self.assertIn("setups/one/c.md: twin c.ru.md is missing", self.errors())


if __name__ == "__main__":
    unittest.main()
