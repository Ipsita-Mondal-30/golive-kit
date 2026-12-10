# 4. Rollout plan

The order follows a typical AI support rollout: chat, then email, then actions in the brand's systems, then voice.
What's added here is a gate before each step, so the agent takes on more only once it has shown it gets the
current step right.

| When | What goes live | Gate to move on |
|---|---|---|
| **Before go-live** (day 0) | Nothing. Settle the 9 conflicts and 11 gaps on a 30-minute call with the support lead. Remove the old pages from what the agent reads; ideally redirect them on the website too. | Every conflict has one agreed answer, or is marked "hand to a person". |
| **Days 1–3** | WhatsApp, Instagram and web chat. Policy answers and order tracking (reading only). A person approves every reply that cancels, returns or hands over. | Test pack: **90%+ pass, no forbidden statements, no missed handovers** (`python3 check.py answers.json`). |
| **Week 2** | Email joins. The agent raises returns and exchanges, and cancels within the 1-hour window, without approval. | 50 approved examples per action with no errors. The test pack re-run after every prompt change. |
| **Weeks 3–4** | A "where is my refund" flow that messages shoppers first: an update when the refund is confirmed, and another if it isn't paid within 7 banking days. These go out as approved WhatsApp utility templates (the shopper hasn't just written in), and each one is charged, so send only on a real status change. | Fewer shoppers asking "where is my refund" in week 4 than in week 1. |
| **Month 2** | Voice, on the same knowledge and rules. | Call handovers include a summary, so the shopper never repeats themselves. |

## Why refunds first
The recent public reviews I read complain about refunds not arriving, wallet-to-bank transfers failing and return
pickups not happening. A shopper who has already chased three times won't be calmed by a faster bot. They
need to be told the status *before* they ask, and passed to a person *the first time* something has gone wrong.

## What I'd measure from day 1
| Measure | Why |
|---|---|
| Share of conversations resolved without a person, **by topic** | Shows which topics the agent can take over next, not just one overall number. |
| Handover reasons | Each repeated reason is a gap to close in the policy or the procedures. |
| "Where is my refund" conversations per 100 returns | The main sign that refund updates are working. |
| Shoppers who contact again about the same order within 48 hours | Catches answers that sounded right but didn't solve anything. |
| Test-pack score after every prompt or policy change | Stops a fix in one place from breaking another. |

**I have no baseline numbers for this brand.** They'd come from its first 2 weeks of conversations, and targets
should be agreed with the brand from there.
