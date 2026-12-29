# Lecture 17 — First-Principles Assignments

Related note: [[Lecture 17 - Concurrency Control Theory]] (see "First-principles breakdown") · Answers: [[Lecture 17 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — The precedence-graph cycle test is sound and complete for conflict serializability
**Claim**: "A schedule is conflict serializable if and only if its precedence graph has no cycle."

### Assignment 2 — Isolation is a programming-model simplification, not a performance feature
**Claim**: "Isolation exists primarily to make application programming tractable, not to make the database run faster — in fact, enforcing it can only ever cost performance relative to no isolation at all."

### Assignment 3 — Conflict serializability is strictly more conservative than view serializability
**Claim**: "Every conflict serializable schedule is view serializable, but some view serializable schedules are not conflict serializable — so conflict serializability is a strictly stricter (more conservative) correctness test."

### Assignment 4 — Write-ahead logging's correctness depends entirely on one ordering rule
**Claim**: "Write-ahead logging guarantees crash recoverability purely because of one rule: a log record must reach disk before the data page it describes does. Violating only this ordering rule, with everything else unchanged, breaks recoverability."

### Assignment 5 — Serial schedules need no correctness proof; interleaved schedules do
**Claim**: "A serial schedule is correct by definition and needs no additional proof, while an interleaved schedule's correctness is never self-evident and must always be established by comparison to some serial schedule."
