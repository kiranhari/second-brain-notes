---
title: "Lecture 13 - Quiz - Answers"
tags: [quiz, answers, database-systems, query-optimization, course-notes]
---

# Lecture 13 — Quiz — Answers

For [[Lecture 13 - Query Optimizer Implementation 1]]. Questions: [[Lecture 13 - Quiz]].

## Medium

**M1. B.** The lecture explicitly states the full problem of finding the optimal query plan is NP-complete (join ordering alone is NP-hard) — this is why "optimizer" is described as an aspirational, not literal, name. (A) is wrong — it's not polynomial-time solvable in general. (C) is wrong — NP-complete problems are decidable, just not efficiently solvable at scale. (D) is wrong — the cost grows combinatorially, not linearly, with table count.

**M2. B.** The logical plan specifies *what* (scan, join) without an algorithm; the physical plan commits to a specific algorithm and depends on real data properties like sort order and compression. (A) reverses the definitions. (C) is false — both can be internal representations, not SQL vs. algebra text. (D) is wrong — the lecture is explicit that the distinction matters and that some systems conflate them, implying most don't.

**M3. B.** The lecture states a heuristic-based, if/else pattern-matching optimizer with no cost model is "probably what most almost everyone builds first" for a brand-new system. (A) and (D) describe far more sophisticated approaches built up over the system's maturity. (C) is explicitly described as rarely used at all.

**M4. B.** Oracle's early optimizer picked join order based on SQL-string table order (not true cost-based search), and Pavlo explicitly calls the "semantic optimizer" label "good marketing" rather than an accurate technical description. (A) is the opposite of what's described. (C) is false — System R was IBM's, built independently and using genuine cost-based search, unlike Oracle's early approach. (D) is not mentioned anywhere in the lecture.

**M5. B.** The lecture states Ingres's first version (c. 1973-75) "actually couldn't do joints" (joins) at all. (A) is too strong — it could still run single-table point lookups. (C) and (D) are not claims made in the lecture.

**M6. B.** Predicate pushdown moves filters as far down the tree as possible (ideally right above the relevant table access) so rows are discarded before unnecessary join processing. (A) is the opposite — pushdown moves filtering *earlier*, not later. (C) and (D) misdescribe the transformation entirely.

**M7. B.** Optimizer generators compile a declarative pattern+transformation DSL into the actual optimizer code, replacing hand-written if/else logic — explicitly analogous to the JIT/codegen approach from earlier in the course. (A), (C), and (D) are not what optimizer generators do per the lecture.

## Hard

**H1. B.** System R independently picks the best access method for each table *before* enumerating join orderings — the two decisions are made in sequence, not jointly. (A) reverses the actual order. (C) is explicitly contradicted — the lecture frames these as sequential, not simultaneous. (D) is false; access methods are explicitly chosen during planning.

**H2. B.** Because access methods are fixed before join order is explored, the search can miss cases where a different access method (e.g. enabling a nested-loop join via an index) would have been better for a *different* join order than assumed — a disconnect the lecture says stratified and unified search both fix. (A), (C), and (D) are not claims made in the lecture; in particular, the plan is still correct (A), and the issue is a missed-optimization risk, not an exponential blowup (C) or an index-usage prohibition (D).

**H3. B.** System R tracks the cheapest plan overall and, separately, the cheapest plan already satisfying the needed property, then compares the costs of (cheapest-overall + explicit added operator, e.g. a Sort) against the separately-tracked property-satisfying plan, keeping whichever is cheaper. (A) and (D) are explicitly false — the lecture frames this as a real (if belated) fix, not a failure to handle the case. (C) misdescribes the mechanism — it's a comparison at the end, not a full re-run from scratch.

**H4. B.** Microsoft's approach counts transformations actually applied and stops at a calibrated threshold, which is hardware-independent because it doesn't depend on wall-clock speed. (A) describes a different (also real, but not Microsoft's distinctive) strategy explicitly contrasted with this one in the lecture. (C) and (D) are not described anywhere in the lecture.

**H5. A.** Stratified search = heuristic transformations first, then a separate cost-based search; unified search = everything folded into one cost-based stage. (B), (C), and (D) are fabricated distinctions not made in the lecture — the real axis Pavlo cares about is top-down vs. bottom-up, and workload type/cluster requirements are never tied to this terminology.

**H6. B.** Pavlo explicitly says the original Cascades paper "is actually not that great," is effectively unimplementable as written, and that the first ~30 pages of a 1998 Portland State master's thesis explain Cascades far more usably. (A), (C), and (D) are not claims made in the lecture.

## Very Hard

**V1. B.** Top-down search can use a placeholder (multi-expression) to represent an unexpanded sub-tree while still reasoning using constraints visible from above it (e.g. a required sort order); bottom-up search has no "above" yet at the point lower levels are being decided, so it must fully materialize from the leaves upward before any higher-level reasoning is even possible — this is exactly why System R's bottom-up search structurally cannot natively represent physical-property requirements during the search itself (Section 11), while Cascades's top-down design can reason about them via placeholders. (A) misattributes the comparison to memory usage rather than structural capability. (C) and (D) are false — the lecture is explicit that multi-expressions are a genuinely new mechanism distinct from System R's access-path selection, and System R has no equivalent placeholder concept.

**V2. B.** The lecture describes the iterator model and exchange operator as foundational/widely adopted ("legendary"), while Volcano's own top-down optimizer generator saw little real adoption — Calcite claims a Volcano lineage but Pavlo treats this as uncertain ("I may be wrong"). (A), (C), and (D) all misrepresent the lecture's actual, asymmetric characterization of Volcano's two contributions.

**V3. B.** Because relational algebra's equivalence rules (here, the left-deep/right-deep rotation) are typically reversible, two mutually-inverse rules with no record-keeping risk flipping the plan back and forth indefinitely — exactly the scenario the lecture's class discussion raises and the memo table is introduced specifically to prevent (Section 20). (A) and (C) are false — nothing about the rules "canceling out" or "auto-detecting" redundancy happens without an explicit tracking mechanism. (D) is false — the lecture's own worked example includes exactly this kind of invertible rotation rule.

**V4. B.** The lecture's repeated refrain ("the lines get blurry," explicit uncertainty about Calcite, the Microsoft-Cascades-is-actually-stratified observation) implies that a system's real behavior must be verified directly (by reading code/documentation) rather than inferred from its claimed lineage or branding. (A) and (C) are the opposite of what the lecture repeatedly demonstrates through its own examples of uncertainty and blurred lines. (D) inverts the lecture's implicit position — Pavlo's uncertainty exists precisely because he hasn't recently verified the code himself, not because lineage is more reliable.

**V5. B.** Because Cascades's unified, top-down search can consider logical-to-physical implementation rules (including access-method choices) within the context of a specific, already-partially-determined join structure rather than committing to access methods independently beforehand, it can in principle explore the access-method/join-order combination jointly — directly addressing the disconnect System R's sequential (access-method-then-join-order) approach creates. (A) and (C) are fabricated constraints not stated in the lecture. (D) misdescribes Cascades's relationship to System R's algorithm, which the lecture presents as a different (top-down vs. bottom-up) approach, not a wrapper around System R's.
