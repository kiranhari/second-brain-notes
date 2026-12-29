---
title: "Lecture 18 — Transactions with Two-Phase Locking"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 18
tags: [book-notes, databases, concurrency-control, transactions, locking, course-notes, cmu-db]
status: done
---

# Lecture 18 — Transactions with Two-Phase Locking

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 18: "Transactions with Two-Phase Locking ✸ Firebolt Database Talk." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. **Guest speaker: Benjamin Wagner** (VP Engineering, [Firebolt](https://www.firebolt.io/); previously of TU Munich, under Thomas Neumann) gave a ~12-minute "Database Flash Talk" from 1:10:16–1:22:27 titled "Be Wary of Cardinality Estimates," covering Firebolt's own query planner/cardinality-estimation design — this is a tangent from the lecture's main 2PL topic, not additional 2PL content. Video: [YouTube](https://www.youtube.com/watch?v=drStlhNbfHI&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=18), published 7 Nov 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:23:05. Fetched via full transcript extraction (browser transcript panel, YouTube chapter markers) on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Two-phase locking (specifically its real-world form, *strong strict* 2PL) guarantees conflict-serializable, cascading-abort-free schedules by splitting every transaction's lifetime into a growing phase (acquire-only) and a shrinking phase (release-only, deferred entirely to commit time) — and production systems extend this with lock-hierarchy/intention locks to make billions of row-level locks tractable, plus deadlock detection (wait-for graphs) or prevention (wait-die/wound-wait timestamp ordering) to resolve the deadlocks this pessimism inevitably creates.

## Why this matters
Lecture 17 established *what* correctness means for interleaved transactions (conflict- vs. view-serializability, verified via a static dependency graph on a schedule known in advance). This lecture answers the much harder, *dynamic* version of that question: how does a real system enforce serializability when it has no idea what a transaction will do next, since SQL doesn't let you see a transaction's full read/write set up front? The answer — locks, mediated by a centralized lock manager, acquired and released according to the two-phase locking protocol — is, in some strict/strong variant, what nearly every transactional database (including the multi-version ones covered starting next lecture) still uses under the hood today. It also sets up Lecture 19's optimistic alternative (timestamp ordering) by establishing 2PL as the *pessimistic* baseline every other protocol gets compared against.

## Direct quotes from the source
> [!quote] On why locks are needed at all (vs. the static schedules of Lecture 17)
> "we need to be able to still provide conflict[serial]izability guarantees even if transactions are... starting and then sending query requests where we don't know what the additional queries are, the later queries are going to be later on... the mechanism we're going to use to make this work today is going to be using locks" (~3:05–3:28)

> [!quote] On the two-phase locking protocol's core rule
> "the first phase in two[-]phase locking is called the growing phase... a transaction is allowed to... request... all the locks that it wants in any mode that it wants... But then soon as a transaction releases one lock, it now automatically enters the shrinking phase where you're not allowed to acquire any more locks." (~13:42–14:13)

> [!quote] On why real systems don't implement "textbook" 2PL
> "there isn't really going to be a locking [sic: shrinking] phase as we know it as we described before — they're going to use a more stricter form... when systems say they're us[ing] two-phase locking, like SQL Server, you're going to have something more [restrictive]." (~17:06–17:20)

> [!quote] On strong strict 2PL eliminating cascading aborts
> "[with strong strict 2PL] I'm never going to release a lock on something that I modified and therefore someone else can go read it. They can't read anything until I fully have committed." (~27:47–28:05)

> [!quote] On why lock hierarchies/intention locks exist
> "if I have a transaction that wants to update a billion tuples... I got to go to the lock manager and get a billion locks... chances are that the cost of... acquiring the locks is going to be more expensive than just updating whatever the records [are]." (~51:08–51:42)

> [!quote] Firebolt's guiding principle for its query planner (tangential guest talk)
> "for us predictable query plans are more important than finding the perfect plan. I would rather have a plan that is not perfect but very predictable... than where a user can really rely on very consistent performance for their production workload." (~1:17:59–1:18:15)

## The chapter in full (so you never need to go back to the source)

### 1. Recap and motivation: why locks, not just dependency graphs (0:00–8:27)
Lecture 17 covered conflict-serializability and view-serializability, verified by building a dependency (precedence) graph over a schedule and checking for cycles — but that only works when the *entire* schedule (every read/write every transaction will ever do) is known **in advance**. Real systems don't get this luxury: a transaction `BEGIN`s and then sends queries one at a time, with no way to know what it will ask for next. **Locks** are the mechanism for enforcing serializability under this dynamic, unknown-schedule condition — hence the lecture's title.

Locks differ from the **latches** covered earlier (index concurrency control): latches protect the physical/in-memory correctness of a data structure for a very short critical section and are released immediately after; locks protect **logical, higher-level database objects** (databases, tables, tuples) and are held for the **entire lifetime of the transaction**. Because deadlocks are therefore unavoidable at the application level (the DBMS can't control what random queries a client sends), the system needs an explicit mechanism to detect/prevent and break them — unlike latches, where "deadlock-free" is simply a property good code is expected to guarantee itself. All of this metadata — who holds what lock, who's waiting for what — lives in a centralized, in-memory data structure called the **lock manager** (essentially a hash table + per-object wait queues), which is wiped on crash/restart since every live transaction is already dead and its locks are meaningless.

**Worked motivating example**: T1 locks A, reads/writes it, unlocks it; T2 then acquires the now-free lock on A. This "obviously correct"-looking exchange, done carelessly, is exactly what breaks — setting up the rest of the lecture.

### 2. Lock types (8:27–9:56)
Mirroring latches' read/write modes, locks come in two basic modes with the same compatibility semantics: **shared (S)** locks (compatible with other S locks) and **exclusive (X)** locks (incompatible with everything, including other X locks). Pavlo flags this as a deliberate simplification — real systems (Oracle, MySQL/InnoDB) expose many more lock types (row exclusive, etc.); the course only goes one level further, into **intention locks** (§6 below), at the end of the lecture. The two-phase locking protocol and the hierarchical-locking technique both still work unchanged on top of these extra, vendor-specific lock types — they just add implementation complexity, not conceptual complexity.

### 3. The basic two-phase locking (2PL) protocol (9:56–17:26)
Before any read/write, a transaction must request the appropriate lock from the lock manager; the manager grants, denies (causing the requester to block/queue), or allows lock **upgrades** (S → X). 2PL — first developed by **Jim Gray in the 1970s** — is named for its two phases, enforced **per-transaction**, not globally:
- **Growing phase**: the transaction may acquire (request) any locks it wants, in any mode, any number of times.
- **Shrinking phase**: triggered automatically the instant the transaction releases its *first* lock. From that point on it may only give locks back — it can never acquire a new lock again.

A worked example (T1: X-lock A, read/write A, **unlock A**, then later S-lock A, read A again; T2 interleaved in between, X-locking and writing A) shows that merely *having* locks is not sufficient for serializability: T1's second read sees T2's write, producing an **unrepeatable read** — because T1 released and then **reacquired** a lock on the same object, something basic 2PL's shrinking-phase rule exists specifically to forbid. Applying the rule correctly (T1 holds its lock on A across both operations, entering the shrinking phase only when it finally releases A) fixes the anomaly.

2PL **by itself** guarantees conflict-serializability (the resulting precedence graph is provably acyclic), but introduces a separate, non-correctness problem: **cascading aborts**.

### 4. Cascading aborts, and strict/strong-strict 2PL (17:26–30:54)
If a transaction releases a lock mid-execution (as basic 2PL permits, once it enters the shrinking phase) on data it modified, another transaction can read that *uncommitted* write. If the first transaction later aborts, the second transaction has now committed (or is about to commit) based on data that never really existed — so it, too, must abort, and *its* dependents must abort, and so on: a **cascading rollback**. This is a performance problem, not a correctness violation (2PL's serializability guarantee still holds) — but in a system with thousands of dependent transactions, one abort can trigger a wasteful chain reaction of rollbacks, burning CPU/IO on work that never commits.

Because SQL has **no explicit unlock command** (you can't say `UNLOCK object foo`; locking/unlocking is implicit in running a query), every real system doing serializable 2PL in practice actually implements a stricter variant:
- **Strong strict 2PL (a.k.a. "rigorous" 2PL)**: the shrinking phase collapses to a single instant at commit/abort time — *all* locks (S and X) are held until the transaction ends, then released together as part of `COMMIT`/`ABORT`. This fully eliminates cascading aborts, since nothing written by an uncommitted transaction can ever be read by another.
- **Strict 2PL** (a lesser restriction): exclusive (X) locks are held until commit, but shared (S) locks may be released earlier during the shrinking phase. This still permits cascading aborts (since an X-lock write's effects could, in principle, propagate before commit in some designs), but gives a bit more concurrency than the "strong" variant.
- Strong-strict 2PL has a second practical benefit: **undo is trivial** on abort — since no other transaction has read an uncommitted write, you only ever need to revert to the *last* committed value of each modified object, with no dependency chain of undos to replay.
- Nested inside the "universe of schedules" picture from Lecture 17 (serial ⊂ conflict-serializable ⊂ view-serializable), strong-strict 2PL's achievable schedules form their own sub-region **inside** conflict-serializable schedules that additionally guarantees **no cascading aborts** — basic 2PL's achievable region is broader (includes schedules *with* cascading-abort risk) but still fully contained in conflict-serializable.
- Because 2PL is inherently **pessimistic** (it assumes conflicts will happen and forces every transaction to acquire locks defensively before doing anything), it can reject some schedules that would actually have been serializable and safe — trading away some achievable concurrency for guaranteed correctness. Pavlo: for workloads where correctness matters more than raw throughput (anything involving money), this tradeoff is the right one; most systems, however, default to a *weaker-than-serializable* isolation level rather than full 2PL, precisely because full strictness costs real performance.
- **Worked example** (move $100 from DJ Cash's account A to his accountant's account B, concurrently with a transaction that reads A+B for a balance summary): with *no* 2PL discipline, the summary transaction can read A *after* the debit but B *before* the credit, "losing" $100 in its output — a real lost-update-style bug. Plain 2PL fixes this (T1 holds its lock on A until it's also acquired the lock on B, satisfying the growing-phase rule). Strong-strict 2PL fixes it even more simply, by effectively serializing the two transactions outright for this example, since T2 cannot even get a shared lock on A until T1 fully commits.

### 5. Deadlocks: detection vs. prevention (34:49–51:00)
Because 2PL lets transactions acquire locks on *any* object in *any* order, two transactions can each hold a lock the other needs, forming a cycle — a **deadlock** (e.g., T1 holds A and wants B; T2 holds B and wants A). The two standard remedies:

**Deadlock detection.** The lock manager maintains a **waits-for graph**: an edge Ti → Tj whenever Ti is blocked waiting for a lock Tj currently holds. A background process periodically scans this graph for cycles; finding one means a deadlock exists, and the system must pick a **victim** transaction to abort to break the cycle. A practical optimization flagged in the lecture: run a cheap two-transaction-cycle check first (catches the overwhelmingly common case), and only fall back to a full, expensive cycle-detection pass if that doesn't resolve the bottleneck. The detection interval itself is a tuning knob with a real tradeoff: check too often and you burn CPU on detection instead of useful work; check too rarely (e.g., once every 5 minutes) and a deadlocked transaction can sit stalled for most of that window.

**Victim selection** considers multiple factors beyond "just pick one": transaction age (typically kill the *younger* one, so as not to "starve" a transaction that's been running longer), how much work/how many locks the transaction has already accumulated (cheaper to kill the transaction that's done less work and has fewer locks to release), and — if the system permits cascading aborts at all — how many *dependent* transactions would also have to roll back if this one is killed. High-end commercial systems (Oracle, DB2) maintain rich internal statistics to make this decision well; MySQL, by contrast, is described in the lecture as simply killing whichever transaction is newest.

**Partial rollback via savepoints.** A killed transaction doesn't necessarily need a *full* rollback — applications can establish a **savepoint** mid-transaction (an explicit SQL checkpoint) and roll back only to that point, breaking the deadlock with less wasted work and sometimes without even surfacing the deadlock to the application server. Some partial-rollback cases (e.g., a single multi-row `UPDATE` that deadlocks on its second row) can even be handled transparently by the engine itself, re-executing just the failed portion once the lock frees up.

**Deadlock prevention.** Rather than detecting cycles after the fact, assign every transaction a **timestamp** at start time and use it to decide, at the *moment* of a lock conflict, whether the requester is allowed to wait or must abort immediately — guaranteeing a cycle can *never* form because all waiting flows in one consistent direction (the same principle used for crabbing/coupling in B+Tree latch traversal, Lecture 10). Two symmetric protocols:
- **Wait-Die** ("old waits for young"): if the requester is *older* (lower timestamp) than the lock holder, it's allowed to wait; if it's *younger*, it must abort (die) immediately.
- **Wound-Wait** ("young waits for old"): if the requester is *older* than the holder, it preempts/aborts ("wounds") the holder and takes the lock; if it's *younger*, it waits.
- On restart after an abort, a transaction keeps its **original** timestamp (not a fresh one) — this guarantees it eventually becomes "old enough" to win and prevents starvation.
- Neither scheme needs a waits-for graph at all — just O(1) timestamp comparisons per conflict — trading detection's bookkeeping/latency cost for a higher abort rate (prevention schemes can abort a transaction even in cases where, left alone, no real cycle would ever have formed). High-end systems typically support both detection and prevention as a tunable runtime knob, since the better choice depends on the workload and hardware.

### 6. Lock granularity and hierarchical/intention locks (51:00–1:10:16)
A pure tuple-level locking scheme breaks down at scale: a transaction touching a billion rows would need a billion separate lock-manager round-trips, each one far more expensive than a latch flip (a lock acquisition means traversing a protected hash table, not flipping one bit). The fix is **lock granularity** — locks can scope to a **database → table → page → tuple → attribute/column** hierarchy, where locking a higher node implicitly locks everything below it. Coarser locks mean fewer trips to the lock manager but worse parallelism (locking a whole table blocks every other transaction from touching any row in it); finer locks mean better parallelism but far more per-row lock overhead. Real systems land at different points on this spectrum: early MongoDB and SQLite historically used database/whole-database-level write locks (one writer at a time, with reads allowed to proceed separately in SQLite's case); tuple-level and table-level locks are near-universal in systems that do 2PL at all; page-level locking appears in some systems; and **YugabyteDB** is called out as the one system the lecture is aware of that supports locks at the individual **attribute/column** level — more parallelism, at the cost of substantially more per-tuple metadata and protocol complexity.

Because a transaction locking a high-level node (say, a table) might only intend to touch *one* row below it, plain S/X locks alone force an awkward choice between over-locking (X-lock the whole table) and under-hinting (no way to tell other transactions what's happening below without them walking the whole subtree themselves). **Intention locks** solve this: they are *hints*, taken at intermediate nodes in the hierarchy, that describe what mode of lock is (or will be) held further down, without requiring anyone to actually traverse down to check:
- **Intention Shared (IS)**: something below this node will be locked in shared mode.
- **Intention Exclusive (IX)**: something below this node will be locked in exclusive mode.
- **Shared + Intention Exclusive (SIX)**: this node itself (and everything below it, implicitly) is locked in shared mode, *and* some specific object further down will additionally be upgraded to exclusive mode.

The expanded compatibility matrix: IS is compatible with everything except plain X; IX is compatible with IS and IX (but not S, SIX, or X); SIX is compatible only with IS; X remains incompatible with everything. The protocol for acquiring a lock on an object now requires first acquiring the appropriate intention lock on every ancestor in the hierarchy, then the real S/X lock at the target level.

**Worked examples** (table/tuple two-level hierarchy): (a) T1 reads one tuple → IS on the table, S on that tuple; T2 updates a different tuple → IX on the table (not X — that would unnecessarily block T1), X on its tuple; the two run in parallel since IS/IX are compatible. (b) T1 scans all tuples in a table and updates exactly one → SIX on the table (implicitly S on every tuple) plus an explicit X on the one tuple it modifies; T2 reads one tuple → IS + S, compatible with T1's SIX, runs in parallel; T3 tries to scan the *whole* table in shared mode → requests a plain S lock on the table itself (cheaper than acquiring per-tuple S locks when you know you'll touch everything) but that conflicts with T1's SIX, so T3 must wait until T1 commits. A transaction that initially underestimates how many rows it will touch (e.g., statistics say "a thousand rows," reality is a billion) can **upgrade** its intention lock at a higher level once it realizes per-row locking isn't worth it.

### 7. Lock hints and queue-style workloads (1:04:18–1:10:16)
Applications normally never issue explicit lock commands in SQL — the engine infers what's needed from the declarative query. But SQL offers escape hatches: **`FOR UPDATE`** (Postgres also has `FOR SHARE`, `FOR KEY SHARE`, `FOR NO KEY UPDATE`; MySQL uses `LOCK IN SHARE MODE`) tells the engine "I'm about to write what I'm reading" so it immediately acquires an exclusive lock at read time instead of acquiring a shared lock first and later having to upgrade it (avoiding a failed-upgrade scenario where you'd otherwise have wastefully executed the read only to roll it back). **`SKIP LOCKED`** (Postgres, and others) tells a `SELECT` to silently skip any row it can't immediately get a shared lock on, rather than blocking — explicitly nondeterministic (the same query run twice can return different rows), but exactly the right tool for **work-queue** patterns, where multiple worker processes pull tasks from a shared queue table and none of them should block waiting for a row some other worker already claimed.

### 8. Guest talk — Firebolt's query planner and "be wary of cardinality estimates" (1:10:16–1:22:27)
This segment is **not** about two-phase locking — it's a guest "Database Flash Talk" by **Benjamin Wagner** (VP Engineering at Firebolt, formerly TU Munich under Thomas Neumann), covering Firebolt's production query optimizer, a topic from Lectures 15–16 (query optimization), not Lecture 18's locking material. Key points, included here since it's part of the lecture video: Firebolt is a Postgres-*compliant*-but-not-Postgres-*derived* (clean C++ rewrite modeled partly on Calcite) scale-out analytical database running mission-critical, low-latency (tens-to-hundreds of ms), high-QPS, highly **repetitive** query workloads (e.g., the same customer dashboard run by thousands of tenants). Because workload predictability — not peak performance on any single query — is what customers actually pay for, Firebolt's planner philosophy inverts the usual academic priority: **"predictable query plans are more important than finding the perfect plan,"** and users are given explicit levers (fixed join order, fixed aggregation strategy) to override the optimizer when they want guaranteed stability. Firebolt's planner has 170+ rule-based optimization rules (filter/projection pushdown, redundant-aggregate/-join elimination, plus custom rules for cleaning up machine-generated SQL, published at BTW 2025) and does cost-based, bottom-up dynamic-programming join reordering (the System R-style approach from Lecture 15) — but **restricts cardinality estimation to join ordering only**, on the premise that join-order payoff (100x–1000x) justifies the estimation risk, while using cardinality estimates anywhere else in the plan tends to do more harm than good. Wagner cites the VLDB 2025 Test-of-Time award paper "How Good Are Query Optimizers, Really?" as validating that cardinality estimates are routinely wildly wrong. The talk's concrete example: joining a 5-billion-row Iceberg "events" table (filtered by a selective predicate) against a 70,000-row table — Iceberg exposes only base-table row counts, so a classic SQL Server-style selectivity formula estimates the filtered side at 70,000 rows too, identical to the other side, making the plan's choice of build/probe side dangerously unstable under small data changes. Firebolt's fix (rolling out in production as of the talk): propagate guaranteed **lower/upper bounds** (not just point estimates) through the whole plan, and during join ordering run a **risk-minimization pass** that, even when the true cardinality can't be pinned down, uses the bounds to keep the provably-smaller side on the build side — reducing worst-case risk even where point estimation fails.

### 9. Conclusion (1:22:48–1:23:05)
Pavlo closes by reiterating that some variant of 2PL (not necessarily basic/textbook 2PL) underlies virtually every transactional data system, including the multi-version ones covered starting next week, and previews Lecture 19: **timestamp-ordering**, an *optimistic* concurrency control protocol, contrasted with 2PL's pessimism — leading into multi-versioning and a fuller treatment of isolation levels below serializable.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs |
|---|---|---|
| Lock manager | Centralized hash table tracking who holds/waits for which locks; wiped on crash | Every protocol in this and the next two lectures |
| Shared (S) / Exclusive (X) lock | Read-compatible-with-read / fully exclusive lock modes | Baseline for every finer-grained scheme below |
| Growing phase | Transaction may only acquire locks | 2PL's defining first half |
| Shrinking phase | Transaction may only release locks, once triggered by its first release | 2PL's defining second half |
| Basic 2PL | Guarantees conflict-serializability; allows cascading aborts | Jim Gray, 1970s — rarely used as-is in practice |
| Cascading abort | One transaction's abort forces dependent transactions (which read its uncommitted writes) to abort too | Motivates strict/strong-strict 2PL |
| Strict 2PL | X-locks held to commit; S-locks may release early; still risks cascading aborts | — |
| Strong strict (rigorous) 2PL | All locks held until commit/abort; no cascading aborts; trivial undo | What real systems actually implement |
| Waits-for graph | Dependency graph of transactions blocked on locks held by other transactions | Deadlock detection |
| Deadlock detection | Periodic cycle check on the waits-for graph + victim selection | Oracle, DB2, Postgres, MySQL/InnoDB |
| Deadlock prevention | Timestamp-based rule (Wait-Die / Wound-Wait) that makes cycles impossible | Alternative to detection; some systems support both |
| Wait-Die | Older requester waits; younger requester aborts | One of two prevention schemes |
| Wound-Wait | Older requester preempts (wounds) younger holder; younger requester waits | The other prevention scheme |
| Savepoint | Mid-transaction checkpoint enabling partial rollback | Reduces deadlock-recovery cost |
| Lock granularity / hierarchy | Database → table → page → tuple → attribute locking scope | Needed for scalability at high row counts |
| Intention lock (IS/IX/SIX) | Hint at a higher hierarchy level describing lower-level lock activity, without traversal | MySQL, Oracle, SQL Server, Postgres (internally) |
| `FOR UPDATE` | SQL hint: acquire exclusive, not shared, lock on read, anticipating an update | Common read-modify-write pattern |
| `SKIP LOCKED` | SQL hint: silently skip rows you can't immediately lock | Work-queue / job-polling patterns |
| Firebolt's planner philosophy | Predictable plans > optimal plans; cardinality estimates used only for join ordering | Guest talk, tangential to 2PL |

## Explain it simply (the Feynman test)
Imagine a library with exactly one copy of each book, and a front desk (the lock manager) that tracks who's holding which book. If you want to *read* a book, you can share it with other readers (shared lock) — lots of people can read the same book at the same table. But if you want to *write in* a book (an exclusive lock), nobody else — not even another writer — can touch it until you're done.

**Two-phase locking**, in its strict "real-world" form, works like this: when you walk in, you grab every book you'll need, one at a time, from the front desk — and you *keep* every single one until you leave the library entirely (commit). You never return a book early and then go grab another one. Why? Because if you returned "Book A" halfway through your visit, someone else could grab it, scribble in it, and leave before you noticed — and if that person later decides their scribbles were a mistake and erases them (aborts), but you'd already copied their scribbles into your own notes, your notes are now wrong too, and *you* have to erase your work as well. That domino effect is the **cascading abort** problem. The fix (strong strict 2PL) is simple: just never let anyone see your scribbles until you've definitely decided to keep them (commit) — so nobody can ever copy a mistake that gets erased later.

**Deadlocks** happen when you're holding "Book A" and waiting for "Book B," while someone else is holding "Book B" and waiting for "Book A." Neither of you will ever let go. The library has two ways to handle this: (1) **detection** — a librarian periodically walks around, notices "these two people are stuck waiting on each other forever," and politely kicks one of them out, making them start their visit over; or (2) **prevention** — give every visitor a numbered wristband when they arrive (older number = arrived earlier), and have a house rule like "if you're younger than the person holding the book you want, you have to leave and come back later" — applied consistently, this rule guarantees a standoff can never form in the first place, because everyone's "who waits for whom" always points the same direction (toward age).

**Intention locks**, finally, are like a sign hung on the library's front door that says "someone inside is reading a few books" vs. "someone inside is rewriting the whole shelf" — so a new visitor can glance at the sign and immediately know whether to even bother walking in and checking individual books, instead of having to inspect all million books on the shelf one by one to see what's locked.

## First-principles breakdown

**Claim examined**: "Two-phase locking guarantees conflict-serializable schedules."

1. **Plain restatement**: if every transaction grows its lock set monotonically and then only shrinks it (never interleaving a shrink between two grows), the resulting execution is always equivalent to some serial ordering of the transactions.
2. **Decomposition into ground truths**: conflict-serializability (per Lecture 17) is equivalent to the absence of a cycle in the schedule's precedence graph, where an edge Ti → Tj exists whenever Ti performs an operation that conflicts with (and precedes) a later operation by Tj on the same object. The 2PL rule forces something very specific about *when* such edges can form: if Ti ever unlocks an object before Tj locks the same object, then every subsequent conflicting access by Ti on *any other* object must already be in Ti's shrinking phase — meaning Ti cannot *also* acquire a new lock afterward that would let it conflict with Tj a second time in the other direction. This is the actual mechanism that prevents a cycle: 2PL's growing/shrinking split makes it structurally impossible for the "conflict direction" between any two transactions to reverse partway through, because reversing direction would require one of them to acquire a lock *after* releasing one — exactly what the protocol forbids.
3. **Empirical vs. narrative**: this is a genuine, formally provable theorem (first proven by Eswaran et al. in the mid-1970s, the paper Pavlo attributes to Jim Gray's group), not an anecdote or a rule of thumb — it's the reason 2PL, unlike many heuristics in this course, gets called "provably correct" rather than merely "usually works." The lecture's own worked counterexample (unlock-then-relock producing an unrepeatable read) is itself a direct demonstration of what breaks the moment you violate the rule, which is good evidence the mechanism, not just the label "two-phase," is doing the real work.
4. **Rebuilt plainly**: serializability is really a statement about *ordering of conflicting accesses never reversing*. 2PL enforces a non-reversal property by brute force — it doesn't reason about *which* future accesses might conflict (it can't, since it doesn't know the future); instead it makes any possible reversal structurally impossible by forbidding the one specific action (acquire-after-release) that a reversal would require.
5. **Boundary this reveals**: 2PL's guarantee is purely about the *order* of lock acquisition/release, not about performance or liveness — it says nothing about deadlocks (a completely separate problem bolted on top), and it says nothing about *when* within its shrinking phase a transaction becomes visible to others (that's exactly the gap strict/strong-strict 2PL closes). A system can be "doing 2PL" and still have cascading aborts, still deadlock constantly, and still be unusably slow — correctness (serializability) and the *other* properties people actually care about (no wasted work, no deadlocks, concurrency) are three separate concerns this lecture deliberately peels apart one at a time.

**Claim examined #2**: "Deadlock prevention via timestamps (Wait-Die/Wound-Wait) guarantees no deadlock can ever occur."

- **Ground truth**: a deadlock is, by definition, a cycle in the waits-for graph — some set of transactions T1 → T2 → ... → Tn → T1, where each arrow means "waits for."
- **Chain**: assign every transaction a fixed, totally-ordered timestamp at birth. Wait-Die (or Wound-Wait) enforces that an edge Ti → Tj in the waits-for graph can only ever form when Ti's timestamp satisfies one consistent inequality relative to Tj's (e.g., always "older waits for younger" under Wait-Die, or always "younger waits for older" under Wound-Wait) — never both directions. Since timestamps are a strict total order with no ties, a cycle T1 → T2 → ... → Tn → T1 would require the inequality to hold all the way around the loop back to T1, which is impossible for a strict total order (you cannot have ts(T1) < ts(T2) < ... < ts(Tn) < ts(T1)). Therefore no cycle, and hence no deadlock, can ever form.
- **Boundary**: this guarantee depends entirely on timestamps being assigned once and never reused inconsistently — the lecture's detail about restarted transactions keeping their *original* timestamp isn't a minor implementation note, it's load-bearing: if a restarted transaction got a *new*, later timestamp every time, an unlucky transaction could restart forever without ever becoming "old enough" to win a conflict (starvation), and more subtly, if timestamps were ever reassigned in a way that let the same pair of transactions appear in both relative orders across two different conflicts, the total-order argument above would no longer hold and cycles could reappear.

## Visual representation

### Two-phase locking: growing/shrinking phase timelines
```mermaid
flowchart LR
    subgraph Basic2PL["Basic 2PL — shrinking phase starts at FIRST unlock"]
        direction LR
        A1["Growing phase\nacquire S/X locks only"] --> A2["First unlock\n(triggers shrink)"] --> A3["Shrinking phase\nrelease locks only\n(can still read/write\nobjects still held)"]
    end
    subgraph StrongStrict["Strong Strict 2PL — what real systems implement"]
        direction LR
        B1["Growing phase\nacquire S/X locks,\nread/write freely"] --> B2["COMMIT / ABORT\n(all locks released\nin one atomic instant)"]
    end
```

### Deadlock: waits-for graph (cycle = deadlock)
```mermaid
flowchart LR
    T1((T1\nholds A\nwants B)) -->|waits for| T2((T2\nholds B\nwants A))
    T2 -->|waits for| T1
    style T1 fill:#8b0000,color:#fff
    style T2 fill:#8b0000,color:#fff
```

### Lock hierarchy with intention locks
```mermaid
flowchart TD
    DB[(Database)] --> TBL1[Table R]
    TBL1 --> P1[Tuple 1]
    TBL1 --> P2[Tuple 2]
    TBL1 --> P3[Tuple N]
    DB -.->|"IS/IX/SIX hint\n(what's happening below)"| TBL1
    TBL1 -.->|"IS/IX/SIX hint"| P1
    style TBL1 fill:#333,color:#fff
```

## Worked example — built directly in your vault
Built `Examples/Lecture18-two-phase-locking-sim.py`: a small, dependency-free Python simulation of a lock manager implementing (a) basic 2PL growing/shrinking-phase enforcement, (b) strong-strict 2PL (all locks released atomically at commit), and (c) a waits-for-graph deadlock detector with DFS cycle detection. It replays three scenarios straight from the transcript: the unrepeatable-read bug from §3 (showing basic-2PL-without-care breaks, and 2PL-with-correct-discipline fixes it), the T1/T2 deadlock from §5 (showing cycle detection fires), and a Wait-Die prevention check on the same conflict (showing the younger transaction is forced to abort instead of deadlocking). Run it with `python3 Lecture18-two-phase-locking-sim.py` — it prints each schedule's trace and asserts the expected outcome at the end of each scenario (a lightweight self-check, not a full test suite).

## Real-world implementation guide
Two-phase locking (in its strong-strict form) is what you are implicitly relying on any time you run a transaction against Postgres, MySQL/InnoDB, Oracle, or SQL Server at `SERIALIZABLE` or `REPEATABLE READ`-with-locking isolation. The actionable surface for an application/backend engineer isn't "build 2PL" (the database already did) — it's *working with* its consequences:
1. **Always lock in a consistent order across your whole codebase.** If every code path that touches accounts A and B always locks A before B, a true deadlock between those two accounts becomes structurally impossible — this is the single highest-leverage real-world mitigation and is explicitly called out by production postmortems (see community research below).
2. **Use `SELECT ... FOR UPDATE`** for any read-modify-write sequence (read a balance, then update it) instead of a plain `SELECT` followed by an `UPDATE` — this avoids the read-then-fail-to-upgrade race the lecture describes, and avoids wasted work when the upgrade would fail anyway.
3. **Use `SKIP LOCKED`** for job-queue / worker-pool table patterns — never make a worker wait on a row another worker already claimed.
4. **Keep transactions short.** Since strong-strict 2PL holds every lock until commit, a transaction that does unrelated, slow work (an HTTP call, a slow report) while holding locks blocks everyone else for that entire duration — this is the most common real-world cause of "lock contention incidents" per the community research below.
5. **Expect and handle deadlock errors as a normal, retryable condition** (Postgres `40P01`, MySQL `1213`) — never treat a deadlock error as fatal; retry the whole transaction from `BEGIN`.
6. **Watch the actual DBMS-reported deadlock/lock-wait metrics** (`pg_stat_database.deadlocks`, MySQL `Innodb_deadlocks`, `SHOW ENGINE INNODB STATUS`) in production dashboards, not just application-level error rates — the database already knows exactly who was waiting on whom.

Checklist for this week:
- [ ] Audit one multi-table write path in your own codebase (or a project you're familiar with) and confirm it locks/updates tables in a consistent order everywhere it's called from.
- [ ] Find and read one real transaction in your stack that currently does a plain `SELECT` immediately followed by an `UPDATE` on the same row, and consider whether it should be `SELECT ... FOR UPDATE` instead.
- [ ] Run `Examples/Lecture18-two-phase-locking-sim.py` and trace through why the unrepeatable-read scenario fails without proper 2PL discipline, before Lecture 19 introduces the optimistic alternative.

## What the source doesn't tell you — community perspective (2026)
- **Lock-ordering discipline is the single most repeated real-world fix.** A 2026 production postmortem on Rails/Postgres deadlocks found that "locking the same rows in a fixed order removed every deadlock" in their system, and that after adding retry-on-deadlock logic, throughput on two contended code paths rose from 30–65 transactions per 10 seconds to 1,726–2,855 — a concrete illustration of just how expensive naive retry-free deadlock handling is in practice. ([ttb.software, Nov 2026](https://ttb.software/2026/11/24/rails-database-deadlocks-detect-prevent-recover/))
- **Postgres deliberately doesn't check for deadlocks on every wait** — it waits `deadlock_timeout` (default 1 second) before even building the waits-for graph, trading detection latency for avoiding a constant background cost on the (common) case where a lock wait resolves on its own within milliseconds. This is a direct, real-world instance of the "how aggressive should detection be" tradeoff the lecture raises abstractly. ([dev.to / PostgreSQL deadlocks explainer, Oct 2026](https://dev.to/ahsanfarooq210/postgresql-locks-and-deadlocks-how-they-work-and-how-to-fix-them-4i3h))
- **MVCC is the industry's real answer to 2PL's biggest practical weakness** (not covered until Lecture 20+ in this course): under pure lock-based concurrency control, readers and writers always block each other, which degrades badly under mixed OLTP+reporting workloads. MVCC sidesteps this by never overwriting in place — "readers never block writers, and writers never block readers" — which is why nearly every serious production OLTP database (Postgres, Oracle, InnoDB, SQL Server's snapshot isolation) layers MVCC on top of, rather than replacing, lock-based writer/writer conflict handling. 2PL doesn't disappear under MVCC — it's still what arbitrates *write-write* conflicts — but it stops being the thing readers have to fight through. ([Fermi wiki, "Multiversion Concurrency Control"](https://fermi.ai/wiki/cs-db-multiversion-concurrency-control); [Neumann et al., "Fast Serializable MVCC," VLDB](https://15721.courses.cs.cmu.edu/spring2018/papers/06-mvcc2/p677-neumann.pdf))
- **`NOWAIT` and `SKIP LOCKED` are standard production tools, not academic curiosities** — current guidance explicitly recommends `NOWAIT` to fail a lock attempt immediately (instead of queueing) where blocking is unacceptable, alongside `SKIP LOCKED` for queue-style workloads — confirming the lecture's framing that these hints solve real operational pain, not just a textbook corner case. ([web-alert.io, Aug 2026](https://web-alert.io/blog/database-deadlocks-causes-detection-prevention-guide))
- **The lecture's "lock the whole table during a schema change" aside is standard practice, with real cost**: Postgres's `ALTER TABLE` takes an `ACCESS EXCLUSIVE` lock — the strongest lock type, blocking even reads — which is exactly the coarse-grained-lock tradeoff (simplicity vs. parallelism) the hierarchical-locking section discusses, now shown biting in a very common, everyday DDL operation. ([Medium, "Every lock has a key," 2026](https://medium.com/@krushnalpatil1111/every-lock-has-a-key-c678e8e2d2e6))

## Deeper commentary — how this applies to your setup specifically
If you've built anything on top of Postgres or MySQL/InnoDB with read-modify-write flows (balance updates, inventory decrements, status transitions on a shared queue table), you have already been relying on strong-strict 2PL and its failure mode (deadlocks surfacing as `40P01`/`1213` errors) without necessarily having a name for the mechanism. The most directly transferable idea from this lecture to real backend work is the **lock-ordering discipline** (§"Real-world implementation guide" point 1) — it costs nothing to adopt, requires no schema change, and is the difference between "deadlocks are a rare annoyance we retry around" and "deadlocks happen constantly under load." The second most transferable idea is recognizing `FOR UPDATE` / `SKIP LOCKED` as the right tool, rather than hand-rolling optimistic-locking workarounds (version columns, CAS loops) for problems the database already solves natively at the lock-manager level.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Identify one place in a real codebase you work with where two or more tables/rows are locked in different orders across different code paths, and fix the ordering to be consistent.
- [ ] Convert at least one plain `SELECT` → `UPDATE` sequence you find into `SELECT ... FOR UPDATE`.
- [ ] Confirm your production database's deadlock-rate metric (Postgres `pg_stat_database.deadlocks` or MySQL `Innodb_deadlocks`) is actually wired into a dashboard/alert, not just logged.
- [ ] Run and understand `Examples/Lecture18-two-phase-locking-sim.py` before Lecture 19.

## Questions / things to decide for your own vault
- Whether to build a toy strict-vs-strong-strict-vs-basic-2PL comparison table as a standalone cheat-sheet entry, given how often "strict" and "strong strict" get confused (Pavlo himself flagged uncertainty about which textbook calls which "rigorous" and promised a Piazza follow-up).
- Whether to fold the Firebolt flash talk's cardinality-estimation content into a cross-link from the Lecture 15/16 query-optimizer notes, since it's genuinely about that topic, not this lecture's.

## Practice
- Exercises: [[Lecture 18 - Exercises]] · Answers: [[Lecture 18 - Exercises - Answers]]
- Quiz: [[Lecture 18 - Quiz]] · Answers: [[Lecture 18 - Quiz - Answers]]
- First-principles assignments: [[Lecture 18 - First-Principles Assignments]] · Answers: [[Lecture 18 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture18` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Rails Database Deadlocks: Detect, Prevent, and Recover in Production — ttb.software](https://ttb.software/2026/11/24/rails-database-deadlocks-detect-prevent-recover/) — lock-ordering fix and before/after throughput numbers
- [PostgreSQL Locks and Deadlocks: How They Work and How to Fix Them — dev.to](https://dev.to/ahsanfarooq210/postgresql-locks-and-deadlocks-how-they-work-and-how-to-fix-them-4i3h) — `deadlock_timeout` detection-latency tradeoff
- [Database Deadlocks Explained: Detection and Prevention — web-alert.io](https://web-alert.io/blog/database-deadlocks-causes-detection-prevention-guide) — `NOWAIT`/`SKIP LOCKED` production guidance
- [Multiversion Concurrency Control — Fermi wiki](https://fermi.ai/wiki/cs-db-multiversion-concurrency-control) — MVCC vs. 2PL readers/writers tradeoff
- [Fast Serializable Multi-Version Concurrency Control — Neumann et al., VLDB (CMU 15-721 course copy)](https://15721.courses.cs.cmu.edu/spring2018/papers/06-mvcc2/p677-neumann.pdf) — academic grounding for MVCC-vs-2PL claims
- [Every lock has a key: Understanding Database Locks and MVCC — Medium](https://medium.com/@krushnalpatil1111/every-lock-has-a-key-c678e8e2d2e6) — `ALTER TABLE`'s `ACCESS EXCLUSIVE` lock example
- [15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official slides and notes for this lecture
- [Firebolt](https://www.firebolt.io/) — guest speaker Benjamin Wagner's company, referenced in §8

## Footnotes
[^1]: Eswaran, K. P.; Gray, J. N.; Lorie, R. A.; Traiger, I. L. "The Notion of Consistency and Predicate Locks in a Database System." *Communications of the ACM*, 1976 — the original formalization of two-phase locking, attributed in the lecture to "Jim Gray in the 1970s" (~8:02).
[^2]: Leis, V.; Radke, B.; Gubichev, A.; et al. "How Good Are Query Optimizers, Really?" *PVLDB* 2015 — awarded the VLDB 2025 Test-of-Time Award, cited by guest speaker Benjamin Wagner (~1:16:01) as validating that cardinality estimates are frequently wildly inaccurate in production query optimizers.

## Claude's pick — what I'd flag as most important
- The single most load-bearing distinction in the whole lecture is **basic 2PL vs. strong-strict 2PL** — nearly every real system implements the latter, and the gap between them (cascading aborts) is exactly the kind of "technically correct per the formal definition, but a real operational hazard" distinction that's easy to miss if you only remember "2PL has a growing phase and a shrinking phase."
- **Lock-ordering discipline** (always lock resources in the same order across your whole codebase) is the highest-value, lowest-cost real-world takeaway from this entire lecture — it's free, it requires no new tooling, and the community research shows it eliminating 100% of deadlocks in at least one documented production case.
- The Firebolt guest talk's actual thesis — **"predictable query plans are more important than finding the perfect plan"** — is a genuinely transferable engineering principle well beyond query optimizers: it's the same tradeoff strong-strict 2PL itself makes (give up some theoretically achievable concurrency for predictable, provable correctness).

## Related
- Previous: [[Lecture 17 - Concurrency Control Theory]]
- Next: [[Lecture 19 - Timestamp Ordering Concurrency Control]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built)*
