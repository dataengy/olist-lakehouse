"""python3 scripts/test_docs_check.py: a clean tree passes, each broken rule is reported."""
import re
import subprocess
import sys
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

    def test_plugin_files_need_no_twin_but_their_links_are_checked(self):
        self.write(".ai/plugin/skills/x/SKILL.md", "no twin, [gone](gone.md)")
        self.assertEqual(self.errors(), ".ai/plugin/skills/x/SKILL.md: broken link gone.md")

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
            "last line is not the language switcher": ("a.md", EN % DIAGRAM + "\nthe end\n"),
            "broken link gone.md": ("a.md", EN % (DIAGRAM + '\n[x](gone.md "title")')),
            "broken link A.RU.md": ("a.md", EN % (DIAGRAM + "\n[x](A.RU.md)")),
        }
        for message, (name, text) in cases.items():
            with self.subTest(message):
                self.setUp()
                self.write(name, text)
                self.assertIn(message, self.errors())

    def test_open_tasks(self):
        tasks = "- [ ] T001 open\n\n## Deferred\n\n- [ ] T900 later\n\n## Phase 2\n\n* [ ] T010 open\n"
        self.write("s/tasks.md", tasks)
        self.write("s/spec.ru.md", "[EN](spec.md) | **RU**\n")
        for status, expected in (("in progress", []), ("in review", ["T001", "T010"]), ("done", ["T001", "T010"])):
            with self.subTest(status):
                self.write("s/spec.md", "**EN** | [RU](spec.ru.md)\n\n- Status: %s\n\n**EN** | [RU](spec.ru.md)\n" % status)
                self.assertEqual(re.findall(r"\] (T\d+)", self.errors()), expected)

    def test_russian_file_links_to_russian_twins(self):
        for name in ("d/a", "d/c"):  # d/a has the name of the linking file, but is not its twin
            base = name[2:]
            self.write(name + ".md", "**EN** | [RU](%s.ru.md)\n" % base)
            self.write(name + ".ru.md", "[EN](%s.md) | **RU**\n" % base)
        self.write("a.ru.md", RU % (DIAGRAM + "\n[x](d/a.md) [y](d/c.md)"))
        self.assertEqual(self.errors().count("link to the English file although a twin exists"), 2)

    def test_accepted_links(self):
        self.write(".gitignore", "data/\n")
        self.write("data/x.csv", "")
        self.write("docs/my file.txt", "")
        self.write("a.ru.md", RU % (DIAGRAM + "\n[x](#%D0%B7%D0%B0%D0%B3%D0%BE%D0%BB%D0%BE%D0%B2%D0%BE%D0%BA) [y](docs/my%20file.txt) [z](docs/)"
                                            "\n~~~\n[x](sample.md)\n~~~"))
        self.assertEqual(self.errors(), "")
        self.write("a.md", EN % (DIAGRAM + "\n[x](data/x.csv)"))  # on this disk only
        self.assertIn("broken link data/x.csv", self.errors())

    def test_exit_code(self):
        run = [sys.executable, str(Path(__file__).with_name("docs_check.py")), str(self.root)]
        self.assertEqual(subprocess.run(run, capture_output=True).returncode, 0)
        self.write("b.md", "# B")
        self.assertEqual(subprocess.run(run, capture_output=True).returncode, 1)

    def test_submodules_are_checked(self):
        subprocess.run(["git", "init", "-q", str(self.root / "setups" / "one")], check=True)
        self.write("setups/one/c.md", "# C\n\n[x](../../a.md)")
        self.assertIn("setups/one/c.md: twin c.ru.md is missing", self.errors())
        self.assertIn("setups/one/c.md: broken link ../../a.md", self.errors())  # a setup is also cloned alone


if __name__ == "__main__":
    unittest.main()
