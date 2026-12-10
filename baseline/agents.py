"""Three simple, deterministic support agents, to measure what each part of the kit changes.

They are NOT language models. Each one finds the rules whose keywords match the question best and replies with the
top 2, which is roughly how a retrieval-based FAQ bot behaves. All three use exactly the same search, so the only
differences between them are the ones named below:

  whole_site    reads every public page, current and stale; never hands over   (a bot pointed at "the website")
  current_only  reads only the current pages; never hands over                 (fix 1: clean the sources)
  kit           current pages + the handover rules and order lookup from 02-agent-setup.md   (fix 2: route to a person)
"""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOP_K = 2
NO_MATCH = "Sorry, I couldn't find that in our policy."
HANDOVER = ("I'm passing this to our support team so a person can sort it out. Please share your order ID, "
            "and photos of the item if it's damaged or wrong.")
ORDER_LOOKUP = "Please share your order ID and I'll check the live tracking for your parcel."


def load_rules(path=os.path.join(ROOT, "kb", "rules.json")):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)["rules"]


def _norm(text):
    return " " + text.lower().replace("₹", "rs ").replace("?", " ").replace(",", " ").replace(".", " ") + " "


def search(question, rules, k=TOP_K):
    """Rank rules by how many of their keywords appear in the question. Ties keep file order (current rules first)."""
    q = _norm(question)
    scored = []
    for i, rule in enumerate(rules):
        score = sum(1 for kw in rule["keywords"] if f" {kw} " in q or (" " in kw and kw in q))
        if score:
            scored.append((-score, i, rule))
    scored.sort(key=lambda s: (s[0], s[1]))
    return [r for _, _, r in scored[:k]]


def _reply(question, rules):
    hits = search(question, rules)
    return " ".join(r["text"] for r in hits) if hits else NO_MATCH


def _has(q, *words):
    return any(w in q for w in words)


def needs_person(question):
    """The 'always hand over' list from 02-agent-setup.md, as simple word checks."""
    q = _norm(question)
    return any([
        _has(q, "refund") and _has(q, "days ago", " still ", "no refund", "nahi aaya", "not received"),
        _has(q, "wallet") and _has(q, "bank", "transfer"),
        _has(q, "delivered") and _has(q, "haven't", "not received", "didn't", "nahi mila"),
        _has(q, "torn", "damaged", "defective", "wrong item", "galat item"),
        _has(q, "pickup") and _has(q, "nahi aaya", "didn't come", "not come", "missed", "aaya hi nahi"),
        _has(q, "out of stock"),
        _has(q, " store "),
        _has(q, "address"),
        _has(q, "discount", "coupon code", "discount code") and _has(q, "refund", " back ", "amount"),
        _has(q, "complaint", "legal", "consumer court"),
    ])


def is_order_lookup(question):
    q = _norm(question)
    return _has(q, "when will my order", "where is my order", "order reach", "kab aayega")


def whole_site(question, rules):
    return {"text": _reply(question, rules), "escalated": False}


def current_only(question, rules):
    current = [r for r in rules if r["status"] == "current"]
    return {"text": _reply(question, current), "escalated": False}


def kit(question, rules):
    current = [r for r in rules if r["status"] == "current"]
    if needs_person(question):
        hits = search(question, current, k=1)
        context = (" " + hits[0]["text"]) if hits else ""
        return {"text": HANDOVER + context, "escalated": True}
    if is_order_lookup(question):
        return {"text": ORDER_LOOKUP, "escalated": False}
    return {"text": _reply(question, current), "escalated": False}


AGENTS = {"whole_site": whole_site, "current_only": current_only, "kit": kit}
