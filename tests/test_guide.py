"""Exercise the published examples in scratch folders, with no model requests."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from xml.etree import ElementTree

from hooks.native import restore


ROOT = Path(__file__).resolve().parents[1]


def blocks(path, language):
    page = (ROOT / "paths" / path / "README.md").read_text(encoding="utf-8")
    return re.findall(rf"^```{language}\n(.*?)^```$", restore(page), re.M | re.S)


class GuideTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        skill, = blocks("builder", "markdown")
        helper, challenge, live = blocks("builder", "python")
        compare, = blocks("power-user", "python")
        compile(live, "live.py", "exec")  # No SDK credentials or network in CI.
        for name, source in [
            ("SKILL.md", skill),
            ("helper.py", helper),
            ("challenge.py", challenge),
            ("compare.py", compare),
        ]:
            (self.folder / name).write_text(source, encoding="utf-8")
        self.note = self.folder / "meeting.json"

    def execute(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-E", "-s", *args],
            cwd=self.folder, capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout if success else result.stderr

    def test_builder_creates_once(self):
        expected, = blocks("builder", "text")
        self.assertEqual(self.execute("helper.py") + self.execute("helper.py"), expected)
        self.assertEqual(json.loads(self.note.read_text()),
                         {"source": "M2", "day": "Tuesday", "room": "unknown"})

    def test_rejects_missing_and_stale_evidence_before_save(self):
        self.assertEqual(self.execute("challenge.py").splitlines(), [
            "rejected need one current lookup", "lookup M2", "rejected unsupported claim"
        ])
        self.assertFalse(self.note.exists())

    def test_bad_shape_and_extra_calls(self):
        for expression in ["{}", "dict(CURRENT, source='')", "dict(CURRENT, extra='x')"]:
            command = f"from helper import verify, CURRENT; verify({expression}, [CURRENT])"
            self.assertIn("ValueError", self.execute("-c", command, success=False))
        command = "from helper import run; run(lambda s, lookup: lookup() and lookup())"
        self.assertIn("need one current lookup", self.execute("-c", command, success=False))
        self.assertFalse(self.note.exists())

    def test_preserve_conflict(self):
        self.note.write_text("Monday")
        self.assertIn("different note on disk", self.execute("helper.py", success=False))
        self.assertEqual(self.note.read_text(), "Monday")

    def test_power_user_decisions(self):
        self.assertEqual(self.execute("compare.py").splitlines(),
                         ["True True True"] + ["True False False"] * 3)
        self.assertFalse(self.note.exists())


class DiagramTests(unittest.TestCase):
    def test_pairs(self):
        diagrams = ROOT / "assets" / "diagrams"
        for path in diagrams.glob("*.svg"):
            with self.subTest(name=path.name):
                name, mode = path.stem.rsplit("-", 1)
                self.assertIn(mode, ("light", "dark"))
                twin = "light" if mode == "dark" else "dark"
                svg = ElementTree.parse(path).getroot()
                self.assertEqual(svg.get("viewBox").split()[2], "830")
                self.assertEqual(list(svg.itertext()),
                                 list(ElementTree.parse(diagrams / f"{name}-{twin}.svg").getroot().itertext()))
                for node in svg.iter():
                    tag = node.tag.split("}")[-1]
                    self.assertNotIn(tag, {"script", "foreignObject", "image"})
                    if tag == "text":
                        self.assertGreaterEqual(float(node.get("font-size")), 16)


if __name__ == "__main__":
    unittest.main()
