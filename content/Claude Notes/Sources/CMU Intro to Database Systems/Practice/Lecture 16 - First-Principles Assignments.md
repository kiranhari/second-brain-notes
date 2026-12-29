# Lecture 16 — First-Principles Assignments

Related note: [[Lecture 16 - Query Optimization Part 2]] (see "First-principles breakdown") · Answers: [[Lecture 16 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Bottom-up DP's optimal-substructure guarantee
**Claim**: "System R's dynamic programming can safely discard every plan except the single cheapest one per distinct joined-relation set, and still be guaranteed to find the globally optimal full plan."

### Assignment 2 — The uniformity assumption underlies every bucketed selectivity estimate
**Claim**: "Any selectivity estimate computed from a bucketed (rather than exact per-value) histogram is only as good as the uniformity assumption holding within that bucket."

### Assignment 3 — The independence assumption's failure is directional, not random
**Claim**: "When two predicates are correlated but treated as independent, multiplying their selectivities together systematically underestimates the true combined selectivity, rather than producing an error that could go either direction."

### Assignment 4 — The containment principle is a necessary fiction for join-size estimation
**Claim**: "The join-size formula `N_R × N_S / max(V(A,R), V(A,S))` only produces a meaningful number because it assumes every join-key value on the smaller/referencing side matches something on the other side — without that assumption, the formula has nothing to estimate against."

### Assignment 5 — Compounding cardinality error is multiplicative, not additive
**Claim**: "Cardinality-estimation errors across a chain of joins compound multiplicatively, so the damage from many small per-join errors grows far faster than simply adding them up would suggest."
