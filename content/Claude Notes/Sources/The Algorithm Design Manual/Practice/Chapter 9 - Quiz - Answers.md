---
title: "Chapter 9 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 9 — Quiz — Answers
Questions: [[Chapter 9 - Quiz]]

## Medium

**M1. B.** A reduction proves hardness only when it translates *every* instance of the already-known-hard source problem into an instance of the target problem, in polynomial time, with the answer preserved exactly — this is the formal definition the chapter builds the entire reduction-tree argument on. (A) inverts the requirement (reductions must be efficient, not slow). (C) confuses NP membership with hardness. (D) is false — the translation must work for *every* instance, not a convenient subset.

**M2. B.** The algorithm's own selected edges form a matching (vertex-disjoint by construction, since picking `(u,v)` deletes every other edge touching `u` or `v`), so any valid cover needs at least one vertex per matched edge, giving `optimal ≥ #matched edges`, while the algorithm's cover is exactly `2×` that count — hence `≤2×` optimal. (A) describes a different (and worse-performing) heuristic the chapter explicitly contrasts this one against. (C) and (D) are fabricated and irrelevant to the proof.

## Hard

**H1. B.** The chaining construction (Section 9.4.1) pads long clauses by introducing new variables and new 3-literal sub-clauses that only become simultaneously satisfiable if some original literal is true, freeing slack along the chain. A 2-literal clause has no room to insert this chain structure (the construction needs at least 3 literals' worth of "slots" to work), which is exactly why 2-SAT needs a completely different approach (a linear-time DFS algorithm, per Section 14.10) rather than reducing from 3-SAT. (A) is false — 2-SAT instances can certainly be satisfiable. (C) and (D) are fabricated.

**H2. A.** Each clause gadget is a triangle (3 mutually connected vertices), and covering all 3 edges of a triangle with fewer than 2 of its own vertices is structurally impossible (any single vertex only touches 2 of the triangle's 3 edges, leaving one uncovered) — so at least 2 vertices per triangle are mandatory, and the proof shows exactly 2 per triangle (plus `n` from the variable gadgets) suffices iff the formula is satisfiable. (B), (C), (D) are fabricated or irrelevant constraints not part of the actual proof.

## Very Hard

**V1. B.** Cook's theorem establishes that every problem in NP reduces to satisfiability; because reductions compose transitively (if A reduces to B and B reduces to C, then A reduces to C), a polynomial-time algorithm for *any* NP-complete problem — not just satisfiability itself — can be composed with the reduction chain connecting it to every other NP problem, yielding a polynomial-time algorithm for literally everything in NP. This is precisely the "one domino falling knocks them all down" image the chapter uses. (A) is a non-explanation (similarity of definitions proves nothing). (C) mischaracterizes the actual logical mechanism (transitive reduction, not tautological identity). (D) is explicitly contradicted by the book's own text, which states any single NP-complete problem suffices, not just SAT.

**V2. B.** Both war stories succeed specifically by inventing brand-new structural elements (new Boolean-logic-evaluation variables in 9.7; a new central "split" vertex and universal sink vertex in 9.8) that exist in neither the source nor target problem's native definition, purely to serve as a translation bridge between genuinely mismatched vocabularies (logical clauses vs. equivalence-of-programs; undirected edges vs. directed single-path constraints). This is qualitatively different from Section 9.3's elementary reductions (vertex cover ↔ independent set, independent set ↔ clique), which only relabel or complement *existing* graph elements with no new gadget machinery — explaining why Section 9.6 frames hardness-proving as a learnable "art" requiring creative gadget design, not just mechanical relabeling. (A), (C), (D) all miss or dismiss this actual structural distinction.
