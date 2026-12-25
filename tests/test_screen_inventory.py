"""Run with python3 -m unittest discover -s tests."""
import base64
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "skills/screen-inventory"


class ScreenInventoryTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "screens").mkdir()
        example = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("```json")[1].split("```")[0]
        self.data = json.loads(example)
        self.view = self.data["views"][0]
        pixel = base64.b64decode(
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
        )
        for key in ("image", "full"):
            (self.root / self.view[key]).write_bytes(pixel)

    def build(self):
        (self.root / "manifest.json").write_text(json.dumps(self.data), encoding="utf-8")
        return subprocess.run(
            [sys.executable, SKILL / "scripts/build_gallery.py", self.root],
            capture_output=True, text=True,
        )

    def test_shared_capture_and_gap(self):
        self.data["project"] = "Example </script><script>bad()</script>"
        self.data["views"].append(dict(
            id="billing", feature="Billing", state="Default", route="/billing",
            roles=["Scheduler"], device="Mobile", viewport="390x844", orientation="portrait",
            status="inaccessible", reason="No test account",
        ))
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        report = (self.root / "coverage.md").read_text(encoding="utf-8")
        for text in ("1 captured", "1 inaccessible", "No test account", self.view["steps"],
                     self.view["findings"][0], self.view["image"], ", ".join(self.view["roles"])):
            self.assertIn(text, report)
        page = (self.root / "index.html").read_text(encoding="utf-8")
        self.assertNotIn(self.data["project"], page)
        payload = page.split('id="data">')[1].split("</script>")[0]
        self.assertEqual(json.loads(payload), self.data)

    def test_invalid_inputs_do_not_replace_gallery(self):
        gallery = self.root / "index.html"
        gallery.write_text("previous", encoding="utf-8")
        for change in ({"id": self.view["id"]}, {"image": "screens/../outside.png"},
                       {"image": "screens/absent.png"}, {"roles": []}, {"status": "unknown"}):
            with self.subTest(change=change):
                self.data["views"] = [self.view, {**self.view, "id": "new", **change}]
                self.assertNotEqual(self.build().returncode, 0)
                self.assertEqual(gallery.read_text(encoding="utf-8"), "previous")
