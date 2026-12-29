# Lecture 18 — Quiz

Related note: [[Lecture 18 - Transactions with Two-Phase Locking]] · Answers: [[Lecture 18 - Quiz - Answers]]

## Medium

**M1.** What is the defining rule of the growing phase in two-phase locking?
A) A transaction may only release locks, never acquire them
B) A transaction may acquire any locks it wants, in any mode
C) A transaction must acquire all its locks in alphabetical order of object name
D) A transaction may acquire locks only on tuples, never on tables

**M2.** Under basic two-phase locking, what event triggers a transaction's entry into the shrinking phase?
A) The transaction issuing its first read
B) The transaction committing
C) The transaction releasing its first lock
D) The lock manager detecting a deadlock

**M3.** What distinguishes a shared (S) lock from an exclusive (X) lock in this lecture's locking model?
A) S locks can be held by multiple transactions at once; X locks cannot be shared with any other lock
B) S locks are only for tables; X locks are only for tuples
C) X locks are weaker than S locks
D) S locks are used only for intention locking

**M4.** Why does the lock manager not need to persist its lock table across a database crash and restart?
A) Locks are stored on disk and automatically recovered
B) Every transaction that was running at crash time is dead, so its locks are meaningless
C) The lock manager is replicated for durability
D) Lock state is unimportant for correctness

**M5.** What problem does cascading abort describe?
A) A transaction deadlocking with itself
B) One transaction's abort forcing other transactions (that read its uncommitted writes) to abort too
C) A lock manager crashing under too many concurrent requests
D) A transaction holding a lock forever because it never commits

**M6.** What is the key difference between strict 2PL and strong strict (rigorous) 2PL?
A) Strict 2PL holds no locks at all; strong strict holds all locks
B) Strict 2PL may release exclusive locks before commit while still holding shared locks; strong strict holds both lock types until commit
C) Strong strict 2PL does not support deadlock detection
D) Strict 2PL is only used for read-only transactions

**M7.** What does a waits-for graph represent?
A) The order in which transactions were started
B) Which transactions are blocked waiting for locks held by other transactions
C) The set of all tables a transaction has queried
D) The cost estimate of each transaction's query plan

**M8.** Under the Wait-Die deadlock prevention scheme, what happens when a younger transaction requests a lock held by an older transaction?
A) The younger transaction is allowed to wait
B) The younger transaction must abort
C) The older transaction is forced to abort
D) Both transactions proceed, ignoring the conflict

## Hard

**H1.** A transaction executes: `X-lock(A); read(A); write(A); unlock(A); S-lock(A); read(A); unlock(A); commit`. What correctness problem can this produce, and why?
A) No problem — locks are always safe regardless of acquisition order
B) An unrepeatable read, because releasing and then re-acquiring a lock on the same object lets another transaction modify it in between
C) A phantom read, because the schema changed between the two locks
D) A dirty write, because X-locks and S-locks are never compatible

**H2.** Why do essentially all production database systems implement strong strict 2PL rather than basic (textbook) 2PL, even though basic 2PL is sufficient to guarantee conflict-serializability?
A) Basic 2PL cannot guarantee serializability at all
B) SQL provides no explicit unlock command, so the engine has no safe way to release a lock early except at commit/abort
C) Strong strict 2PL uses fewer locks overall
D) Basic 2PL only works for single-table transactions

**H3.** A transaction holds a Shared+Intention-Exclusive (SIX) lock on table R and an explicit X lock on one tuple in R. A second transaction requests a plain Shared (S) lock on the whole table R. What happens, and why?
A) It is granted immediately, because S locks are always compatible with everything
B) It is denied and must wait, because SIX is incompatible with S
C) It is denied, because intention locks always block all other locks
D) It is granted, but only after converting to an IS lock first

**H4.** A transaction wants to scan a table it believes has ~1,000 rows but realizes partway through that it actually has a billion rows. According to the lecture, what should it do?
A) Abort and restart with a different query
B) Nothing — tuple-level locks already taken are simply left in place and no further locks are needed
C) Upgrade its intention lock at the table level to a full lock covering the whole table, rather than continuing to acquire individual tuple locks
D) Switch from shared mode to exclusive mode on every tuple it has already locked

**H5.** Why is deadlock prevention (Wait-Die/Wound-Wait) sometimes preferred over deadlock detection in very high-throughput systems?
A) Prevention guarantees zero aborts, while detection always has some
B) Prevention requires no waits-for graph and resolves conflicts with an O(1) timestamp check, avoiding the overhead of periodic cycle detection
C) Prevention only works for single-transaction workloads
D) Detection cannot handle more than two concurrent transactions

**H6.** What is the functional purpose of `SELECT ... FOR UPDATE` in a read-modify-write workload?
A) It forces the query to run at a lower isolation level
B) It immediately acquires an exclusive lock at read time instead of a shared lock that would later need upgrading
C) It disables locking entirely for performance
D) It guarantees the row will never be read by another transaction, even after commit

## Very Hard

**V1.** Transaction T1 (timestamp 5) holds a lock on A and requests a lock on B, held by T2 (timestamp 3). Under Wound-Wait, what happens, and why?
A) T1 waits, because T1 is younger (timestamp 5 > timestamp 3) and the young wait for the old
B) T1 wounds T2, aborting it, because T1 is older — this is correct only if timestamps are interpreted as "lower timestamp = older"; if 5 is actually the older transaction here, T1 preempts T2
C) Both transactions deadlock, since Wound-Wait does not resolve conflicts between transactions of different ages
D) T2 is allowed to keep the lock indefinitely regardless of timestamps

**V2.** A system uses only deadlock detection (no prevention) and checks for cycles via a 2-transaction-only fast check, falling back to full graph cycle detection every 10 detection cycles. A deadlock forms that involves exactly four transactions in a single cycle, with no 2-transaction sub-cycle present. What is the system's behavior, and why is this scenario specifically chosen to stress-test the detector?
A) The fast check will immediately catch it, since any cycle contains pairwise waits
B) The fast check will miss it every time (no 2-cycle exists), so the deadlock persists undetected until the next full cycle-detection pass runs
C) The system will never detect this deadlock under any circumstances
D) The four transactions will self-resolve without any abort

**V3.** Explain why basic 2PL's formal serializability proof does NOT, by itself, rule out cascading aborts — i.e., why "guarantees conflict-serializable schedules" and "guarantees no cascading aborts" are two logically independent claims about a protocol.
A) They are not independent; any protocol that guarantees one automatically guarantees the other
B) Serializability is about the final equivalence of the schedule to some serial order of commits; cascading aborts are about intermediate visibility of uncommitted writes before that final ordering is settled — basic 2PL constrains lock acquisition/release order (sufficient for the former) but says nothing about when written values become visible to other transactions relative to commit (which is what the latter depends on)
C) Cascading aborts are only possible under view-serializability, never conflict-serializability
D) Basic 2PL cannot produce conflict-serializable schedules at all, which is why the distinction is moot

**V4.** Firebolt's guest talk argues that cardinality estimates should be used only for join ordering, not elsewhere in the plan. Combining this with the two-phase locking material, what is the shared underlying engineering principle across both halves of this lecture?
A) Both halves argue that more sophisticated algorithms always outperform simpler ones
B) Both halves favor guaranteed, worst-case-bounded correctness/predictability over an optimal-but-fragile approach that depends on information (future transaction behavior, or true cardinalities) the system cannot reliably know in advance
C) Both halves are about minimizing disk I/O specifically
D) There is no meaningful connection between the two halves of the lecture

**V5.** A database implements strong strict 2PL correctly, but a bug causes it to release shared (read) locks as soon as the issuing statement finishes, rather than holding them until commit. Which specific guarantee from the lecture is now at risk, and what concrete anomaly could result?
A) No guarantee is at risk; shared locks don't matter for correctness
B) The no-cascading-aborts guarantee is unaffected, but serializability itself breaks, because another transaction could now write to an object this transaction read earlier in a way that creates a cycle in the precedence graph that strong strict 2PL was supposed to prevent (an unrepeatable-read-style anomaly reappears)
C) Only performance is affected; correctness guarantees are untouched
D) The bug would cause a deadlock on every transaction
