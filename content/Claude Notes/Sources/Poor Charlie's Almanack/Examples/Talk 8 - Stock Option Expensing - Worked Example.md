---
title: "Talk 8 — Stock Option Expensing (Worked Example)"
tags: [book-notes, poor-charlies-almanack, worked-example]
---

# Talk 8 — Stock Option Expensing — Worked Example

See [[Talk 8 - The Great Financial Scandal of 2003]].

Munger's claim is arithmetic, not just rhetoric: letting a company omit a real compensation cost from reported earnings mechanically inflates reported earnings per share (EPS) by exactly the amount omitted, with zero change to the underlying business. This walks through simplified, round numbers to make that mechanism concrete and checkable.

## Setup
A fictional company, "SteadyCo," has 100 million shares outstanding and genuinely earns $200 million in real operating profit before any compensation decisions — i.e., this is the honest economic result, identical under either accounting treatment. SteadyCo's board needs to pay $50 million in employee compensation this year and is choosing between two methods that cost the company the *same real economic amount*:

- **Method 1 — Cash bonus:** Pay $50 million in cash bonuses. This is unambiguously expensed, reducing reported pre-tax profit from $200 million to $150 million.
- **Method 2 — Stock options (pre-FAS 123R accounting, as in the talk):** Grant options whose in-the-money "bargain element" is worth $50 million to employees when exercised — economically identical compensation — but under the accounting rule Munger describes, this bargain element does **not** have to be counted as a compensation expense on the income statement. Only a much smaller, separately disclosed footnote estimate (not reflected in reported net income) is required.

## Year 1 — the arithmetic

| | Method 1 (cash bonus, expensed) | Method 2 (options, unexpensed) |
|---|---|---|
| Real operating profit | $200,000,000 | $200,000,000 |
| Compensation cost (real, economic) | $50,000,000 | $50,000,000 |
| Compensation cost *counted* in reported pre-tax profit | $50,000,000 | $0 |
| Reported pre-tax profit | $150,000,000 | $200,000,000 |
| Shares outstanding | 100,000,000 | 100,000,000 |
| Reported EPS (pre-tax, for simplicity) | $1.50 | $2.00 |

Nothing about SteadyCo's actual business changed between the two columns — same real profit, same real compensation cost, same shares outstanding. The entire $0.50/share EPS gap (33% higher reported EPS under Method 2) is a pure accounting artifact, exactly matching the mechanism Munger describes for Quant Tech's officers substituting option-exercise profit for cash bonuses.

## Scaling it up — Quant Tech's own numbers, re-derived
The talk states that substituting $400 million of 1982 incentive-bonus expense with equivalent unexpensed option-exercise profit, while buying back the shares issued, would have driven Quant Tech's reported 1982 earnings from $100 million to $500 million — a 400% increase — with share count unchanged. Check the logic with the same method as above:

- Real 1982 earnings (correctly stated, including the $400M in real compensation cost): $100 million.
- Remove the $400 million compensation-cost line from the income statement (by re-labeling it as unexpensed option-exercise profit instead of a cash bonus): reported earnings rise by exactly $400 million, to $500 million.
- Because the company uses the cash it saved on bonuses *plus* the option exercise price employees pay to buy back and retire an equal number of shares, share count stays flat — so **all** of the $400 million of "earnings growth" flows straight through to EPS, with no dilution to offset it.
- Result: $500M ÷ (unchanged share count) vs. $100M ÷ (same share count) = a 5x reported-earnings figure, or +400%, matching the talk's own number exactly.

## What this proves, and what it doesn't
This confirms the mechanism is simple, mechanical multiplication — not some subtle or disputable accounting judgment call. Any company with a large compensation-to-revenue ratio (like Quant Tech's 70%) has an outsized version of this lever available, because a bigger piece of its cost base is eligible to be "disappeared" this way. It does **not** prove that every company using stock options in this era was committing fraud — many used options moderately, for legitimate retention purposes, without materially distorting reported earnings. The fraud, in Munger's telling and in the real 2006 options-backdating scandal, lay specifically in using the loophole *aggressively and non-disclosed*, not in using stock options as compensation at all.

## Self-check
Does this depend on an unrealistic assumption that 100% of compensation could be converted to options? No — the arithmetic scales linearly with whatever fraction is converted; a company converting 10% of bonus expense to unexpensed options gets a proportionally smaller, but directionally identical, EPS boost. The core result — that reported EPS rises by exactly the dollar amount of compensation cost removed from the income statement, divided by share count — holds regardless of scale, which is exactly why Munger calls the resulting earnings "phony": the company enjoys no true favorable economic effect from the reported increase, only a reporting change.
