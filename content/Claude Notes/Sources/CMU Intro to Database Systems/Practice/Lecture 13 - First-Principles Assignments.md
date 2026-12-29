# Lecture 13 — First-Principles Assignments

Related note: [[Lecture 13 - Query Execution Part 1]] (see "First-principles breakdown") · Answers: [[Lecture 13 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Per-call overhead as the unifying cost
**Claim**: "The iterator model's per-tuple function-call overhead is what motivates vectorization — not any difference in what each model computes, but purely how many times inter-operator overhead gets paid."

### Assignment 2 — Why OLTP and OLAP choose differently
**Claim**: "The iterator model is the right default for OLTP and the wrong default for OLAP, purely because of how many tuples a typical query in each workload actually touches."

### Assignment 3 — Pull vs. push as an independent axis
**Claim**: "Processing model (how much data moves) and processing direction (who schedules execution) are independent design choices, not a single bundled decision."

### Assignment 4 — Zone maps as a one-directional filter
**Claim**: "A zone map can only prove a block does *not* match a predicate — it can never prove a block *does* match, which is why it skips reads but never replaces reading the data you actually need."

### Assignment 5 — Architecture beats compilation
**Claim**: "A storage-layout and processing-model mismatch (row-store + iterator model, applied to a scan-heavy OLAP-shaped query) cannot be fully closed by adding compilation on top — compiling the wrong architecture still leaves a smaller, structurally lower ceiling than fixing the architecture itself."
