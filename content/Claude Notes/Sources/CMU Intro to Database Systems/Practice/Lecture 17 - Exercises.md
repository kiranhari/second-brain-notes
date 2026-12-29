# Lecture 17 — Exercises

Related note: [[Lecture 17 - Concurrency Control Theory]] · Answers: [[Lecture 17 - Exercises - Answers]]

1. Walk through the bank-transfer example (§2): two roommates sharing one account both submit the identical "check balance, then transfer $25" transaction at the same instant, starting from a $100 balance. Trace a concrete bad interleaving step by step that produces an incorrect final balance, and state what the correct final balance should have been.

2. Explain, in your own words, why shadow paging (§3) guarantees atomicity with only one genuinely atomic operation (the pointer/page-directory flip), but cannot support more than one concurrently-writing transaction. Would adding more worker threads to the shadow-paging system fix that limitation? Why or why not?

3. A transaction reads account A ($10), then the same transaction reads account A again later and gets $19. Classify this as one of the three §9 anomalies, name which conflicting operation type (read-write, write-read, or write-write) produced it, and explain why this could never happen if the schedule were truly serial.

4. Build the precedence graph by hand for this schedule: T1: R(A), W(A); T2: R(A), W(B); T3: R(B), W(A). (Work out every conflicting pair first, then draw the edges.) State whether it is conflict serializable, and if so, give the equivalent serial order.

5. The lecture's view-serializability example (§11) shows a cycle between T1 (transfers $10 from A to B) and T2 (originally: `sum = A + B`) that disappears once T2's goal changes to counting non-negative-balance accounts instead. Explain precisely *why* changing T2's goal removes the conflict's practical significance, even though the literal read/write operations on A and B are unchanged.

6. Explain why "no system actually implements view serializability" (§11) even though it is formally a broader, more permissive notion of correctness than conflict serializability. What two concrete things would a system need to do to support it, and why does the lecture call each one impractical?

7. The lecture names two real-world techniques — deterministic/"pretend mode" execution and escrow transactions — that let an application get more parallelism than plain conflict-serializability enforcement would otherwise allow (§12). Pick one and explain, using the Taylor Swift ticket-sale example, exactly what correctness guarantee it is trading away to get that extra parallelism.
