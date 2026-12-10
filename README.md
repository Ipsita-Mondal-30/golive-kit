# Go-live kit: getting an AI support agent right before it talks to shoppers

**A worked example on one real D2C brand (SNITCH, men's fashion), built only from its public pages.**

Getting an AI agent live in days is the easy part. The hard part is making sure that on day 1 it doesn't quote an
old rule, promise a refund date the brand can't keep, or answer a question it should have handed to a person. This
kit is the work I'd do **before** go-live, so the agent starts closer to its month-one resolution rate.

## What I found (from public pages only)
- **The public pages give up to three answers to the same question.** The current site and old pages that are still
  live disagree on cancellation (1 hour vs 6 hours vs until dispatch), return fees, COD refunds and refund timing.
  The brand's own Terms list the old domain as an official website. **9 conflicts.**
- **11 common questions have no written answer,** including failed wallet-to-bank transfers, missed return
  pickups and out-of-stock exchanges.
- **Those gaps match the complaints in recent public reviews:** refunds not arriving and return pickups not happening.
- **Some rules come from outside the brand:** consumer-complaint deadlines, not refusing returns of defective goods,
  and WhatsApp's 24-hour reply window, which means a handover a person picks up after 24 hours can't simply reply.

## Measured: what each fix changes
I ran three simple agents through the 30-question test pack. All three use the **same keyword search** over the
same [knowledge base](kb/rules.json). Only what they read and whether they hand over differ.

| Agent | Passed | Repeated a stale or wrong rule | Missed a handover | Go-live? |
|---|---|---|---|---|
| Bot reading the whole public site | 10/30 | 8 | 11 | No |
| **Fix 1:** current pages only | 17/30 | **0** | 11 | No |
| **Fix 2:** + handover rules and order lookup | **29/30** | 0 | **0** | **Yes** |

- **Cleaning the sources removes every stale answer.** The whole-site bot answered "can I cancel?" with both the
  1-hour rule and the old 6-hour WhatsApp rule in the same reply.
- **Handover rules close the rest.** Without them, refunds that are late, parcels marked delivered but missing, and
  formal complaints all get a policy quote instead of a person.
- **The one remaining failure is the checker being strict:** the answer says "picked up" and the check looks for
  "pickup". That's why a person reads every failure, not just the score.

**How to read this honestly:** these are keyword bots, not a language model, so the numbers show the *effect of each
fix*, not how a real agent would score. The "Fix 2" agent was built alongside the test pack, so its score shows the
design works on these cases, not that it would on new ones. Full results: [baseline/RESULTS.md](baseline/RESULTS.md).

## What's in the kit
| File | What it is |
|---|---|
| [01-policy-gap-report.md](01-policy-gap-report.md) | The 9 conflicts and 11 gaps, the risk each one creates, and the 5 questions to settle with the brand's support lead before go-live |
| [02-agent-setup.md](02-agent-setup.md) | Draft system prompt, which sources to use and which to ignore, procedures for the 5 most common requests, handover rules and the handover note |
| [03-test-pack.json](03-test-pack.json) | 30 shopper questions (9 in Hinglish, 11 that must be handed to a person), each saying whether the agent should answer or hand over, what it must say and what it must never say |
| [check.py](check.py) | Scores any agent's answers against the test pack and says whether it's ready for go-live |
| [04-rollout-plan.md](04-rollout-plan.md) | Chat, then email, then actions, then voice, with a pass/fail gate before each step |
| [kb/rules.json](kb/rules.json) | Every public rule in short form, marked current or stale, with its source |
| [baseline/](baseline/) | The three comparison agents, their answers and [RESULTS.md](baseline/RESULTS.md) |
| [SOURCES.md](SOURCES.md) | Every page and rule used, with the date it was read |

## Using the test pack
```bash
python3 check.py --template answers.json   # writes the 30 questions with blank answers
# paste in the agent's reply for each one, and set "escalated": true when it handed over
python3 check.py answers.json              # scores it
python3 baseline/run.py                    # re-run the three-agent comparison
python3 -m unittest discover -s tests      # 19 tests: scorer, pack, knowledge base, baselines
```

**Go-live gate:** 90%+ pass, **zero** forbidden statements (such as quoting the old 6-hour cancellation), and
**zero** missed handovers. A missed handover blocks go-live even at 97%: that one is a shopper with a missing
refund being told to wait.

Example: sample answers with two deliberate mistakes score 93%, but go-live is still blocked:
```text
Passed 28/30 (93%)
By topic: cancellation 3/3, returns 6/7, exchanges 3/3, refunds 4/5, cod 3/3, delivery 4/4, damaged 2/2, other 3/3
Problems: missed_handover x1, missing x1
  FAIL RET-03: missing: 25
  FAIL REF-04 [CRITICAL]: missed_handover
Ready for go-live: NO (needs 90%+, no forbidden statements, no missed handovers)
```

## Honest limits
- **Outside view only.** Built from public pages read on 10 Dec 2026. I have no access to the brand's systems,
  tickets or internal policies, and I'm not affiliated with it. Some "conflicts" may already be settled internally;
  the point is that an agent reading the public site wouldn't know which answer is current.
- **Not yet run against a real AI agent.** The comparison above uses simple keyword bots. The pack is ready to run
  against any agent that can answer the 30 questions. Word matching is a first check, not a replacement for a person
  reading the failures.
- **No baseline numbers.** Resolution rates and targets would come from the brand's own conversations.

Python 3.9+, standard library only.
