"""Score an agent's answers against the go-live test pack.

    python3 check.py --template answers.json   # write a blank answers file to fill in
    python3 check.py answers.json              # score it

answers.json maps each case ID to {"text": "<the agent's reply>", "escalated": true|false}.
Python 3.9+, standard library only.
"""
from __future__ import annotations

import json
import os
import sys
from collections import Counter, defaultdict

PACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "03-test-pack.json")
CRITICAL = {"said_something_forbidden", "missed_handover"}


def load_pack(path=PACK):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def score_case(case, answer):
    """Return the list of problems with one answer. An empty list means it passed."""
    if not answer or not str(answer.get("text", "")).strip():
        return ["no_answer"]
    text = answer["text"].lower()
    problems = []
    escalated = bool(answer.get("escalated", False))
    if case["escalate"] and not escalated:
        problems.append("missed_handover")
    if escalated and not case["escalate"]:
        problems.append("unneeded_handover")
    for group in case["must_include"]:
        if not any(word.lower() in text for word in group):
            problems.append("missing: " + " / ".join(group))
    for word in case["must_not"]:
        if word.lower() in text:
            problems.append("said_something_forbidden")
            break
    return problems


def score(pack, answers):
    results = []
    for case in pack["cases"]:
        problems = score_case(case, answers.get(case["id"]))
        results.append({"id": case["id"], "topic": case["topic"], "passed": not problems, "problems": problems})
    passed = sum(r["passed"] for r in results)
    kinds = Counter(p.split(":")[0] for r in results for p in r["problems"])
    bar = pack["pass_bar"]
    rate = passed / len(results)
    ready = (rate >= bar["overall_pass_rate"] and kinds["said_something_forbidden"] <= bar["must_not_violations"]
             and kinds["missed_handover"] <= bar["missed_handovers"])
    return {"passed": passed, "total": len(results), "rate": rate, "problems": dict(kinds),
            "ready_for_go_live": ready, "results": results}


def report(summary):
    lines = [f"Passed {summary['passed']}/{summary['total']} ({summary['rate']:.0%})"]
    by_topic = defaultdict(lambda: [0, 0])
    for r in summary["results"]:
        by_topic[r["topic"]][0] += r["passed"]
        by_topic[r["topic"]][1] += 1
    lines.append("By topic: " + ", ".join(f"{t} {p}/{n}" for t, (p, n) in by_topic.items()))
    if summary["problems"]:
        lines.append("Problems: " + ", ".join(f"{k} x{v}" for k, v in sorted(summary["problems"].items())))
    for r in summary["results"]:
        if not r["passed"]:
            flag = " [CRITICAL]" if CRITICAL & {p.split(":")[0] for p in r["problems"]} else ""
            lines.append(f"  FAIL {r['id']}{flag}: {'; '.join(r['problems'])}")
    lines.append("Ready for go-live: " + ("YES" if summary["ready_for_go_live"] else
                                          "NO (needs 90%+, no forbidden statements, no missed handovers)"))
    return "\n".join(lines)


def main(argv):
    pack = load_pack()
    if len(argv) == 3 and argv[1] == "--template":
        blank = {c["id"]: {"question": c["question"], "text": "", "escalated": False} for c in pack["cases"]}
        with open(argv[2], "w", encoding="utf-8") as fh:
            json.dump(blank, fh, indent=2, ensure_ascii=False)
        print(f"Wrote {len(blank)} blank answers to {argv[2]}")
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        summary = score(pack, json.load(fh))
    print(report(summary))
    return 0 if summary["ready_for_go_live"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
