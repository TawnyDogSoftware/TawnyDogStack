"""Check that the behavioral suite still represents the installed skill catalog."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "tests/behavior"


class BehaviorCases(unittest.TestCase):
    def test_catalog_coverage(self):
        skills = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
        cases = json.loads((SUITE / "cases.json").read_text(encoding="utf-8"))
        self.assertEqual(len({row["id"] for row in cases}), len(cases))
        self.assertEqual({row["expected_skill"] for row in cases if row["expected_skill"]}, skills)
        for row in cases:
            if row["expected_skill"]:
                self.assertEqual(row["id"], row["expected_skill"])
            self.assertTrue(row["prompt"].strip())
            self.assertTrue(row["check"].strip())

    def test_pr_fixture_separates_committed_and_unstaged_edits(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "case"
            subprocess.run(
                [sys.executable, SUITE / "fixture.py", "create-pr", target, "--standalone"],
                check=True, capture_output=True,
            )
            cwd = target / "finch"
            installed = cwd / ".agents/skills"
            self.assertEqual([p.name for p in installed.iterdir()], ["create-pr"])
            published = subprocess.check_output(["git", "diff", "main...HEAD"], cwd=cwd)
            local = subprocess.check_output(["git", "diff"], cwd=cwd)
            self.assertIn(b"def count(", published)
            self.assertNotIn(b"unpaid_feature", published)
            self.assertIn(b"unpaid_feature", local)
            self.assertEqual(subprocess.check_output(["git", "diff", "--cached"], cwd=cwd), b"")
