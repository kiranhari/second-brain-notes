---
title: "Applying Incentive-Caused Bias to a Fresh Scenario (Worked Example)"
tags: [book-notes, poor-charlies-almanack, worked-example]
---

# Applying Incentive-Caused Bias to a Fresh Scenario (Worked Example)

See [[Talk 11 - Psychology of Human Misjudgment (Part 1 - Tendencies 1-9)]].

Munger's framework: (1) identify what behavior the reward structure actually pays for versus what you *think* it pays for, (2) look for the gap, (3) expect people — even decent people — to drift toward the paid-for behavior and rationalize it, and (4) design an anti-gaming antidote (a Patterson cash register, a Defense Department felony statute, a Walton zero-exception rule) rather than relying on moral suasion alone.

## Case 1 — Federal Express (from the source)
**Situation:** Night-shift workers paid hourly had no incentive to finish fast; the business needed all planes loaded quickly every night.
**The gap:** Paid for = hours worked. Needed = fast, error-free task completion. These are opposed: the faster you finish, the fewer hours you bill.
**Antidote applied:** Switch to pay-per-shift with a "go home once done" clause — now paid-for behavior and needed behavior point the same direction.

## Case 2 — Westinghouse hotel-loan accounting (from the source)
**Situation:** A lending subsidiary's accounting based credit-loss provisions on its historically safe loan book, then the company plunged into much riskier 95%-of-value hotel construction loans.
**The gap:** Paid for (via reported "profit," which drove internal praise and bonuses) = high up-front booked income on these new loans. Needed = accurate loss provisioning against genuinely higher risk.
**Antidote that should have applied, and didn't:** Sound accounting tied to the *actual* risk class of the new loans, not the historical risk class of the old book — the fix Munger says senior executives and accountants failed to build.

## Step 1 — Extract the reusable procedure
1. State what the reward or evaluation metric literally pays for, in the most literal terms possible (not what it was *intended* to reward).
2. State what the organization or relationship actually needs.
3. Find the gap between 1 and 2 — this gap is where incentive-caused bias will grow, regardless of the individual's character.
4. Predict the specific rationalized behavior a normally decent person will drift toward to capture the reward in step 1.
5. Design a structural antidote (not a moral appeal) that closes the gap directly — ideally one that makes the gamed behavior *harder to do*, the way a cash register makes theft harder, rather than one that merely asks people not to do it.

## Step 2 — Apply the procedure to a fresh scenario
**New scenario:** A SaaS company pays its customer-support team a bonus based on "tickets closed per day," intending to reward efficient, responsive support.

Applying the procedure:
1. **Literally paid for:** closing tickets quickly, counted per day, regardless of whether the underlying problem was actually solved.
2. **Actually needed:** customers' problems genuinely resolved, ideally on the first contact, building long-term retention.
3. **The gap:** "closing a ticket" and "solving the problem" are not the same action, and the metric cannot tell them apart.
4. **Predicted drift:** support agents will start closing tickets prematurely — marking issues "resolved" after a surface-level reply, encouraging customers to "reply if it's still broken" (which most won't bother to do), quietly shifting the real cost onto customer churn that shows up weeks later in a different team's numbers. No individual agent needs to be dishonest for this to happen; each one is just rationally following the metric they're measured on, exactly like the Xerox salesmen pushing the inferior machine for a better commission.
5. **Structural antidote:** pair "tickets closed per day" with a reopened-ticket penalty and a post-resolution customer satisfaction score tied to the *same* bonus pool, so the easiest way to hit the metric becomes identical to the easiest way to actually solve the problem — the same move Patterson made with the cash register: don't ask employees to resist temptation, remove the structural option to profit from the shortcut.

This is a testable prediction, not just a plausible story: if the company already has ticket-reopen-rate or CSAT data from before and after a metric change like this, the procedure predicts reopened-ticket rates and customer churn should visibly improve once the bonus is re-weighted — a check the company could actually run, the same way Federal Express's fix was checkable against delivery-speed data before and after the pay change.

## Step 3 — Where the procedure can misfire
If the "actual need" in step 2 is itself ambiguous or contested (e.g., is first-contact resolution really more valuable than fast triage and escalation for a complex product?), redesigning the metric around the wrong "actual need" just relocates the gap rather than closing it. Diagnose step 2 carefully — ideally with real outcome data, not assumption — before redesigning the incentive in step 5.

## Self-check
Does this procedure require that the reward structure be the *primary* lever, versus culture or individual character? Munger's own claim is yes — he explicitly argues decent people drift into bad behavior "both consciously and subconsciously" under bad incentives, which is why his antidotes are structural (cash registers, felony statutes, zero-exception rules) rather than exhortative ("try to be more honest"). If an organization's actual problem is a genuinely dishonest individual rather than a gap in the metric, this specific procedure will not fix it — that would be a hiring or management problem, not an incentive-design problem.
