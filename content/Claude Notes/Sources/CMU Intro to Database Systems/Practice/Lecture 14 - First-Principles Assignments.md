# Lecture 14 — First-Principles Assignments

Related note: [[Lecture 14 - Parallel Query Engine Architectures]] (see "First-principles breakdown") · Answers: [[Lecture 14 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — More workers, more speed
**Claim**: "Adding more parallel workers to a query always makes it finish proportionally faster."

### Assignment 2 — The DBMS should schedule itself
**Claim**: "A database management system makes better scheduling decisions about its own workers than the operating system does."

### Assignment 3 — Exchange operators as a pure implementation construct
**Claim**: "Because the exchange operator has no relational-algebra counterpart, it can be designed however the implementation finds convenient, with no correctness constraint from the logical query."

### Assignment 4 — The RAID durability/performance/capacity triangle
**Claim**: "You cannot improve durability, performance, and storage capacity all at once with a fixed amount of storage hardware — you must trade at least one off against the others."

### Assignment 5 — Hardware shifts, not new ideas, drive database architecture change
**Claim** (from the SpiralDB talk): "There are no new ideas under the sun in databases — only the underlying hardware changes, and that pushes the field toward different designs."
