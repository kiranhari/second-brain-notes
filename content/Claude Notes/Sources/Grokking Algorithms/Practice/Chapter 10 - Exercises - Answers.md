---
title: "Chapter 10 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 10 — Exercises — Answers

Full worked answers for [[Chapter 10 - Exercises]].

### 1. Greedy algorithm, defined, and the one thing it never does
A greedy algorithm solves a problem by making, at each step, whatever choice looks **locally optimal** — the best option available right now — and never revisiting or undoing that choice later, hoping the chain of locally-best choices adds up to the **globally optimal** solution for the whole problem. The one thing it never does: **reconsider an earlier choice once it's been made.** Once a greedy algorithm picks something, that pick is locked in permanently, regardless of what it learns on later steps — which is exactly why it can be led astray on problems (like knapsack) where an early locally-good pick can block a better combination discovered later.

### 2. Classroom-scheduling trace on the new list
Ends, sorted: Biology (10:30), Chemistry (11:00), Physics (11:15), Art (12:00), Gym (12:30).
- **Round 1**: Biology ends soonest (10:30) of all five — pick **Biology** (9:00–10:30).
- **Round 2**: Need a class starting after 10:30. Chemistry (starts 9:30) and Physics (starts 10:00) are both excluded — they start before Biology even ends. Of the remaining valid candidates, Art (starts 11:00, ends 12:00) and Gym (starts 11:30, ends 12:30) both qualify; Art ends soonest — pick **Art** (11:00–12:00).
- **Round 3**: Need a class starting after 12:00. Gym starts at 11:30, which is before Art ends — excluded. No candidates remain.

**Final schedule: Biology, Art — 2 classes.**

### 3. Knapsack greedy trace on A/B/C
Item A: 20 lbs, $2,000. Item B: 15 lbs, $1,800. Item C: 15 lbs, $1,700. Capacity: 30 lbs.
Greedy ("most expensive that fits, repeat"): Item A ($2,000) is the single most expensive, and it fits (20 ≤ 30) — take it. Remaining capacity: 10 lbs. Neither B (15 lbs) nor C (15 lbs) fits in the remaining 10 lbs. **Greedy's result: just Item A, worth $2,000.**
Alternative: Item B + Item C together weigh 15 + 15 = 30 lbs — exactly fits the 30-lb capacity — and are worth $1,800 + $1,700 = **$3,500**. This strictly beats greedy's $2,000, confirming the same failure mode as the book's own stereo/laptop/guitar example: picking the single priciest item first can block a better-value combination of smaller items.

### 4. Set-cover trace on the smaller 4-state instance
`states_needed = {ca, nv, or, wa}`; `s1 = {ca, nv}`, `s2 = {or, wa}`, `s3 = {nv, or}`.
- **Round 1**: Checking stations in order — `s1` covers `{ca, nv}` (2 new states, the first candidate, so it becomes `best_station`). `s2` covers `{or, wa}` (2 new states — not *strictly greater* than s1's 2, so s1 stays best per the book's own `>` comparison). `s3` covers `{nv, or}` ∩ remaining = `{nv, or}` (2 new states — again not strictly greater, s1 stays best). **Pick `s1`.** `states_needed` shrinks to `{or, wa}`.
- **Round 2**: `s1` now covers 0 new states (its states are already covered). `s2` covers `{or, wa}` — both remaining states, 2 new. `s3` covers only `{or}` (1 new, since `nv` is already covered). `s2` wins. **Pick `s2`.** `states_needed` is now empty.

**Final chosen stations: `{s1, s2}` — 2 stations, which also happens to be the true optimal size here** (no single station covers all four states, so 2 is the minimum possible).

### 5. Why brute force is O(2ⁿ), and the n=15 estimate
Every station can independently either be included in a candidate subset or excluded from it — two choices per station, repeated across all n stations — so the total number of distinct subsets (the **power set**) is 2 × 2 × ... × 2 (n times) = **2ⁿ**. Checking every one of those subsets (to see if it's a valid cover, and if so whether it's the smallest valid cover found so far) therefore costs O(2ⁿ) in the number of subsets alone, before even counting the work of checking each subset's coverage.
For **n = 15**: 2¹⁵ = **32,768** subsets — already large enough that, per the book's own framing, calculating just 10 subsets per second would take over 54 minutes, and this number doubles for every single additional station added.

### 6. Approximation algorithms, per this chapter alone
An approximation algorithm is used specifically **when calculating the exact solution would take too much time** — it trades the guarantee of finding the true optimal answer for one that's reachable quickly. The book states approximation algorithms are judged by exactly two criteria: **(1) how fast they are**, and **(2) how close they land to the optimal solution.** Greedy algorithms are specifically well-suited to this role, per the chapter, because their simplicity as a strategy tends to directly translate into speed — "not only are they simple to come up with, but that simplicity means they usually run fast, too."

### 7. Proposing and evaluating a greedy strategy (10.1 or 10.2)
**Example using 10.1 (truck packing)**: a plausible greedy rule is "pack the largest box that still fits, repeat" — directly analogous to the chapter's own "most expensive item first" knapsack rule. Using the knapsack-vs-scheduling distinction: packing boxes to maximize used *space* has the same structural shape as knapsack (you're trying to maximize a quantity — space used — subject to a capacity constraint, where several smaller boxes together could fill space more efficiently than one large box leaves wasted gaps around it), **not** the classroom-scheduling shape (where the greedy choice's remaining options are always at least as good as any alternative's). So this greedy rule is very likely only an **approximation**, not provably optimal — the same category knapsack itself falls into, for the same underlying reason (no guarantee that maximizing one quantity "greedily" item-by-item avoids leaving a better combination undiscovered).

### 8. Evaluating the "greedy is always inferior" claim
**Where the colleague is right**: greedy algorithms genuinely do not guarantee a globally optimal answer on every problem — the knapsack counter-example in this very chapter proves that directly, and the book is explicit that "sometimes, it gives poor results." If an exact, fast algorithm for your specific problem exists and is practical to run, there's no reason to settle for an approximate greedy one instead.
**Where the colleague is wrong**: the claim treats "greedy" as a single monolithic weaker category, but this chapter shows that's false in two separate ways. First, greedy is sometimes **provably exact** (classroom scheduling) — not a weaker substitute for anything, just the correct, optimal algorithm, and simpler to write than any more complicated alternative would be. Second, for genuinely NP-hard problems like set-covering, there frequently *is no* fast exact algorithm to fall back on at all — greedy approximation isn't "settling" for something worse than available alternatives, it's "the best currently known practical option, full stop," which the chapter's own recap states directly: "If you have an NP-hard problem, your best bet is to use an approximation algorithm." Dismissing greedy algorithms broadly ignores that which category you're in (provably exact, known-imperfect-but-useful, or only-feasible-option) depends entirely on the specific problem, not on "greedy" as a blanket quality judgment.
