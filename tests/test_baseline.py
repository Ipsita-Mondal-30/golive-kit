"""Tests for the knowledge base and the baseline comparison."""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "baseline"))

from agents import AGENTS, kit, load_rules, needs_person, search  # noqa: E402
from check import load_pack, score  # noqa: E402

RULES = load_rules()
PACK = load_pack()


def run(name):
    agent = AGENTS[name]
    return score(PACK, {c["id"]: agent(c["question"], RULES) for c in PACK["cases"]})


class KnowledgeBase(unittest.TestCase):
    def test_ids_unique_and_statuses_valid(self):
        ids = [r["id"] for r in RULES]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(r["status"] in ("current", "stale") for r in RULES))

    def test_stale_rules_come_from_old_pages_and_link_to_real_current_rules(self):
        current = {r["id"] for r in RULES if r["status"] == "current"}
        for r in RULES:
            if r["status"] == "stale":
                self.assertTrue(set(r["source"].replace(" ", "").split(",")) <= set("CDEF"), r["id"])
                if "conflicts_with" in r:
                    self.assertIn(r["conflicts_with"], current, r["id"])

    def test_no_current_rule_repeats_a_stale_phrase(self):
        """Phrases the test pack forbids because they come from old pages must not appear in any current rule."""
        stale_text = " ".join(r["text"].lower() for r in RULES if r["status"] == "stale")
        forbidden = {w.lower() for c in PACK["cases"] for w in c["must_not"] if w.lower() in stale_text}
        self.assertIn("6 hours", forbidden)
        for r in RULES:
            if r["status"] == "current":
                for w in forbidden:
                    self.assertNotIn(w, r["text"].lower(), (r["id"], w))


class Agents(unittest.TestCase):
    def test_search_finds_the_specific_rule_in_its_top_two(self):
        # "return" and "boxers" each match one keyword, so this is a tie; the bot replies with its top 2.
        ids = [r["id"] for r in search("Can I return a pack of boxers?", RULES)]
        self.assertIn("non-returnable", ids)

    def test_search_ranks_more_matches_first(self):
        top = search("Can I cancel by tapping the cancel button in the WhatsApp confirmation message?", RULES, k=1)[0]
        self.assertEqual(top["id"], "old-cancel-whatsapp")  # why the whole-site bot fails: the stale rule matches best

    def test_handover_triggers(self):
        self.assertTrue(needs_person("Tracking says delivered but I haven't received anything."))
        self.assertTrue(needs_person("Wallet se bank mein transfer kiya tha"))
        self.assertFalse(needs_person("How many days do I have to return something?"))

    def test_kit_hands_over_with_context(self):
        reply = kit("I want to file a formal complaint.", RULES)
        self.assertTrue(reply["escalated"])
        self.assertIn("reference", reply["text"])


class Comparison(unittest.TestCase):
    """Pins the measured result, so a change to the rules or the pack that alters it shows up in review."""

    def test_whole_site_bot_repeats_stale_rules(self):
        s = run("whole_site")
        self.assertGreaterEqual(s["problems"]["said_something_forbidden"], 5)
        self.assertFalse(s["ready_for_go_live"])

    def test_cleaning_sources_removes_stale_answers_but_not_missed_handovers(self):
        s = run("current_only")
        self.assertEqual(s["problems"].get("said_something_forbidden", 0), 0)
        self.assertGreater(s["problems"].get("missed_handover", 0), 0)

    def test_kit_design_passes_the_gate(self):
        s = run("kit")
        self.assertTrue(s["ready_for_go_live"])
        self.assertEqual(s["problems"].get("missed_handover", 0), 0)


if __name__ == "__main__":
    unittest.main()
