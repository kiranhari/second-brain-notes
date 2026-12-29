# Lecture 17 — Quiz — Answers

Related note: [[Lecture 17 - Concurrency Control Theory]] · Questions: [[Lecture 17 - Quiz]]

## Medium

**M1. Answer: A** — Atomicity means all of a transaction's operations happen or none do (§4). (B) is durability; (C) is isolation; (D) is consistency.

**M2. Answer: B** — Isolation lets a transaction be written as if it's the only one running, which is a far simpler programming model than reasoning about concurrent interference (§7). (A), (C), (D) are unrelated or false claims.

**M3. Answer: A** — Pessimistic prevents conflicting operations proactively; optimistic allows them freely and resolves/cleans up at commit time (§7). (B), (C), (D) misstate the distinction.

**M4. Answer: B** — The pointer/page-directory flip to the new committed version is the one operation shadow paging needs to be atomic; everything before it operates on private copies (§3). (A), (C), (D) are not the described atomic step.

**M5. Answer: B** — A conflict requires different transactions, the same object, and at least one write — read-read pairs never conflict (§9). (A), (C), (D) misstate the definition.

**M6. Answer: A** — "Write-ahead" specifically means the log record for a change reaches disk before the modified page itself is flushed — this ordering is what makes recovery correct (§5). (B), (C), (D) are not what the term refers to.

## Hard

**H1. Answer: B** — This is a dirty read, produced by a write-read conflict: T2 reads T1's uncommitted write, and T1 later aborts, leaving T2 having read a value that officially never existed (§9). (A), (C), (D) describe different anomalies.

**H2. Answer: B** — The database is free to reorder transactions (e.g., for better scheduling/parallelism) as long as the resulting state matches some valid serial execution — arrival order doesn't have to be preserved (§8). (A), (C), (D) are false or irrelevant.

**H3. Answer: B** — An edge Ti→Tj is drawn exactly when a conflicting operation in Ti occurs earlier in the schedule than a conflicting operation in Tj (§10). (A), (C), (D) misdescribe the edge-drawing rule.

**H4. Answer: B** — A cycle is a direct logical contradiction: it would require Ti to precede Tj and Tj to precede Ti simultaneously in any serial ordering, which no linear order can satisfy (§10 and the first-principles breakdown). (A), (C), (D) are false.

**H5. Answer: B** — Implementing view serializability requires knowing what the application actually intends with its data — via static code analysis (impractical in general) or asking a human (unreliable and doesn't scale) — so no real system automates it (§11). (A), (C), (D) are false or unsupported.

**H6. Answer: A** — A lost update is one transaction's committed (or about-to-commit) write being silently clobbered by another transaction's write to the same object, typically via a blind write; a dirty read is specifically about reading *uncommitted* data from another transaction (§9). (B), (C), (D) misstate the distinction.

## Very Hard

**VH1. Answer: B** — T1→T2→T3→T1 is a 3-cycle (a direct contradiction, so not conflict serializable); edges T1→T2 and T1→T3 alone form an acyclic graph (a DAG with T1 as the sole source), so that schedule is conflict serializable, with T1 ordered before both T2 and T3 (§10 and the first-principles breakdown's DAG/topological-sort argument). (A), (C), (D) are false.

**VH2. Answer: B** — The literal conflict pattern (reads/writes on A and B) is unchanged, but the modified T2's correctness no longer depends on the exact numeric values it observes mid-transfer, since a simple transfer never drives either balance negative — so the application-level answer is right regardless of timing, even though the mechanical conflict is still technically present (§11). (A), (C), (D) are false.

**VH3. Answer: B** — Pessimistic locking blocks a conflicting operation before it can execute at all; "pretend mode" execution lets the transaction run speculatively and only discovers a conflict when it tries to replay/commit, aborting and retrying on mismatch — a genuinely later discovery point in the transaction's lifecycle (§12). (A), (C), (D) are false.

**VH4. Answer: B** — Conflict serializability is sound (it never approves a schedule that's actually broken) but not complete (it correctly rejects some schedules that the application's real semantics would consider perfectly fine, specifically the view-serializable-but-not-conflict-serializable gap) (§11-§12 and the first-principles breakdown's closing boundary). (A), (C), (D) are false.

**VH5. Answer: B** — Eventual consistency gives up the guarantee that a write, once committed on one replica, is immediately visible everywhere — it allows a window where a read against a different replica returns a stale value. The 2010s NoSQL movement accepted this because it avoided the latency/coordination cost of synchronizing every replica on every write, prioritizing availability and low latency at scale over the single-node-style consistency guarantee the lecture defines (§6, §12). (A), (C), (D) are false.
