"""Run from the repository root with python -m unittest discover -s tests."""
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "research-paper-skill"


class ProjectTests(unittest.TestCase):
    def test_skill(self):
        entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("\nname: " + SKILL.name + "\n", entry)
        modules = sorted((SKILL / "references").glob("*.md"))
        self.assertEqual([p.name[:2] for p in modules], [f"{i:02d}" for i in range(1, 13)])
        for p in modules:
            self.assertIn("references/" + p.name, entry)

    def test_local_links(self):
        for md in ROOT.rglob("*.md"):
            if ".git" in md.parts:
                continue
            for link in re.findall(r"\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
                if link.startswith(("https://", "http://", "#")):
                    continue
                path = (md.parent / link.split("#")[0]).resolve()
                self.assertIn(ROOT, path.parents, link)
                self.assertTrue(path.exists(), (md, link))

    def calculate(self, args, status=0):
        proc = subprocess.run(
            [sys.executable, str(SKILL / "scripts" / "check_numbers.py"), *args.split()],
            capture_output=True, encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )
        self.assertEqual(proc.returncode, status, proc.stderr)
        return proc.stdout

    def test_units(self):
        first = self.calculate("diff 0.72 0.78 --unit fraction")
        self.assertEqual(first, self.calculate("diff 72 78 --unit percent"))
        self.assertIn("6.00", first)
        self.assertIn("8.33%", first)

    def test_zero_baseline(self):
        self.assertIn("未定义", self.calculate("diff 0 5 --unit percent"))

    def test_factorial_contrast(self):
        output = self.calculate("interaction 72 73 74 78 --unit percent")
        self.assertIn("联合相对基线 = 6.00", output)
        self.assertIn("交互量 = 3.00", output)
        self.assertIn("交互量 = -2.00", self.calculate("interaction 50 53 54 55 --unit percent"))

    def test_rate(self):
        self.assertIn("40.00", self.calculate("rate 50 --batch 2"))
        self.assertIn("40.00", self.calculate("rate 25"))

    def test_invalid_arguments(self):
        for case in ["rate -1", "rate 0", "rate 10 --batch 0", "rate NaN",
                     "diff 0.72 78 --unit fraction", "diff 72 78"]:
            with self.subTest(case=case):
                self.calculate(case, 2)


if __name__ == "__main__":
    unittest.main()
