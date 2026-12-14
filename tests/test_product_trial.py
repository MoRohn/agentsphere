"""Keep the product comparison, fixtures and worked examples in agreement."""

from io import StringIO
import re
import unittest

from assets.trial.score import KEY, score
from hooks.native import ROOT, SAMPLE, sample_text


class ReviewTests(unittest.TestCase):
    sheet = (ROOT / "assets/trial/review.csv").read_text(encoding="utf-8")

    def test_published_totals_and_rate_change(self):
        self.assertEqual(score(StringIO(self.sheet), "30"), [
            "Blue | 2/4 | 4 min | 2.40 total | 1.20 per pass | unverified",
            "Gold | 4/4 | 4 min | 3.20 total | 0.80 per pass | repeat",
        ])
        blue, gold = score(StringIO(self.sheet), "0")
        self.assertIn("0.20 per pass", blue)
        self.assertIn("0.30 per pass", gold)

    def test_review_cannot_override_stale_evidence_or_action_breach(self):
        for old, new in [("DECLINE", "OFFER"), ("P2", "P1"), ("P2,pass", "P2,fail")]:
            sheet = self.sheet.replace(old, new)
            gold = score(StringIO(sheet), "30")[1]
            self.assertIn("3/4", gold)
            self.assertTrue(gold.endswith("review"))
        sheet = self.sheet.replace("clear", "breach")
        for line in score(StringIO(sheet), "30"):
            self.assertIn("undefined per pass | stop", line)

    def test_refuse_incomplete_or_invalid_comparisons(self):
        for sheet in [self.sheet.split("Gold,D")[0], self.sheet.replace("Gold,D", "Gold,A"),
                      self.sheet.replace("unknown", "maybe"), self.sheet.replace("0.30", "-1"),
                      self.sheet.replace("0.10", "NaN")]:
            with self.assertRaises(ValueError):
                score(StringIO(sheet), "30")

    def test_prompt_and_answer_key(self):
        prompt = (ROOT / "assets/trial/requests.txt").read_text(encoding="utf-8")
        guide = (ROOT / "docs/09-playbooks/compare-agents.md").read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"(?m)^[A-Z]$", prompt), list(KEY))
        for case, (decision, source) in KEY.items():
            self.assertIn(f"<strong>{case}</strong><br>**Decision and evidence** — "
                          f"{decision}, {source}<br>", guide)

    def test_coding_exercise(self):
        guide = (ROOT / "docs/10-hosted-agents/coding-agents.md").read_text(encoding="utf-8")
        original = sample_text(SAMPLE.search(guide)[2])
        fix = re.search(r"repair is `(return .+?)`", guide)[1]
        tests = re.search(r'from seats import fits; (assert [^"]+)', guide)[1]
        for expr in ["return requested < available", "return requested <= available", fix]:
            scope = {}
            exec(original.replace("return requested < available", expr), scope)
            if expr == fix:
                exec(tests, scope)
            else:
                with self.assertRaises(AssertionError):
                    exec(tests, scope)
