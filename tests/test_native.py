"""Guard native Markdown and the inputs that become interactive Pages content."""

import re
import unittest

from hooks.native import ART, ROOT, SAMPLE, TABLE, restore, sample_text


def guide_files():
    for base in (ROOT / "docs", ROOT / "paths", ROOT / "assets"):
        yield from base.rglob("*.md")
    yield from ROOT.glob("*.md")


class NativeMarkdownTests(unittest.TestCase):
    def test_sources_match_wrapping_previews(self):
        checked = set()
        for path in guide_files():
            text = path.read_text(encoding="utf-8")
            for match in re.finditer(r"\]\(([^)]+/examples/[^)]+)\)\n\n", text):
                file = (path.parent / match[1]).resolve()
                preview = SAMPLE.match(text, match.end())
                self.assertIsNotNone(preview, file)
                self.assertEqual(sample_text(preview[2]) + "\n", file.read_text(encoding="utf-8"), file)
                checked.add(file)
        self.assertEqual(checked, {f for f in (ROOT / "assets/examples").iterdir() if f.is_file()
                                   and not f.name.startswith(".")})

    def test_native_art_and_tables(self):
        flows = set()
        for file in guide_files():
            text = file.read_text(encoding="utf-8")
            with self.subTest(page=file.relative_to(ROOT)):
                for ref in re.findall(r'(?:src|srcset)="([^"]*assets/native/[^"]+)"', text):
                    self.assertTrue((file.parent / ref).is_file(), ref)
                for match in ART.finditer(text):
                    if match[2].startswith("flow-"):
                        flows.add(match[2][5:])
                self.assertNotRegex(text, r"(?m)^```")
                self.assertNotRegex(restore(text), r'(?:src|srcset)="[^"]*assets/native/')
                for table in TABLE.finditer(text):
                    self.assertLessEqual(table[0].splitlines()[1].count("|"), 3)
        self.assertEqual(flows, {f.stem for f in (ROOT / "assets/flows").glob("*.mmd")})
