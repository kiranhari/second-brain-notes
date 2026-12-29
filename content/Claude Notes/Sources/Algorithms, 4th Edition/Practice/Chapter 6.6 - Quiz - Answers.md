---
title: "Chapter 6.6 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 6.6 — Quiz — Answers
Questions: [[Chapter 6.6 - Quiz]]

## Medium
**M1. B.** "N" stands for nondeterminism, the theoretical machine model that can "guess" correctly at each choice point — a common but incorrect belief is that it stands for "not polynomial." (A), (C), (D) are all incorrect expansions of the acronym.

**M2. B.** The book's precise definition of a search problem requires only that proposed solutions be certifiable correct in polynomial time — nothing about how hard finding one is. (A), (C), (D) all misstate or invent unrelated requirements.

**M3. A.** P is specifically the set of search problems solvable (not just verifiable) in worst-case polynomial time. (B) describes NP, not P. (C) conflates two distinct classes. (D) misapplies nondeterminism, which characterizes NP's definition, not P's.

## Hard
**H1. B.** Solving a problem is strictly at least as hard as verifying a proposed solution to it — if you can produce the answer yourself in polynomial time, you can certainly check someone else's proposed answer in polynomial time (e.g., by comparing it to the one you'd compute) — so P ⊆ NP follows immediately from the definitions. (A) is false; this containment is an established, uncontroversial fact (unlike P = NP, which is open). (C)/(D) misstate the relationship entirely.

**H2. B.** Cook-Levin is the foundational, non-reduction-based proof of NP-completeness — essential because reduction alone can never establish the very first NP-complete problem (there would be nothing to reduce from). (A) overstates its implications — it says nothing about whether P = NP. (C) misattributes an unrelated claim. (D) is the opposite of what's proven; boolean satisfiability being NP-complete gives no evidence it's solvable efficiently.

**H3. B.** The core distinction is about what counts as an efficiently-checkable proposed "solution" — a specific candidate path is easy to verify as Hamiltonian, but a claimed optimal path *length* can't be efficiently verified as truly maximal without essentially re-solving the whole optimization problem. (A) denies a distinction the book explicitly draws. (C) reverses the actual difficulty comparison. (D) is false — optimization problems are not automatically in P.

## Very Hard
**V1. B.** By the very definition of NP-complete (every NP problem poly-time reduces to it), an efficient algorithm for one NP-complete problem can be composed with each such reduction to produce an efficient algorithm for every problem in NP — directly establishing P = NP. (A) contradicts the definition of NP-completeness. (C) understates the sweeping consequence NP-completeness specifically guarantees. (D) is an unrelated, unsupported claim.

**V2. B.** A failed search, however extensive and however many brilliant researchers participated, is inductive evidence (it makes a hypothesis more *credible*) but not deductive proof (it doesn't rule out every conceivable algorithm, including ones no one has yet imagined) — proving P ≠ NP would require a fundamentally different kind of argument establishing a true lower bound over all possible algorithms, which remains an open, unsolved problem. (A) misstates the book's own explicit position. (C) invents an arbitrary, unsupported cutoff. (D) is factually false — this is one of the most intensely studied open problems in the field, with enormous effort behind the search.
