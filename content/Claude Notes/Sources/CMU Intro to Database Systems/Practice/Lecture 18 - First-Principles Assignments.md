# Lecture 18 — First-Principles Assignments

Related note: [[Lecture 18 - Transactions with Two-Phase Locking]] · Answers: [[Lecture 18 - First-Principles Assignments - Answers]]

For each assignment below, follow the five-step shape: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what breaks if that assumption is false, (3) identify the more basic ground truths the claim actually rests on, (4) rebuild the argument in your own words without the source's terminology, (5) find one realistic boundary condition where the claim stops holding or backfires.

1. **Claim**: "Two-phase locking guarantees conflict-serializable schedules."

2. **Claim**: "Strong strict two-phase locking eliminates cascading aborts."

3. **Claim**: "Deadlock prevention schemes (Wait-Die / Wound-Wait) guarantee that no deadlock can ever form."

4. **Claim**: "Intention locks let a transaction avoid acquiring a huge number of fine-grained locks without sacrificing correctness."

5. **Claim** (Firebolt guest talk, tangential but testable the same way): "Restricting cardinality estimation to join ordering only, while avoiding it everywhere else in the plan, makes a query optimizer's behavior more predictable."
