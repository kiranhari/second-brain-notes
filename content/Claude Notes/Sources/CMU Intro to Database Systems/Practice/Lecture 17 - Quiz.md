# Lecture 17 — Quiz

Related note: [[Lecture 17 - Concurrency Control Theory]] · Answers: [[Lecture 17 - Quiz - Answers]]

## Medium

**M1.** What does the atomicity property of ACID guarantee?
A) All of a transaction's operations happen, or none of them do
B) A transaction's changes survive any later crash
C) A transaction cannot see uncommitted writes from other transactions
D) The database remains free of integrity-constraint violations

**M2.** Why does isolation make application programming easier, according to the lecture?
A) It removes the need for a query optimizer
B) A transaction can be written as if it has sole access to the database, without reasoning about concurrent interference
C) It guarantees transactions always commit in the order they were submitted
D) It eliminates the need for logging entirely

**M3.** What is the defining difference between pessimistic and optimistic concurrency control?
A) Pessimistic prevents conflicting operations up front; optimistic allows them and checks/cleans up at commit time
B) Pessimistic is only used in single-node systems; optimistic only in distributed systems
C) Optimistic never allows transactions to abort
D) Pessimistic requires no logging at all

**M4.** In shadow paging, what is the one operation that must be atomic?
A) Copying every page in the database
B) Flipping the pointer/page-directory entry to the new version of the updated pages
C) Writing the write-ahead log record
D) Running the integrity-constraint checks

**M5.** Two operations from different transactions conflict when:
A) They are both reads on the same object
B) They touch the same object and at least one of them is a write
C) They touch different objects
D) They occur in the same transaction

**M6.** What does "write-ahead" in write-ahead logging specifically require?
A) The log record for a change must reach disk before the modified page itself is flushed
B) The application must write its own log before calling begin
C) All writes must happen before all reads in a transaction
D) The database must pre-allocate disk space before any writes occur

## Hard

**H1.** A transaction reads account A, writes a new value to A, then a second transaction reads that updated (but not yet committed) value from A. The first transaction then aborts. What anomaly is this, and which conflict type produces it?
A) Lost update; write-write conflict
B) Dirty read; write-read conflict
C) Unrepeatable read; read-write conflict
D) Phantom read; range-scan conflict

**H2.** Why is a schedule's equivalence to a serial order defined by matching *final database state*, not by matching the literal physical order of operations?
A) Because the database always executes transactions in arrival order anyway
B) Because the system is free to reorder transactions for better parallelism, as long as some valid serial order would produce the same end state
C) Because physical order is undefined in a single-node system
D) Because only read operations can ever be reordered

**H3.** In the precedence (dependency) graph algorithm, when do you draw a directed edge from Ti to Tj?
A) Whenever Ti and Tj are both running at the same time
B) Whenever an operation in Ti conflicts with, and occurs earlier in the schedule than, an operation in Tj
C) Whenever Ti commits before Tj
D) Whenever Ti and Tj touch any of the same objects, conflicting or not

**H4.** Why does a cycle in the precedence graph prove a schedule is not conflict serializable?
A) A cycle means the graph has too many nodes to process
B) A cycle is a direct logical contradiction — it would require one transaction to both precede and follow another in any serial ordering, which is impossible
C) A cycle only matters if it involves three or more transactions
D) Cycles are only disallowed by convention, not by any underlying logical necessity

**H5.** Why does the lecture say no real production system implements full view serializability, despite it being a strictly broader (more permissive) notion of correctness than conflict serializability?
A) View serializability is mathematically undefined for more than two transactions
B) Checking it requires understanding the application's actual intent — either analyzing application code or asking a human — which is impractical to automate
C) View serializability always produces worse performance than conflict serializability
D) No database vendor has ever heard of the concept

**H6.** What specifically differentiates a lost update from a dirty read?
A) A lost update involves a committed transaction's write being silently overwritten by another transaction's write; a dirty read involves reading another transaction's uncommitted write
B) They are two names for the exact same anomaly
C) A lost update can only happen with blind writes; a dirty read can only happen with reads
D) A dirty read requires three transactions; a lost update requires only two

## Very Hard

**VH1.** A schedule has transactions T1, T2, T3. Conflicts produce edges T1→T2, T2→T3, and T3→T1. What can you conclude, and what would the precedence graph look like if, instead, the only edges were T1→T2 and T1→T3?
A) Both scenarios are equivalent; serializability only depends on the number of edges, not their direction
B) The first scenario (T1→T2→T3→T1) is a 3-cycle, so the schedule is not conflict serializable; the second scenario is acyclic (both edges point out from T1, no edge closes a loop), so it is conflict serializable with T1 preceding both T2 and T3 in any valid order
C) Both scenarios necessarily represent the same schedule written two different ways
D) Neither scenario can occur with exactly three transactions

**VH2.** The lecture's view-serializability example modifies T2 from computing `sum = A + B` to counting non-negative-balance accounts, turning a non-conflict-serializable schedule into a view-serializable one. Precisely why does this change eliminate the *practical* consequence of the conflict, even though the conflicting read/write operations on A and B are literally unchanged?
A) The modified T2 no longer reads A or B at all
B) The specific intermediate values T2 observes during T1's transfer no longer change T2's answer, because a simple transfer never makes either account's balance go negative — so the application-level correctness criterion is satisfied regardless of the exact interleaving, even though the mechanical conflict pattern is identical
C) View serializability physically prevents T2 from running concurrently with T1
D) The modification removes T1's write operations entirely

**VH3.** Contrast the deterministic "pretend mode" execution approach (e.g., historically associated with Fauna) with pessimistic locking, specifically regarding *when* a conflict is discovered.
A) Both discover conflicts at the exact same point in execution
B) Pessimistic locking prevents a conflicting operation from happening at all, blocking it before it executes; "pretend mode" lets the transaction run speculatively against a private view and only discovers whether a conflict occurred when it attempts to replay/commit, aborting and retrying if the replay doesn't match
C) "Pretend mode" can only be used for read-only transactions
D) Pessimistic locking always has strictly worse performance than "pretend mode" in every workload

**VH4.** Using the nested-regions framing (serial ⊂ conflict serializable ⊂ view serializable ⊂ all schedules), explain what it means that conflict serializability is "sound but not complete" as a practical correctness test.
A) It means conflict serializability sometimes incorrectly approves a genuinely broken schedule
B) It means conflict serializability never incorrectly approves a broken schedule (sound), but it does reject some schedules that are actually fine by the application's real semantics, simply because they fall in the view-serializable-but-not-conflict-serializable gap (not complete)
C) It means conflict serializability and view serializability are mathematically identical sets
D) It means soundness and completeness are unrelated to the nested-regions diagram

**VH5.** The lecture states ACID's "consistency" is hard to motivate on a single node but clearer in a distributed context, contrasting it with eventual consistency. Explain precisely what guarantee eventual consistency gives up relative to the lecture's definition of (single-node) transactional consistency, and why the industry's 2010s NoSQL movement initially saw that tradeoff as acceptable.
A) Eventual consistency gives up durability entirely; the tradeoff was accepted because disks were unreliable in the 2010s
B) Eventual consistency gives up the guarantee that a committed write is immediately visible on every replica, allowing a window where different replicas return different (stale vs. fresh) answers to the same read; this was accepted because it avoided expensive cross-replica coordination on every write, trading correctness guarantees for lower latency and higher availability at scale
C) Eventual consistency gives up atomicity, allowing partial transactions to commit
D) Eventual consistency only applies to single-node systems, so the comparison is invalid
