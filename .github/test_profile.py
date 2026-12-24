"""Check the public references with python -m unittest discover -s .github."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ProfileTests(unittest.TestCase):
    def test_project_references(self):
        for name in ("README.md", "CASE_STUDIES.md"):
            page = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("https://kenzofujimoto.github.io/openems-server/", page)
            self.assertIn("openems-server/releases/tag/v1.0.0", page)
            for link in re.findall(r"\]\(([^)#]+)", page):
                if ":" not in link:
                    self.assertTrue((ROOT / link).exists(), link)
