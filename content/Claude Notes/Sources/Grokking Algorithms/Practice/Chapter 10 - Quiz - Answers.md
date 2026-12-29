---
title: "Chapter 10 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 10 — Quiz — Answers

Answer key and explanations for [[Chapter 10 - Quiz]].

## Medium

**M1. B — It picks the locally optimal choice and hopes that leads to a globally optimal solution.**
This is the chapter's own definition: "at each step, you pick the locally optimal solution, and in the end, you're left with the globally optimal solution [sometimes]." A describes brute force, not greedy. C and D are not supported by the text.

**M2. C — The class that ends the soonest.**
The chapter's step 1: "Pick the class that ends the soonest. This is the first class you'll hold in this classroom." A, B, and D are not the stated rule.

**M3. B — It used up all the remaining capacity, leaving no room for the laptop and guitar, which together were worth more.**
The book's own numbers: the stereo alone yields $3,000 and fills the knapsack; the laptop + guitar together would have yielded $3,500 using the same capacity. A is false (it does fit, that's the problem). C and D are not in the text.

**M4. B — Every possible subset of the n stations, numbering 2ⁿ total.**
The chapter states this directly: "List every possible subset of stations. This is called the power set. There are 2n possible subsets." A, C, and D misdescribe the power set.

**M5. B — How fast they are, and how close they come to the optimal solution.**
Stated directly: "Approximation algorithms are judged by: How fast they are; How close they are to the optimal solution." A, C, and D are not the book's stated criteria.

## Hard

**H1. B — Because it repeatedly scans all stations (an O(n) loop) across at most roughly n rounds, rather than enumerating every possible subset.**
The greedy algorithm never enumerates subsets at all — it does a bounded number of passes (at most one per station ultimately chosen, each pass scanning all n stations), giving O(n²) rather than the brute-force O(2ⁿ) that genuinely does enumerate every subset. A, C, and D misstate or contradict this.

**H2. B — The chapter explicitly states that classroom scheduling's greedy algorithm does find the actual globally optimal solution, unlike knapsack — the two problems have different structures.**
The chapter is explicit: "this simple algorithm finds the optimal solution to this scheduling problem!" — directly followed a page later by the knapsack example where it explicitly "doesn't work." The two problems are different precisely because the knapsack counter-example is a genuine failure case, while scheduling is not. A, C, and D are false.

**H3. B — The set intersection: states that are both still needed and covered by this particular station.**
The book's own explanation: "covered is a set of states that were in both states_needed and states_for_station. So covered is the set of uncovered states that this station covers!" A describes union, not intersection. C and D misdescribe the computed value.

**H4. B — Because it belongs to a formally defined class of problems where, informally, every problem in NP can be reduced to it — making it at least as hard as the hardest problems with that verifiability property, as detailed in Appendix B.**
The chapter names set-covering as NP-hard and defers full explanation to Appendix B, which defines NP-hard precisely this way (any NP problem can be reduced to it). A, C, and D are not accurate characterizations of what NP-hard means.

**H5. B — Whether an early greedy pick could end up blocking a better combination of other choices discovered later, the same risk demonstrated by the stereo/laptop/guitar example.**
Both exercises (truck packing for space, sightseeing for point totals under a time budget) share knapsack's structural shape — maximizing a quantity under a capacity constraint — so the same risk the chapter demonstrates with the stereo example applies directly. A, C, and D are not supported by the chapter's framing.

## Very Hard

**V1. B — It suggests the greedy algorithm may actually be provably exact, similar to why picking the earliest-ending class first never loses access to any schedule a different first pick could have reached.**
This property (an exchange argument) is exactly what makes classroom scheduling's greedy rule provably optimal rather than merely approximate — the earliest-ending class leaves the largest possible remaining window, so no alternative first pick could ever lead to strictly more classes scheduled. A, C, and D misapply or contradict this reasoning.

**V2. B — Because more than one minimum-size cover can exist for the same instance — greedy finding "a" good answer doesn't mean it's the unique one, nor does it tell you on its own whether a strictly smaller cover might exist elsewhere.**
The book notes this directly: "Instead of stations 1, 2, 3, and 5, you could have chosen stations 2, 3, 4, and 5" — both are valid 4-station covers. A, C, and D are not supported — there's no bug, no re-run requirement, and naming order plays no role in correctness.

**V3. B — Greedy set-covering's cover size is never more than roughly ln(n) (precisely, the n-th harmonic number) times the true optimal cover size in the worst case.**
This is the well-established Chvátal (1979) harmonic-number approximation bound (H(n) ≈ ln n + 0.577), which the book's own text never states numerically but which is the actual, formally proven worst-case guarantee behind its "comes pretty close" claim. A, C, and D misstate the known result — the bound is neither zero, unbounded, nor a fixed factor of 2.

**V4. B — NP.**
This is the chapter's (and Appendix B's) definition of NP: problems that can be verified quickly (in polynomial time) once a proposed solution is given, regardless of how hard they are to solve from scratch. A (P) additionally requires being quick to *solve*, which this description explicitly excludes. C and D are not relevant category labels here.

**V5. B — Classroom scheduling: greedy is exact; knapsack: greedy is a known approximation; set-covering: greedy is effectively the only practical option given its NP-hardness.**
This is precisely the three-way spectrum the chapter's own three examples walk through in order, each demonstrating a genuinely different relationship between the greedy strategy and true optimality. A, C, and D flatten or reverse this distinction, which the chapter's text explicitly does not support.
