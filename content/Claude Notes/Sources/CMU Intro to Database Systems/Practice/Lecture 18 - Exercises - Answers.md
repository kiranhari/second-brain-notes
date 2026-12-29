# Lecture 18 — Exercises — Answers

Related note: [[Lecture 18 - Transactions with Two-Phase Locking]] · Questions: [[Lecture 18 - Exercises]]

### 1. X-lock A, unlock A, X-lock B, unlock B — valid under which protocol?

Under **basic 2PL**, this is technically valid: T1 is in its growing phase while acquiring the X-lock on A, enters its shrinking phase the instant it unlocks A, and the subsequent X-lock on B would actually be **invalid** — once you release any lock, 2PL's rule forbids acquiring any new lock afterward. So as written, this schedule actually **violates** basic 2PL too (acquiring the lock on B after having already released the lock on A breaks the "no new locks in the shrinking phase" rule). The only way to make this valid under basic 2PL is to acquire both locks (A and B) up front during the growing phase, do all the reads/writes, and only then start releasing — e.g. `X-lock(A); X-lock(B); read(A); write(A); read(B); write(B); unlock(A); unlock(B); commit`.

Under **strong strict 2PL**, the requirement is even simpler and stricter: *all* locks (acquired at any point during growing) are held until commit, with no early unlocks permitted at all. So the correct strong-strict version is: acquire both locks whenever needed during growing, do all work, and release everything atomically as part of `commit` — there's no `unlock(A)` or `unlock(B)` call visible at all in the transaction's own code; it happens automatically.

The key conceptual difference: basic 2PL *permits* early release but requires that no new acquisitions happen afterward; strong strict 2PL doesn't let you release early at all, trading away the (purely theoretical) flexibility basic 2PL has in exchange for eliminating cascading aborts entirely.

### 2. Three-way deadlock with T1/T2/T3 on A/B/C

One valid construction: T1 holds A, wants B. T2 holds B, wants C. T3 holds C, wants A.

```
T1: lock(A) [granted] ... lock(B) [denied, held by T2]
T2: lock(B) [granted] ... lock(C) [denied, held by T3]
T3: lock(C) [granted] ... lock(A) [denied, held by T1]
```

Waits-for graph: T1 → T2 → T3 → T1 (a 3-cycle). No pair of these transactions alone forms a cycle (T1 and T2 don't directly wait on each other — T1 waits on T2, but T2 doesn't wait on T1), which is exactly why the lecture's "cheap 2-transaction check first, then the expensive general cycle detector" optimization matters: a system that only checked for 2-transaction cycles would never find this deadlock and would need to fall back to full graph traversal (e.g., DFS/Tarjan's).

### 3. Full-table read-then-update at 2-billion-row scale

The transaction should take a **Shared + Intention Exclusive (SIX)** lock at the table level: the "S" part covers the full read-only validation scan implicitly (every row is read-locked without needing 2 billion individual S locks), and the "IX" part signals that somewhere below, some rows will additionally be taken in exclusive mode. Then, for each specific row it actually updates, it takes an explicit tuple-level **X** lock on just that row (not all 2 billion). This mirrors the lecture's worked example of T1 scanning all tuples in R and updating exactly one of them (§6 of the note).

Acquiring 2 billion individual tuple locks up front would be the wrong design because each lock acquisition requires a round-trip to the centralized lock manager (a hash-table lookup/insert protected by its own latches) — for a transaction updating a meaningful fraction of a huge table, the cumulative cost of *acquiring the locks* would dwarf the cost of actually doing the updates, which is exactly the scalability problem the lecture raises as the motivation for lock granularity/hierarchy in the first place.

### 4. No explicit `UNLOCK` in SQL → forces strong strict 2PL

SQL's execution model never exposes a literal "unlock this object now" command to the application — locking and unlocking are implicit side effects of running a declarative query, fully managed by the engine. Since the database itself doesn't know, mid-transaction, whether the application intends to do more work on an object it just finished reading or writing, it has no safe moment to release a lock early without risking exactly the problems basic/textbook 2PL's permissive shrinking phase would allow (an object being released, then re-requested, or another transaction reading a not-yet-committed value and triggering a cascading abort). The only moment the engine unambiguously knows "this transaction is really done with everything it touched" is at `COMMIT` (or `ABORT`) — so in practice, every engine defers *all* lock releases to that single moment, which is precisely strong strict 2PL's definition. In other words, the absence of a manual unlock primitive doesn't just make strict 2PL convenient — it makes basic 2PL's early-release option simply inexpressible in standard SQL, so strong strict 2PL becomes the only variant that's actually implementable in a standards-compliant SQL engine.

### 5. `FOR UPDATE SKIP LOCKED` on a job queue

When worker A runs `SELECT ... FOR UPDATE SKIP LOCKED LIMIT 1`, the engine immediately requests an **exclusive** lock (because of `FOR UPDATE`, not a shared lock that would later need upgrading) on the first row matching the query's predicate. If worker B concurrently runs the identical query and the engine's internal scan happens to reach a row that worker A already holds the X-lock on, `SKIP LOCKED` tells the engine to treat that row as if it doesn't exist for this query — instead of blocking (waiting in the lock manager's queue for worker A to release it), it simply moves on to the next candidate row. This solves (a) because neither worker ever actually calls `try_lock` and blocks on a row the other holds — the `SKIP LOCKED` hint causes the engine to never even attempt a blocking request against an already-held row; it solves (b) because the row worker A successfully locked is, by definition, no longer visible to worker B's `SKIP LOCKED` scan, so two workers can never both come away holding the X-lock on (and therefore "claiming") the same row — the lock manager's basic incompatibility rule (X conflicts with everything) still does the real work of exclusivity; `SKIP LOCKED` just changes what happens when that incompatibility is encountered (skip, don't wait).

### 6. Long-lived analytics transaction under Wait-Die vs. Wound-Wait

Under **Wait-Die** ("old waits for young"), T_old, being older than the newer OLTP transactions, is *allowed to wait* whenever it requests a lock held by one of them — it never gets forced to abort itself. This sounds good for T_old in isolation, but it's actually bad for the overall workload: T_old can end up blocking behind a whole sequence of short OLTP transactions one after another, since each time it finishes waiting for one, it may immediately need to wait for the next one that grabbed the object in the meantime — potentially extending T_old's runtime substantially and tying up whatever locks T_old itself already holds for all of that extra time, which in turn can indirectly stall the newer transactions that need *those* objects.

Under **Wound-Wait** ("young waits for old"), the outcome flips: T_old, being older, is allowed to *preempt (wound)* any younger transaction holding a lock it wants, immediately forcing that younger transaction to abort and release the lock. This is much better for T_old's own completion time (it essentially always wins conflicts against newer transactions) but is worse for the newer OLTP transactions, which can suffer a stream of forced aborts/restarts every time they collide with the slow-moving analytics transaction's locks. So switching schemes doesn't eliminate the tension — it just decides *which side* absorbs the cost of the conflict, which is exactly why the lecture notes that real systems expose this as a tunable, workload-dependent choice rather than picking one scheme as universally correct.
