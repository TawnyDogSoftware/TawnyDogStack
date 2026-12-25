import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HELPER = Path(__file__).resolve().parents[1] / "skills/handoff/scripts/save_private.py"
BODY = "# Search\n\n## Continuation prompt\n\nResume from {{snapshot}}.\n"


class PrivateHandoffTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.repo = self.home / "project"
        self.repo.mkdir()
        (self.repo / ".git").mkdir()
        self.store = self.home / ".tawnydogstack/handoffs/local/finch/search"

    def start(self, project="local/finch", workstream="search", home=None):
        return subprocess.Popen(
            [sys.executable, "-I", str(HELPER), project, workstream, "Search status"],
            cwd=self.repo, env=dict(os.environ, HOME=str(home or self.home)), text=True,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )

    def finish(self, process, body=BODY, success=True):
        out, err = process.communicate(body, timeout=10)
        self.assertEqual(process.returncode == 0, success, err)
        if not success:
            self.assertIn("chat", err)
            self.assertFalse(out)
        return Path(out.strip())

    def test_private_snapshots_and_index(self):
        first = self.finish(self.start())
        second = self.finish(self.start())
        self.assertEqual(first.parent, self.store)
        self.assertLess(first.name, second.name)
        self.assertEqual(first.read_text(), BODY.replace("{{snapshot}}", str(first)))
        self.assertIn(f"]({second.name})", (self.store / "latest.md").read_text())
        for path in (self.store, first, second, self.store / "latest.md"):
            self.assertEqual(path.stat().st_mode & 0o077, 0)
        self.assertEqual(list(self.repo.iterdir()), [self.repo / ".git"])

    def test_concurrent_saves(self):
        jobs = [self.start() for _ in range(4)]
        for job in jobs:
            job.stdin.write(BODY)
            job.stdin.flush()
            job.stdin.close()
            job.stdin = None
        snapshots = {self.finish(job, None).name for job in jobs}
        self.assertEqual(len(snapshots), len(jobs))
        self.assertIn(max(snapshots), (self.store / "latest.md").read_text())

    def test_no_unsafe_fallback(self):
        for opts in (dict(home=self.repo), dict(project="../project"), dict(workstream=".."),
                     dict(project="/project"), dict(workstream="a/b")):
            self.finish(self.start(**opts), success=False)
        (self.home / ".tawnydogstack").symlink_to(self.repo, target_is_directory=True)
        self.finish(self.start(), success=False)
        self.assertEqual(list(self.repo.iterdir()), [self.repo / ".git"])

    def test_incomplete_input_leaves_latest_intact(self):
        previous = self.finish(self.start())
        for body in ("", "# Missing snapshot reference", "{{snapshot}}"):
            self.finish(self.start(), body, success=False)
        self.assertIn(previous.name, (self.store / "latest.md").read_text())
        self.assertEqual(len(list(self.store.glob("20*.md"))), 1)

    def test_index_symlink_is_rejected(self):
        previous = self.finish(self.start())
        index = self.store / "latest.md"
        index.unlink()
        index.symlink_to(previous)
        self.finish(self.start(), success=False)
        self.assertTrue(index.is_symlink())
        self.assertIn("Continuation prompt", previous.read_text())
