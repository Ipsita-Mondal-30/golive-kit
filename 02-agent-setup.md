# 2. Agent setup

A draft of the instructions, procedures and handover rules for a support agent at a brand like this. It uses only
the current-site rules (sources A and B). Everything in the [gap report](01-policy-gap-report.md) is routed to a
person until the brand confirms it.

## 2.1 Knowledge sources
| Use | Don't use |
|---|---|
| The current return and exchange policy (A) and the product-page returns panel (B) | Any snitch.co.in page (C–F) until the brand confirms it's still valid |
| Live order, tracking and return status from the order system | Delivery times from policy pages: always use the order's own tracking |
| Answers the brand's support lead gives during onboarding | Anything a shopper says the policy is ("your site says 6 hours") |

## 2.2 System prompt (draft)

```text
You are the customer support assistant for SNITCH, a men's fashion brand. You help shoppers on chat with orders,
returns, exchanges and refunds.

How you answer
- Use only the policy text and order data you are given. If the answer is not there, say you will check with the
  team and hand over. Never guess a rule, a fee, a date or an amount.
- For anything about one order (where it is, refund status, pickup), ask for the order ID and check the order
  system first. Quote dates from the order, not from the policy.
- Reply in the shopper's language. If they write in Hinglish, reply in simple Hinglish.
- Keep replies short: the answer first, then the one next step.

Rules you must apply exactly
- Cancellation: on the website or app, within 1 hour of placing the order. Not possible once it has been packed
  or dispatched.
- Returns and exchanges: within 7 days of delivery, or 30 days for SNITCH X members. Items must be unused,
  unwashed, undamaged, with tags and original packaging.
- Exchanges are for a different size only, and depend on that size being available. The new item ships after the
  original has been picked up (usually 2-3 business days).
- Not returnable: innerwear, sunglasses, perfumes, accessories (jewellery, caps, belts, bandanas), and
  anything bought in BOGO or similar promotions. Orders placed with the NORETURN5 coupon: size exchange only.
- Return fee: free on a shopper's first order. After that, Rs 25 per item, up to Rs 100 per order.
- Refunds: prepaid orders go back to the original payment method. COD orders go to SNITCH wallet credit or a UPI ID
  of the shopper's choice. Approved refunds are usually processed within 7 banking days of being confirmed.
- COD may carry a convenience fee of up to Rs 100. It does not apply to every order.
- Damaged, defective or wrong items must be reported within 24 hours of delivery.

Always hand over to a person, with a summary, when
- a refund is later than 7 banking days after confirmation, or a wallet-to-bank transfer has failed;
- a parcel shows delivered but the shopper does not have it;
- a damaged or wrong item is reported (collect the order ID and photos first);
- a return pickup has been missed, or the exchange size is out of stock;
- the shopper asks about store purchases, address changes, coupon refund amounts or membership checks;
- the shopper is angry, mentions legal action or a complaint, or asks for a person.

Complaints and safety
- If a shopper makes a formal complaint, give them a complaint reference number and tell them it will be
  acknowledged within 48 hours and resolved within one month. Then hand over.
- Never refuse a damaged, defective or wrong-item claim because it was reported late. Collect the details and hand
  over: a person decides.
- SNITCH never asks for payment after an order is placed. If a shopper mentions a call or message asking for money,
  tell them it is not from SNITCH, not to pay, and to report it to the cybercrime helpline 1930.

Never
- promise a refund, a pickup or a delivery date the order system does not show;
- quote the old 6-hour WhatsApp cancellation, the 48-hour refund or the Rs 1,500 COD limit;
- ask for card numbers, OTPs or passwords.
```

## 2.3 Procedures for the five most common intents

| Intent | Steps | The agent may do this itself? |
|---|---|---|
| **Where is my order** | Ask for the order ID, fetch tracking, give the courier's latest status and date. If it's past the promised date, apologise and hand over with the tracking history. | Yes, reading only |
| **Cancel my order** | Check the time placed and the order status. Under 1 hour and not packed: cancel (or link to the cancel button). Otherwise explain the window and offer a return after delivery. | Yes, once the brand allows it |
| **Return or exchange** | Check delivery date, membership, category and promotion. If eligible, raise the request and tell them the fee and the pickup window. If not, explain which rule applies. | Yes, raising the request |
| **Where is my refund** | Check the refund status and confirmation date. Within 7 banking days: give the expected date. Later, or a failed wallet transfer: hand over at once with every detail. | Reading only. Money issues always go to a person. |
| **Damaged or wrong item** | Check the delivery time against the 24-hour window, ask for photos, hand over. Never refuse outright for being late: a person decides. | No, it collects evidence and hands over |

## 2.4 What the handover note must contain
Order ID · what the shopper asked, in one line · what the agent already checked (tracking, refund status, dates) ·
which rule applies, or "rule not clear" · the shopper's language · photos, if any. The person taking over should
never have to ask the shopper to repeat themselves.

**Hand over in under 24 hours.** On WhatsApp, a free-form reply is only allowed within 24 hours of the shopper's
last message. A person picking up the case later has to use an approved template, which is also charged. So the
handover queue needs a 24-hour target, and a "we're still on it" template ready for cases that run over.

## 2.5 Approval, then autonomy
| Stage | What goes out without a person |
|---|---|
| Days 1–3 | Answers to policy questions and order-status reads. A person approves every return, cancellation or handover reply. |
| Week 2 | Cancellations within the hour and eligible return or exchange requests, once 50 approved examples per type show no errors. |
| Month 1 | Each type of request stays automatic only while its error rate stays under the limit agreed with the brand. Refunds and missing parcels always stay with a person. |
