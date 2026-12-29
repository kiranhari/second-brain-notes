---
title: "Chapter 1 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 1 — Quiz — Answers
Questions: [[Chapter 1 - Quiz]]

## Medium

**M1. B.** The chapter states this explicitly as a "Take-Home Lesson": algorithms always produce a correct result, while heuristics may usually do a good job but offer no guarantee. (A) and (C) describe superficial or false distinctions — notation choice and speed are independent of correctness guarantees. (D) directly contradicts the chapter's own stated distinction.

**M2. B.** A problem specification has two parts: the complete set of allowed input instances, and the required output properties; an instance is one specific input drawn from that set (e.g. sorting is the problem, a specific array is an instance). (A), (C), and (D) all invent relationships the chapter never states.

**M3. C.** The chapter gives concrete numbers: `20!` ≈ 2.4×10¹⁸ orderings, uncountable in a day even on the fastest computer, and for realistic n≈1,000 "all of the world's computers working full time wouldn't come close to finishing... before the end of the universe." (A) is false — the algorithm is correct, just slow. (B) and (D) are fabricated constraints not discussed in the chapter.

**M4. B.** Verifiability (you can compute the algorithm's answer on the instance and display a provably better one) and simplicity (boil away unnecessary detail so the failure reason is clear). (A), (C), (D) are invented properties not stated by the book.

**M5. C.** `OptimalScheduling` accepts whichever remaining job has the earliest completion (finish) date, then discards anything it conflicts with — this is the key insight the chapter builds up to, proven correct because the earliest-finishing job can never cost you an optimal solution. (A) is `EarliestJobFirst` (wrong, blocked by long early jobs). (B) is `ShortestJobFirst` (wrong, can block two better jobs). (D) is a rule the chapter never actually proposes.

## Hard

**H1. B.** The book explicitly makes this point: fixing the start point to be leftmost works for the specific horizontal-line example, but rotating that exact same point configuration 90 degrees makes every point equally "leftmost" (now it's about top/bottom), so the hopscotching failure reappears in the vertical direction — "no matter what you do to pick the first point, the nearest-neighbor rule is doomed to work incorrectly on certain point sets." (A) is the misconception this question targets. (C) and (D) are fabricated constraints.

**H2. A.** On the two parallel rows (Figure 1.4), the closest pairs of points are the ones that span the narrow gap between rows (distance `1-e`), not the slightly-wider neighboring pairs within each row (distance `1+e`). Connecting these cross-gap pairs first forces the final tour to repeatedly zig-zag across the gap rather than sweeping around each row's boundary, producing a tour "over 20% farther than necessary" as `e → 0` (and the book notes the penalty can be considerably worse on other instances). (B), (C), (D) are fabricated failure modes — the heuristic does terminate and does produce a valid single cycle, just a bad one.

**H3. B.** For odd `y`, the recursive call is `Increment(⌊y/2⌋)` — roughly half of `y`, not `y-1` — so an inductive hypothesis that only assumes correctness "at n-1" has nothing to say about correctness "at roughly n/2." The book explicitly strengthens the hypothesis to cover all `y ≤ n-1` to fix this (costing nothing extra to assume, but necessary to make the proof go through). (A) is false — there is a base case (`y=0`). (C) is false — induction is exactly the right tool here, as the chapter demonstrates. (D) is false — the function is proven correct, just not by the naive hypothesis alone.

**H4. B.** The book states this directly: generalizing the scheduling problem to allow gapped intervals means the earliest-completion-time algorithm would not work, and "no efficient algorithm exists for this generalized problem." This is offered as the chapter's example of narrowing allowed instances being an "honorable" technique — the original restriction (no gaps) is precisely what makes an efficient algorithm possible at all. (A) is false per the book's own text. (C) and (D) are fabricated constraints.

**H5. C.** The chapter's stated claim is that recursion *is* mathematical induction — both have general and boundary conditions, with the general condition breaking the problem into smaller pieces, and understanding either should let you see why the other works. (A) understates the relationship the book explicitly draws. (B) and (D) invent asymmetries or restrictions the book never states.

## Very Hard

**V1. B.** The team's first model required covering *every* possible `l`-subset of the candidate set `S` — but the actual guarantee (at least `j` of the `n` numbers in `S` are genuinely correct) means many `l`-subsets can never actually occur among the true winning numbers, so requiring coverage of all of them was strictly more (and more expensive) than necessary. The client's 5-ticket solution exposed this by covering the *real* requirement with far fewer tickets than the over-constrained 28-ticket model demanded. (A), (C), (D) are fabricated technical failure modes not described in the war story — the actual bug was in the model, not the implementation.

**V2. B.** This mirrors the chapter's own method precisely: any greedy "always pick the X-est option" rule — including a hypothetical "most slack time first" rule — needs either an explicit correctness proof (as the book constructs for `OptimalScheduling`'s earliest-finish rule, based on the earliest-finishing job never being excludable from some optimal solution) or a demonstrated counter-example, before it can be trusted. Sounding locally plausible is not evidence of global correctness, which is the chapter's repeated point across two separate problem domains. (A), (C), (D) all invent blanket rules the chapter never states (it neither declares all non-optimal-looking rules wrong by default, nor exempts time-based rules from scrutiny, nor ties correctness to an instance-size threshold).

**V3. B.** This is exactly the mechanism the chapter flags as the "free lunch" of algorithm analysis: when each step's contribution shrinks by a constant fraction (geometric decay, `a<1`), the *total* summed work across an unbounded (or n-sized) number of steps is still bounded by a constant — it does not grow with n the way a naive "n steps, so O(n) total work" estimate might suggest. This directly underlies later results in the book (e.g. geometric-series arguments in divide-and-conquer analysis). (A) is false — it's highly relevant, just in the opposite direction from naive expectation. (C) and (D) are fabricated overgeneralizations/restrictions.

**V4. C.** The repeated pattern across two structurally different problems (TSP tour construction and interval scheduling) — where in each case *two different* "obviously sensible" greedy rules both fail, while a third, specifically-justified rule succeeds — is the chapter's actual thesis: there is no free pass for a greedy rule based on it merely sounding reasonable. Correctness has to be established per-rule and per-problem, either via an explicit argument (as with `OptimalScheduling`) or ruled out via a concrete counter-example (as with all four wrong heuristics). (A) overstates the lesson (the book explicitly shows one greedy rule, `OptimalScheduling`, *does* work, with proof). (B) and (D) are fabricated patterns not supported by the chapter's actual content.
