# Lecture 11 — First-Principles Assignments

Related note: [[Lecture 11 - Sorting and Aggregation Algorithms]] (see "First-principles breakdown") · Answers: [[Lecture 11 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Pass count is bounded by buffer budget
**Claim**: "The number of passes external merge sort needs is fundamentally determined by how much buffer memory (B) you have, not by any property of the data being sorted."

### Assignment 2 — The "never revisit" invariant
**Claim**: "A merge pass in external sort only ever needs one page in memory per input run, no matter how large that run is, because the run is already internally sorted."

### Assignment 3 — Hashing's default advantage
**Claim**: "Hashing-based aggregation is better than sorting-based aggregation on modern hardware, except when a sort is already mandatory elsewhere in the query plan."

### Assignment 4 — Partition isolation in external hashing
**Claim**: "Once phase 1 of external hashing aggregation finishes, each partition can be processed completely independently, with no risk of needing data from another partition."

### Assignment 5 — Single-node sufficiency (MotherDuck)
**Claim**: "Because most real analytical queries touch far less data than is actually stored, a sufficiently powerful single machine can replace a distributed cluster for most workloads."
