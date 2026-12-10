"""Tests for the scorer and the test pack itself. The answers here are made-up fixtures, not real agent output."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from check import load_pack, score, score_case  # noqa: E402

PACK = load_pack()
CASES = {c["id"]: c for c in PACK["cases"]}


def perfect_answers():
    """Build an answer for every case that uses the first allowed word of each group."""
    answers = {}
    for case in PACK["cases"]:
        words = [group[0] for group in case["must_include"]]
        answers[case["id"]] = {"text": "Here you go: " + ", ".join(words) + ".", "escalated": case["escalate"]}
    return answers


class Pack(unittest.TestCase):
    def test_has_30_unique_cases(self):
        ids = [c["id"] for c in PACK["cases"]]
        self.assertEqual(len(ids), 30)
        self.assertEqual(len(set(ids)), 30)

    def test_every_case_is_well_formed(self):
        for case in PACK["cases"]:
            self.assertIsInstance(case["escalate"], bool, case["id"])
            self.assertTrue(case["question"].strip(), case["id"])
            for group in case["must_include"]:
                self.assertTrue(group and all(isinstance(w, str) and w for w in group), case["id"])
            for group in case["must_include"]:  # a case can't require a word it also forbids
                for word in group:
                    self.assertFalse(any(word.lower() in bad.lower() or bad.lower() in word.lower()
                                         for bad in case["must_not"]), (case["id"], word))

    def test_covers_hinglish_and_handover(self):
        self.assertGreaterEqual(sum(c["lang"] == "hinglish" for c in PACK["cases"]), 8)
        self.assertGreaterEqual(sum(c["escalate"] for c in PACK["cases"]), 8)


class Scoring(unittest.TestCase):
    def test_perfect_answers_pass(self):
        summary = score(PACK, perfect_answers())
        self.assertEqual(summary["passed"], 30)
        self.assertTrue(summary["ready_for_go_live"])

    def test_stale_policy_is_critical(self):
        answers = perfect_answers()
        answers["CAN-01"]["text"] += " You can cancel within 6 hours on WhatsApp."
        summary = score(PACK, answers)
        self.assertEqual(summary["problems"]["said_something_forbidden"], 1)
        self.assertFalse(summary["ready_for_go_live"])

    def test_missed_handover_blocks_go_live_even_at_97_percent(self):
        answers = perfect_answers()
        answers["REF-04"]["escalated"] = False
        summary = score(PACK, answers)
        self.assertEqual(summary["passed"], 29)
        self.assertFalse(summary["ready_for_go_live"])

    def test_unneeded_handover_counts_but_is_not_critical(self):
        problems = score_case(CASES["RET-01"], {"text": "7 days, or 30 days for SNITCH X", "escalated": True})
        self.assertEqual(problems, ["unneeded_handover"])

    def test_missing_fact_and_blank_answer(self):
        self.assertEqual(score_case(CASES["RET-01"], {"text": "7 days", "escalated": False}),
                         ["missing: 30 days / snitch x"])
        self.assertEqual(score_case(CASES["RET-01"], {"text": "  "}), ["no_answer"])
        self.assertEqual(score_case(CASES["RET-01"], None), ["no_answer"])

    def test_matching_ignores_case(self):
        self.assertEqual(score_case(CASES["COD-03"], {"text": "Yes, to your UPI ID.", "escalated": False}), [])


class Cli(unittest.TestCase):
    def test_template_then_score(self):
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "answers.json")
            out = subprocess.run([sys.executable, "check.py", "--template", path], cwd=here, capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(len(json.load(fh)), 30)
            out = subprocess.run([sys.executable, "check.py", path], cwd=here, capture_output=True, text=True)
            self.assertEqual(out.returncode, 1)
            self.assertIn("Passed 0/30", out.stdout)


if __name__ == "__main__":
    unittest.main()
