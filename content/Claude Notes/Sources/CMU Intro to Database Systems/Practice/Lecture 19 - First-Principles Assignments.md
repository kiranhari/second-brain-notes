# Lecture 19 — First-Principles Assignments

Related note: [[Lecture 19 - Timestamp Ordering Concurrency Control]] (see "First-principles breakdown") · Answers: [[Lecture 19 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — OCC's private workspace is load-bearing, not incidental
**Claim**: "OCC can only check for conflicts *after* work is done because it keeps every read and write fully private, in a per-transaction workspace, until validation passes."

### Assignment 2 — Deferred timestamp assignment buys parallelism
**Claim**: "Assigning a transaction's timestamp at validation time, rather than at transaction start, lets the system achieve schedules that basic T/O (which assigns timestamps at start) cannot."

### Assignment 3 — Backward validation dominates for engineering, not performance, reasons
**Claim**: "Backward validation became the industry-standard OCC implementation not because it is theoretically faster than forward validation, but because it requires no interference with other transactions' live, in-progress state."

### Assignment 4 — The phantom-read problem is orthogonal to optimistic vs. pessimistic
**Claim**: "Phantom reads break both 2PL and OCC for the identical structural reason — you cannot lock or validate against an object that does not yet exist — so the fix had to be a new primitive bolted onto both protocols, not a tweak to either one's core idea."

### Assignment 5 — Isolation levels are deliberate omissions of work, not separate protocols
**Claim**: "Under a 2PL-style implementation, every isolation level below serializable can be built by simply omitting some of strict 2PL's locking work — not by swapping in a fundamentally different mechanism."
