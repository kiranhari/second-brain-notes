---
title: "Frictional Cost Compounding (Worked Example)"
tags: [book-notes, poor-charlies-almanack, worked-example]
---

# Frictional Cost Compounding — Worked Example

See [[Talk 6 - Investment Practices of Leading Charitable Foundations]].

Munger's claim in Talk Six is that a ~3%/year frictional-cost drag, combined with a mandatory ~5% annual payout, can quietly shrink a foundation every year even while it feels rich in a bull market. This walks through the actual arithmetic over 30 years, isolating cost as the only variable, to see whether the claim holds up as more than a rhetorical flourish.

## Setup
A $100,000,000 foundation. Assume a constant 7% gross real return every year (removing year-to-year noise, as Munger's own talk does, to isolate the structural effect) and a fixed 5% annual payout of the foundation's value, taken at year-end. Three cost scenarios, matching the numbers in the talk:

- **Scenario A — Berkshire-style (0.1%/yr cost):** net return before payout = 7% − 0.1% = 6.9%
- **Scenario B — Moderate layered cost (1%/yr cost):** net return before payout = 7% − 1% = 6%
- **Scenario C — Heavy layered cost, Munger's "3%" case:** net return before payout = 7% − 3% = 4%

Each year: `End Value = Start Value × (1 + net return) − (5% × Start Value)`

## Year-by-year (selected years)

| Year | Scenario A (0.1% cost) | Scenario B (1% cost) | Scenario C (3% cost) |
|---|---|---|---|
| 0 | $100,000,000 | $100,000,000 | $100,000,000 |
| 1 | $101,900,000 | $101,000,000 | $99,000,000 |
| 5 | $109,867,924 | $105,101,005 | $95,099,005 |
| 10 | $120,709,608 | $110,462,213 | $90,438,208 |
| 15 | $132,621,141 | $116,096,896 | $86,005,835 |
| 20 | $145,708,095 | $122,019,004 | $81,790,694 |
| 30 | $175,883,670 | $134,784,892 | $73,970,037 |

(Scenario A and B figures computed by compounding `×1.019` and `×1.01` per year respectively; Scenario C by `×0.99` per year — i.e., Scenario C's net-of-payout growth factor is actually *below* 1, confirming Munger's claim it shrinks every single year.)

## What this shows
- **Scenario C (3% cost) shrinks every single year**, exactly as Munger's talk states: 4% gross-after-cost minus 5% payout is a guaranteed −1%/year decline, with no dependence on luck, skill, or market timing. Over 30 years the foundation loses about 26% of its real value while still "investing successfully" at a respectable 4% net-of-fee return — the shrinkage is purely a payout-versus-cost structural fact, invisible unless you do exactly this arithmetic.
- **Scenario B (1% cost) grows slowly** — a bit over 1% net per year after payout — showing that even a seemingly modest 1% all-in cost (which Munger explicitly flagged as already a bad outcome: "particularly so, as its present total croupier costs exceed 1 percent of principal") erodes most of the margin between gross return and payout rate.
- **Scenario A (0.1% cost, the Berkshire-style case) grows close to 2%/year net of payout** — nearly double Scenario B's growth rate — purely from a 0.9-percentage-point cost difference. Over 30 years, Scenario A ends more than double Scenario C's ending value ($176M vs. $74M), on identical gross returns. The entire divergence is cost structure, nothing else.

## Self-check
Does this depend on an unrealistic constant 7% return assumption? Partly — real markets don't return a flat 7% every year. But the point of holding gross return constant is exactly to isolate the cost variable Munger is arguing about; adding realistic volatility (good years and bad years) would not change the conclusion, since the cost drag applies identically regardless of sequencing, while volatility affects all three scenarios roughly equally in relative terms (ignoring second-order sequence-of-returns effects, which would modestly worsen Scenario C's case further, since it has the least cushion to absorb a bad year). The core result — that holding payout and gross return fixed, cost differences this size compound into dramatically different 30-year outcomes — is robust to that simplification.
