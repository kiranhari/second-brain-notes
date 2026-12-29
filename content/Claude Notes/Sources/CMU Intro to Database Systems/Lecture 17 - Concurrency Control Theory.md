---
title: "Lecture 17 — Concurrency Control Theory"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 17
tags: [book-notes, databases, concurrency-control, transactions, course-notes, cmu-db]
status: done
---

# Lecture 17 — Concurrency Control Theory

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 17: "Concurrency Control Theory." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=tMFAgvDViAI&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=17), published 4 Nov 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:20:45. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A schedule of interleaved transactions is correct exactly when it is *equivalent to some serial ordering* of those same transactions, and for the common, provable notion of that equivalence — conflict serializability — you can check it mechanically by building a precedence (dependency) graph of conflicting read/write operations and testing whether it has a cycle: no cycle means serializable, a cycle means not.

## Why this matters
This lecture opens the course's third major unit (after storage/indexing and the query engine/optimizer): **concurrency control and recovery**, the machinery that makes a database safe under concurrent, possibly-crashing, possibly-conflicting transactions. Unlike [[Lecture 10 - Latching in Data Structures|Lecture 10's latching]] (a low-level mutual-exclusion mechanism protecting *in-memory data structures* like a B+Tree node from concurrent threads), this lecture is about *transaction-level isolation* — a much higher-level correctness property concerning the logical order in which whole transactions' reads and writes appear to take effect. This lecture builds the pure *theory* of correctness (ACID, schedules, serializability, conflict/precedence graphs, anomalies) with zero mechanism; the very next lecture ([[Lecture 18 - Transactions with Two-Phase Locking|Lecture 18]]) builds the actual runtime protocol (two-phase locking) that *enforces* this theory, since this lecture explicitly assumes the full schedule is known in advance — real systems never have that luxury.

## Direct quotes from the source
> [!quote] On why correctness comes before performance
> "in database systems, usually you want to care about correctness first and then performance later because it's often times very hard to build a fast system and then go try to graft make it correct later on... There was a bug found in Postgres's implementation of this probably two or three years ago." (13:40–14:00)

> [!quote] On what isolation actually buys the application programmer
> "a transaction is going to execute as if it has the complete access or is the only transaction executing at that given time on the database system... this is a good thing because this is a way easier programming model for your rando application developer to reason about" (20:12–41:26)

> [!quote] On the two concurrency-control philosophies
> "pessimistic... I'm assume you're going to have conflicts with other transactions. So I'm going to prevent you from doing certain things to avoid these conflicts... Optimistic assumes that the conflicts are rare... I'm gonna allow you to do whatever you want, but then when you go to commit, I'll go figure out what you actually did and go clean things up." (42:38–43:08)

> [!quote] On what a cycle in the precedence graph means
> "if we end up with a graph that has no cycles then we know that our graph is conflict serializable and therefore it's equivalent to some serial ordering. If we have a cycle then we know that it's not serializable." (1:04:32–1:04:45)

> [!quote] On why view serializability can't be implemented in practice
> "it requires you to understand what the hell the application actually wants... you either have to examine application code, which is that's a nightmare, or you got to talk to a human and ask them what they actually mean, and that's the worst... because people don't know what the hell they're talking about." (1:09:33–1:09:52)

> [!quote] On the industry's 2010s NoSQL U-turn on transactions
> "This is why all those NoSQL systems that came out 2010s like the Mongos and the Cassandra, all those people didn't do transactions... And now people realize oh transactions are a really important idea... you don't want your JavaScript programmer writing random... coming up with invalid state." (1:17:21–1:17:50)

## The chapter in full (so you never need to go back to the source)

### 1. Where this fits in the course, and why it isn't in the stack diagram (0:00–4:34)
The course has, up to this lecture, built a complete single-query pipeline: buffer pool and storage ([[Lecture 3 - Database Storage Files Pages Tuples|L3]]–[[Lecture 4 - Memory Management and Buffer Pools|L4]]), access methods, the execution engine ([[Lecture 13 - Query Execution Part 1|L13]]–[[Lecture 14 - Parallel Query Engine Architectures|L14]]), and the optimizer ([[Lecture 15 - Database Query Optimizers Part 1|L15]]–[[Lecture 16 - Query Optimization Part 2|L16]]). That pipeline is not production-safe: it has no notion of surviving a crash without data loss, and no notion of two queries safely updating the same data at the same time. **Concurrency control** and **recovery management** (the next three weeks of the course) are not drawn as another layer on top of the existing stack diagram because they don't live in one place — they're threaded through every component already built (the buffer pool's eviction policy, for instance, now has to know whether a page is *safe* to flush, not just whether it's dirty).

### 2. Motivating example: the bank-transfer race (4:34–8:22)
A simple bank application: read account A's balance, check client-side that it's ≥ the transfer amount, pay the amount to account B, write A's new (reduced) balance back. Two concrete failure scenarios motivate everything that follows:
1. **Crash mid-transaction**: the system crashes after the money is sent to B but before A's new balance is written — what should A's final balance be on restart?
2. **Concurrent identical transactions**: two roommates sharing one account both run the identical transfer logic at the same instant. Both read the starting balance ($100), both independently compute the same new balance ($75) after paying out $25 each, and both write $75 back — silently losing one $25 deduction (the true answer should be $50). This is a concrete instance of the **lost update** anomaly, worked out from first principles before the lecture names it formally in §7.

These two problems — crash safety and concurrent-write safety — define the scope of the next several lectures: *protocols*, the mechanisms a database implements to prevent both from corrupting state.

### 3. Strawman solution #1: one transaction at a time, with shadow paging (8:22–12:29)
The simplest possible fix: allow only one transaction to execute at a time (a single queue), and have that transaction make *copies* of the pages it touches rather than modifying originals in place; on commit, atomically flip a pointer/page-directory entry to point at the new copies; on abort or crash, just discard the uncommitted copies. This is **shadow paging** (IBM, 1970s — the same era Jim Gray's foundational transaction-processing work comes from). It is correct and safe (the atomic pointer-flip is the only moment that needs to be indivisible), but **not performant**: it serializes all transactions through one worker and typically must copy whole pages, killing parallelism. Historical notes: IBM itself abandoned shadow paging when it built DB2 (replacing it with write-ahead logging); SQLite still offers it as an optional mode; LMDB and (per Pavlo) early CouchDB and the old Tokyo Cabinet key-value store use(d) it by design, trading slower normal-case runtime for near-instant crash recovery — exactly the tradeoff a 1970s Puerto Rican power-utility database system reportedly made deliberately, since frequent power outages made fast *recovery* more valuable than fast *runtime*.

### 4. ACID, defined precisely (12:29–21:55)
The real goal is to let **multiple transactions execute simultaneously** for better hardware utilization and responsiveness, while still guaranteeing correctness. ACID is the correctness contract:
- **Atomicity** — all of a transaction's operations happen, or none do; no partial transactions. A transaction ends by `commit` (apply changes) or `abort`/`rollback` (undo everything, as if it never ran); every single SQL statement is implicitly its own transaction unless `autocommit` is disabled.
- **Consistency** — if the database satisfies all integrity constraints before a transaction and the transaction itself only performs consistent operations, the database remains consistent after it commits. Constraints (e.g., `CHECK age >= 0`, `NOT NULL`) are told to the system by the application (`CREATE TABLE` constraints) — the database cannot infer domain meaning on its own. (Pavlo flags this is easiest to motivate with distributed systems, previewed briefly via **eventual consistency**: two replicas of the same data may temporarily disagree after a commit on one of them, a tradeoff many 2000s-era systems made and have since walked back — covered properly in Lecture 23.)
- **Isolation** — a transaction executes *as if* it were the only transaction running, even though it isn't; it cannot observe uncommitted intermediate state from other concurrently running transactions. This is the lecture's main focus for the rest of the class, because it's the one property that genuinely requires a nontrivial algorithm (a *protocol*) to enforce under concurrency.
- **Durability** — once a transaction commits, its changes survive any subsequent crash (OS crash, power loss) short of total physical destruction of the storage medium (which requires replication, a distributed-systems topic deferred to later in the course).
- A brief aside: ACID's acronym was coined in the 1980s by Andreas Reuter and Theo Härder, who (per course lore Pavlo repeats, not independently verified here) picked "consistency" partly to make the acronym spell a word at all.

### 5. Ensuring atomicity and durability: logging vs. shadow paging, in depth (21:55–37:52)
Two broad techniques guarantee that a transaction's effects are all-or-nothing and durable:
- **Logging (write-ahead logging, the dominant real-world approach)**: the system keeps an ordered ledger of every operation a transaction performs, recording both **undo information** (how to reverse a change) and **redo information** (how to reapply it). Two logging granularities: **physical/physiological logging** (byte-level diffs of the actual data change — "like a diff in git") and **logical logging** (recording the *query itself*, replayed by re-execution on recovery — slower to replay per-operation but sometimes net-faster if the original operation was itself expensive). The name "**write-ahead**" log specifically refers to the ordering guarantee: the log record describing a page's modification must reach disk *before* the modified (dirty) page itself is flushed — this single ordering rule is what makes crash recovery correct. A transaction is considered durably committed the instant its commit record lands on disk in the log, even if the application never receives the acknowledgment (the system crashing right after writing that commit record still means the transaction committed — it's the application's job to later determine whether it actually went through). Retaining logs indefinitely (sometimes 7+ years for regulated financial systems) is a secondary but real-world-significant use of this same mechanism. Full crash-recovery mechanics (checkpointing, the "fuzzy checkpoint" problem of transactions spanning a checkpoint boundary, and IBM's 1992 **ARIES** algorithm — Pavlo calls its 75-page paper "the bible" for single-node crash safety) are explicitly deferred to a later, dedicated lecture.
- **Shadow paging (from §3)**: faster crash recovery (just discard uncommitted shadow copies) but slower normal-case runtime (must copy pages before mutating them) — the opposite tradeoff profile from logging. Because most systems care far more about normal-case throughput than about rare crash-recovery latency, **write-ahead logging is the dominant choice** in virtually all modern production systems; shadow paging survives mainly in niche/legacy systems (SQLite's optional mode, LMDB, older CouchDB/Tokyo Cabinet).

### 6. Enforcing consistency: integrity constraints (37:52–40:59)
Consistency constraints (not-null, check constraints, foreign keys) must be declared explicitly by the application via DDL — the database has no innate understanding that "age" must be non-negative; it only knows it's storing an integer. The database's job is purely mechanical: refuse to let any transaction commit a state that violates a declared constraint. This section also previews **eventual consistency** as a deliberately weaker distributed-systems guarantee (a committed write on one replica may not be immediately visible on another), framed as a 2000s-era Google-driven trend that the industry has since largely reversed, as discussed further in §10.

### 7. Isolation, interleaving, and pessimistic vs. optimistic protocols (40:59–44:00)
Isolation means a transaction behaves as though it has sole access to the database, even when the system is actually interleaving many transactions' operations for better parallelism — this fiction is what makes application programming tractable (a developer never has to reason about concurrent interference). The mechanism that provides this illusion is called a **concurrency control protocol**; its job is to decide which transaction can run when, what data it may read/write, and whether it is allowed to commit. Two broad protocol philosophies, which recur throughout the rest of the concurrency-control unit:
- **Pessimistic** — assume conflicts will happen; proactively block operations that could cause one (e.g., via locks).
- **Optimistic** — assume conflicts are rare; let transactions run freely and check for violations only at commit time, rolling back if something went wrong.

### 8. Serial equivalence: what makes an interleaved schedule "correct" (44:00–54:40)
Worked example: two bank accounts A and B, each starting with $1,000. T1 transfers $100 from A to B; T2 applies 6% interest to both accounts. The database is free to execute T1 and T2 in *either* order (T1-then-T2, or T2-then-T1) — **arrival order at the system does not have to be preserved**, because the system is allowed to reorder transactions for better scheduling as long as the result is equivalent to *some* serial order. (The lecture explicitly names the opposite, stricter guarantee — **strict/external consistency**, where commit order must match real-world submission order — as something almost no system provides; Google **Spanner** is cited as the rare exception.) Both valid serial orders happen to produce the same final combined total ($2,120 across A+B in this specific example), which the lecture uses as an intuitive (not formal) correctness check.

A **schedule** is the actual order in which operations from possibly-multiple transactions are physically executed (interleaved or not); a **serial schedule** has all of one transaction's operations finishing before the next transaction's operations begin. Two schedules are **equivalent** if they leave the database in the same final state. A schedule is **serializable** if it is equivalent to *some* serial schedule of the same transactions, even though its actual execution interleaved operations from multiple transactions.

A concrete *good* interleaving is traced: T1 reads A, stalls (e.g., waiting on disk I/O), T2 runs and stalls, T1 resumes and finishes, commits, then T2 resumes and finishes — net effect identical to serial T1-then-T2, because T1's two operations on A and B both still logically precede T2's corresponding operations. A concrete *bad* interleaving is also traced: T1 takes $100 out of A but stalls before putting it into B; T2 runs entirely (computing interest on both A and B, including the temporarily-short A) and commits; then T1 finally restores B. The result: $6 of interest goes uncomputed because T2 saw A missing its $100 mid-transfer — the combined total comes up short, and this schedule is equivalent to *no* serial ordering of T1 and T2. This is the lecture's informal, numbers-based way of previewing the formal anomaly categories in §9.

### 9. Conflicting operations, and the three "classic" anomalies (54:40–1:01:58)
Because the database only ever sees abstract read/write operations on objects — not high-level application semantics ("transfer," "compute interest") — correctness must be determined purely from the *pattern* of reads and writes. Two operations from different transactions **conflict** if they touch the same object and at least one is a write (read-read pairs never conflict — "who cares if you and I read the same thing"). The lecture names and works a concrete numeric example of each of three classic anomalies that a non-serializable interleaving can produce:
- **Read-write conflict ("unrepeatable read")**: T1 reads A (=$10); T2 reads A, writes A=$19, commits; T1 re-reads A and now gets $19 instead of the $10 it should see if it (as a single transaction) were running in isolation.
- **Write-read conflict ("dirty read")**: T1 reads A, writes A=$12; T2 reads A and sees the *uncommitted* $12, writes A=$14; T1 then aborts and rolls back — but T2 has already committed, having based its own write on a value that officially never happened.
- **Write-write conflict ("lost update")**: T1 writes A=$10; T2 (a "blind write," never reading A first) writes A=$19, then writes B="Bob"; T1 then writes B="Alice". Final state: A=$19, B="Alice" — a combination ($19, Alice) that *no* serial ordering of T1 and T2 could ever produce (serial order would give either ($10, Alice) or ($19, Bob)).
The lecture explicitly flags two further anomalies it does **not** cover in this lecture, scheduled for later weeks: **phantom reads** (a range scan re-run within the same transaction returns a different set of rows because another transaction inserted/deleted a row in that range in between — covered next class with locking-based prevention) and **write skew** (two transactions each read an overlapping, shared state and then make writes that are individually fine but jointly violate an invariant neither saw the other change — covered later, in the multi-version concurrency control lectures).

### 10. Conflict serializability and the precedence (dependency) graph algorithm (1:01:58–1:07:21)
Manually eyeballing every interleaving for a correctness violation "would be laborious... and it's not scalable," especially past two transactions. The lecture introduces a mechanical test. There are two formal notions of serializability:
- **Conflict serializability** — the practical, universally-implemented standard. Two schedules are **conflict equivalent** if they contain the same operations from the same transactions, and every pair of *conflicting* operations occurs in the same relative order in both. A schedule is conflict serializable if it is conflict equivalent to some serial schedule.
- **View serializability** — a strictly broader, more permissive notion (covered in §11) that requires understanding the application's actual intent, and which the lecture states no real system actually implements, despite being formally more general.

**The algorithm**: build a **precedence graph** (also called a dependency graph; Wikipedia's term) with one node per transaction in the schedule. Draw a directed edge Ti → Tj whenever some operation in Ti conflicts with, and occurs *earlier in the schedule* than, some operation in Tj. **If this graph has no cycle, the schedule is conflict serializable** (and a valid serial order can be recovered via topological sort — e.g., in a three-transaction example worked in the lecture, the graph is acyclic and reveals that the schedule is equivalent to T2 → T1 → T3, even though T1 physically called `begin` before T2, and T3 physically committed before T1). **If the graph has a cycle, the schedule is not conflict serializable** — demonstrated with a two-transaction example where T1 and T2 each read-then-write both A and B, producing conflicting edges in both directions (T1→T2 from a write-then-read pair, and T2→T1 from another write-then-read pair in the opposite direction), forming a 2-node cycle.

### 11. View serializability: a broader, impractical notion of correctness (1:07:21–1:12:14)
A schedule can have a cycle in its precedence graph (hence fail conflict serializability) yet *still* be semantically correct, if you know what the application actually cares about. Worked example: T1 moves $10 from A to B (read A, write A, read B, write B); T2 computes `sum = A + B` and reports it. This produces a cycle (T1's write-A conflicts with T2's read-A; T2's read-B conflicts with T1's write-B, in the opposite direction), so it fails conflict serializability. But if T2's actual goal is changed to counting *how many accounts have a non-negative balance* rather than summing exact totals, the specific values read no longer matter for correctness, and the same interleaving becomes acceptable — this is **view serializability**: a schedule is view serializable if it is *view equivalent* to some serial schedule (same transactions read "from" the same sources and produce the same final writes, without requiring every conflict to resolve in serial order). A second worked example (T1 reads and writes A; T2 and T3 do blind writes to A) shows a cycle between T1 and T2 under conflict serializability, yet the schedule is view serializable because the only thing anyone actually depends on is that T3's write to A is the one left standing at the end — consistent with T3 writing last in a legitimate serial order (T2, T1, T3). **Why no real system implements view serializability**: checking it requires either statically analyzing application code (impractical) or asking a human what the application actually means by "correct" ("that's the worst," per Pavlo) — so every production system that claims to support "serializable" transactions is, in practice, implementing conflict serializability and simply calling it serializability.

### 12. The nested regions of schedule correctness, and closing remarks (1:12:14–1:20:45)
Visualized as nested regions: the (small) set of truly **serial schedules** sits inside the (larger) set of **conflict serializable schedules**, which sits inside the (larger still) set of **view serializable schedules**, which sits inside the full universe of all possible schedules (most of which are simply incorrect). Because conflict serializability is strictly more restrictive than view serializability, using it as the real-world correctness bar necessarily disallows some interleavings that are *actually* fine — a real cost paid for having something mechanically checkable at all. A student's question about letting the application hint at acceptable interleavings surfaces two real-world escape hatches the lecture names explicitly: **deterministic/"optimistic execution" databases** (the lecture cites AWS's Amazon Aurora/era systems and the now-defunct startup **Fauna**) that run a transaction in a dry-run "pretend mode" first and only commit if replaying it produces the same result, and **escrow transactions**, a high-level application pattern (illustrated with the real 2024 Ticketmaster/Taylor Swift ticketing outage) where a fixed resource pool (e.g., concert seats) is pre-partitioned across regions (East Coast gets 50 seats, West Coast gets 50) so that each region can sell independently without cross-region coordination until a partition is exhausted. No general-purpose system natively inspects stored-procedure logic to automatically infer safe interleavings this way.

The lecture closes on a historical/industry retrospective: **NoSQL systems of the 2010s (MongoDB, Cassandra) explicitly rejected transactions and the relational model**, arguing (not unreasonably, given how hard this material is to implement correctly) that transactions weren't worth the engineering cost — a position the industry broadly reversed once "random JavaScript programmers" proved unable to safely reason about inconsistent state themselves. **Google's Bigtable** (2006 paper) is named as the most influential driver of the "transactions are a bad idea" era — until Google's own **Spanner** (2012 paper) quietly re-added full ACID transactions, with the paper's own text admitted as preferring to let "application programmers... deal with performance problems due to overuse of transactions... rather than coding around the lack of transactions." Next lecture: the actual runtime enforcement mechanism (two-phase locking) and the real, relaxed **isolation levels** (as opposed to the on/off serializable-or-not framing used throughout today) that production systems actually expose.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| ACID | Atomicity, Consistency, Isolation, Durability — the correctness contract for a transaction |
| Atomicity | All of a transaction's operations happen, or none do |
| Isolation | A transaction behaves as if it were the only one running, even under concurrency |
| Durability | A committed transaction's changes survive any subsequent crash |
| Write-ahead logging (WAL) | Log record of a change reaches disk before the modified page itself does; dominant atomicity/durability mechanism |
| Shadow paging | Copy-on-write pages + atomic pointer flip on commit; fast recovery, slow runtime |
| Schedule | The actual (possibly interleaved) order operations from one or more transactions execute in |
| Serial schedule | A schedule where one transaction's operations all finish before the next one's begin |
| Equivalent schedules | Two schedules that leave the database in the same final state |
| Serializable schedule | A schedule equivalent to some serial schedule of the same transactions |
| Conflict | Two operations, in different transactions, on the same object, at least one a write |
| Conflict serializability | Same conflicting-operation order as some serial schedule; the practical, implemented standard |
| View serializability | Broader, semantics-aware notion of correctness; provably more general but practically unimplementable |
| Precedence (dependency) graph | One node per transaction; edge Ti→Tj if a conflicting operation in Ti precedes one in Tj |
| Cycle test | No cycle in the precedence graph ⇔ conflict serializable |
| Dirty read | Write-read conflict: reading another transaction's uncommitted write |
| Unrepeatable read | Read-write conflict: re-reading the same object gives a different value within one transaction |
| Lost update | Write-write conflict: one transaction's write silently overwrites another's, losing data |
| Phantom read | A repeated range scan returns a different row set due to a concurrent insert/delete (covered next lecture) |
| Write skew | Two transactions each read overlapping state and jointly violate an invariant via separate writes (covered later, MVCC lectures) |
| Pessimistic protocol | Proactively block operations that could conflict |
| Optimistic protocol | Allow free execution; detect/resolve conflicts only at commit |
| Escrow transaction | Pre-partition a shared resource pool across regions so writes don't need cross-region coordination |

## Explain it simply (the Feynman test)
Imagine ten people sharing one shared notebook that tracks everyone's savings. If only one person is allowed to touch the notebook at a time — write down their change, close the notebook, then the next person opens it — nothing ever goes wrong, but everyone has to wait in a long line. That's the "one transaction at a time" strawman from §3: perfectly safe, painfully slow.

Now imagine letting several people scribble in the notebook at the same time, as long as we can later prove that whatever mess of scribbles ended up on the page could have been produced by *some* order of people taking turns one at a time — even if that's not actually the order they really wrote in. That's **serializability**: we don't care about the real physical order, only that there exists *some* fair, one-at-a-time story that explains the final page.

How do we check that fairly, without reading everyone's mind about what they *meant* to write? We look only at *collisions*: did two people touch the same line, and was at least one of them erasing/rewriting it? If Alice's eraser-mark on line 3 happened before Bob's pencil-mark on line 3, draw an arrow Alice→Bob. Do this for every collision in the whole notebook. If you can draw all those arrows and never loop back on yourself (no cycle), congratulations — there's a valid "take turns" story, and the scribbling was fine. If the arrows ever form a loop (Alice had to go before Bob, but Bob also had to go before Alice), that's a logical contradiction — no "fair take-turns" story can explain what's on the page, so it's broken.

**Dirty read, unrepeatable read, lost update — in one breath each**: a dirty read is trusting your coworker's rough draft before they've actually signed off on it (and then they change their mind and tear the page out); an unrepeatable read is checking your bank balance twice in one phone call and getting two different numbers because someone else quietly changed it between your two checks; a lost update is two people editing the same shared spreadsheet cell at once, where the second save completely erases the first person's edit instead of combining them.

## First-principles breakdown

**Claim examined**: "Conflict serializability is checkable via a precedence-graph cycle test — no cycle means serializable."

1. **Plain restatement**: whether an interleaved schedule is safe reduces entirely to whether you can arrange its transactions into *some* linear (one-at-a-time) order without contradicting any observed read/write collision.
2. **Decomposition into ground truths**: (a) a *serial* schedule trivially imposes a strict total order on its transactions — transaction Ti entirely precedes Tj or vice versa, for every pair. (b) The *only* thing that can distinguish one valid serial order from another, from the database's point of view, is which operations *conflict* — non-conflicting operations (e.g., two reads, or any operations on disjoint objects) can be reordered freely without changing the final state, by definition of what "conflict" even means. (c) Therefore, a schedule is consistent with *some* serial order if and only if its conflicts impose a consistent (acyclic) partial order on the transactions — this is precisely what graph theory calls a **topological sort**: a DAG always has at least one valid total ordering consistent with all its edges, and a graph with a cycle never does, because a cycle is a direct logical contradiction (Ti must come before Tj, and Tj must come before Ti).
3. **Empirical vs. asserted**: the lecture's own worked three-transaction example (§10) is direct evidence this isn't just assertion — the specific edges derived purely from conflicting reads/writes (ignoring transaction *arrival* order entirely) mechanically reconstruct a valid serial order (T2→T1→T3) that the lecture didn't state in advance; the graph *computes* the correct answer rather than merely confirming an answer already known by inspection.
4. **Rebuilt plainly**: conflict serializability is really just "is this a DAG?" dressed up in database vocabulary — the precedence graph is a direct encoding of the only kind of dependency that can possibly matter (conflicting operation order), and the cycle test is just the standard necessary-and-sufficient condition for a DAG to admit a topological sort.
5. **Boundary this reveals**: the entire test's correctness rests on the claim in (b) — that non-conflicting operations truly never affect the final database state regardless of their relative order. This is exactly where **view serializability** (§11) lives: it is the set of schedules where that assumption is *too conservative* — some conflicting-looking operations (like two blind overwrites of the same object where only the final value is ever read) genuinely don't matter to the application's actual correctness criterion, even though the mechanical conflict definition flags them. The cycle test is sound (never approves something wrong) but not complete (it rejects some schedules that are, by the application's own real semantics, perfectly fine) — which is exactly the gap the lecture says no real system can close, because closing it requires knowing the application's intent, not just its read/write pattern.

## Visual representation

### Precedence graph with a cycle (the two-transaction example, §10)
```mermaid
flowchart LR
    T1((T1: R(A), W(A), R(B), W(B)))
    T2((T2: R(A), W(A), R(B), W(B)))

    T1 -->|"W(A) in T1 before R(A) in T2"| T2
    T2 -->|"W(B) in T2 before R(B) in T1"| T1

    style T1 fill:#333,color:#fff
    style T2 fill:#900,color:#fff
```
A cycle between T1 and T2 is a direct contradiction: T1 must logically precede T2 (because of the A-conflict) *and* T2 must logically precede T1 (because of the B-conflict) — no serial order can satisfy both, so this schedule is **not conflict serializable**.

### Anomaly timeline: the "bad interleaving" lost-interest bug (§8)
```mermaid
flowchart TD
    subgraph Timeline["Time →"]
        direction LR
        A1["T1: R(A)=1000\n(begins transfer)"] --> A2["T1: W(A)=900\n($100 taken out)"]
        A2 -.->|"T1 stalls before\nputting $100 into B"| B1
        B1["T2: R(A)=900\n(sees A short by $100)"] --> B2["T2: W(A)=954\n(+6% on wrong base)"]
        B2 --> B3["T2: R(B)=1000, W(B)=1060\n(+6% interest)"]
        B3 --> B4["T2 commits"]
        B4 -.-> A3
        A3["T1 resumes:\nW(B)=1160\n($100 finally arrives)"] --> A4["T1 commits"]
    end
    A4 --> RESULT["Final: A=954, B=1160\nTotal = 2114 — $6 short of\nthe correct 2120"]
    style B2 fill:#900,color:#fff
    style RESULT fill:#900,color:#fff
```
The $6 of interest silently disappears because T2 computed interest on A while $100 was "in flight" between accounts — a concrete numeric trace of the read-write conflict anomaly, matching the lecture's own narrated example at 51:17–51:42.

## Worked example — built directly in your vault
Built `Examples/Lecture17-precedence-graph.py`: a runnable, from-scratch precedence-graph builder and cycle detector. It represents a schedule as an ordered list of `(transaction_id, operation, object)` tuples (exactly the abstract read/write-on-objects model the lecture insists on using, §4), derives every conflicting operation pair per the lecture's definition (same object, at least one write, different transactions), builds the directed graph with an edge for every conflict where the earlier operation's transaction precedes the later operation's transaction, and runs a DFS-based cycle detector. It replays both of the lecture's own worked examples — the 3-transaction acyclic case from §10 (confirming the recovered order is `T2 → T1 → T3`) and the 2-transaction cyclic case from §10 (confirming a cycle is detected) — and includes `assert`-based self-checks for both expected outcomes, so you can verify by hand which edges should exist before running it.

## Real-world implementation guide
You will almost never write a concurrency-control protocol yourself, but this lecture explains exactly what `SERIALIZABLE` actually means — and doesn't mean — the next time you set an isolation level in Postgres, MySQL, or Oracle:
1. **Know that "SERIALIZABLE" in most systems means conflict serializable, not view serializable.** Per §11, no production system checks view serializability because doing so would require understanding your application's semantics. If your system claims full serializability, it is giving you the *stricter*, sound-but-incomplete guarantee — it may still reject (via blocking or abort) some interleavings that would actually have been fine for your specific business logic.
2. **Treat "my ORM/driver silently wrapped my single query in a transaction" as the default, not the exception** (§4: autocommit). Every individual statement already runs inside an implicit transaction unless you've explicitly disabled autocommit — know which mode your connection pool/driver uses before reasoning about isolation bugs.
3. **When you see a lost-update, dirty-read, or unrepeatable-read bug in production, name the exact conflict pattern (§9) before reaching for a fix.** A lost update (two concurrent read-modify-writes stomping each other) is usually fixed with an atomic increment, a `SELECT ... FOR UPDATE`, or an optimistic version-check column — not by "just adding a retry," which treats the symptom, not the conflict.
4. **If you're building a system with a hard, non-negotiable shared-resource constraint under extreme write concurrency** (ticket sales, inventory counts, rate limits), consider the **escrow transaction** pattern from §12 (pre-partition the resource across shards/regions) rather than relying on a single hot row's locking to survive a flash-sale spike — this is the real, named root cause behind more than one famous high-profile ticketing-site outage.
5. **Don't assume "SERIALIZABLE" is free.** Per the lecture's broader framing (and confirmed by the community research below), the strongest isolation levels are also the ones most likely to force your application to implement retry logic for serialization failures — budget for that from the start rather than discovering it in production.

Checklist for this week:
- [ ] Find one place in your own codebase where a read-modify-write sequence (read a counter/balance, compute a new value, write it back) runs without an explicit lock or atomic operation, and classify which of the three §9 anomalies it's exposed to.
- [ ] Check what isolation level your production database's connection pool actually defaults to (Postgres: `READ COMMITTED`; MySQL/InnoDB: `REPEATABLE READ`) — don't assume it matches the SQL standard's nominal definition of that level (see community research below).
- [ ] Run `Examples/Lecture17-precedence-graph.py`, then hand-construct one additional 3-transaction schedule of your own and predict (before running) whether its precedence graph has a cycle.

## What the source doesn't tell you — community perspective (2026)
- **PostgreSQL's `REPEATABLE READ` is not the SQL standard's `REPEATABLE READ` — it's snapshot isolation, and it does *not* prevent write skew.** The lecture mentions write skew only in passing as a later-lecture topic, but the detail matters immediately for anyone using Postgres today: Postgres implements `REPEATABLE READ` as a single consistent snapshot taken at the transaction's first statement, which happens to also block phantom reads (stricter than the ANSI standard requires at that level) — but it still permits write skew, a serialization anomaly where two transactions each read an overlapping shared state and make writes that are individually valid but jointly violate an invariant. Only Postgres's actual `SERIALIZABLE` level (built on Serializable Snapshot Isolation, SSI) catches this, by aborting one transaction with a serialization-failure error your application must be prepared to retry. *(Source: [PostgreSQL docs — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html); [PostgreSQL wiki — SSI](https://wiki.postgresql.org/wiki/SSI))*
- **MySQL/InnoDB's default `REPEATABLE READ` prevents phantom reads through a completely different, non-MVCC-only mechanism than Postgres: gap locks and next-key locks.** Where the lecture's abstract model only distinguishes read/write conflicts on existing objects, real range queries introduce a mechanism the lecture defers to "next class" (phantoms) — InnoDB's default isolation level locks not just the matching index rows but the *gaps* between them, specifically to block concurrent inserts that would otherwise materialize as phantom rows on a repeated range scan. This is a real, load-bearing implementation detail that can cause surprising deadlocks under concurrent inserts, and switching to `READ COMMITTED` disables gap locking entirely (trading phantom-read protection for less lock contention) — a concrete illustration of the isolation-level-vs-performance tradeoff the lecture only discusses abstractly (pessimistic vs. optimistic, §7). *(Source: [MySQL 8.4 Reference Manual — InnoDB Locking](https://dev.mysql.com/doc/refman/8.2/en/innodb-locking.html); [MySQL Reference Manual — Transaction Isolation Levels](https://dev.mysql.com/doc/refman/9.7/en/innodb-transaction-isolation-levels.html))*
- **The "SERIALIZABLE-in-name-only" problem the lecture gestures at (Oracle, and Postgres's own historically-fixed bug) is a recognized, named pattern across the industry, not a one-off anecdote.** Community analysis of isolation levels across Postgres, MySQL, SQL Server, and Oracle converges on the same conclusion the lecture states bluntly ("Oracle does this... you actually get a lower level than serializable"): Oracle's own `SERIALIZABLE` level is implemented as snapshot isolation, not true serializability, which means it is vulnerable to exactly the write-skew anomaly described above — a system can advertise the strongest isolation-level *name* while actually providing a formally weaker guarantee, and distinguishing the two requires knowing the specific mechanism (locking vs. MVCC-snapshot vs. SSI) each vendor actually ships. *(Source: ["Transactions, Serializability, and Isolation Levels"](https://notes.elimelt.com/systems/databases/transactions-serializability-isolation); ["The Anomaly That Requires Serializable Isolation"](https://abstractalgorithms.hashnode.dev/write-skew-database-anomaly))*

## Deeper commentary — how this applies to your setup specifically
Given your background running production workloads against Oracle, MongoDB, and Spring/JPA, the single most transferable idea from this lecture is: **never trust an isolation-level *name* without checking what it actually implements on your specific database.** The lecture's own throwaway line about Oracle's `SERIALIZABLE` being "a lower level than serializable" is not a historical curiosity — it is the exact same gap documented today between Postgres's/MySQL's/Oracle's respective `REPEATABLE READ` and `SERIALIZABLE` levels and the SQL standard's nominal definitions of those names (see community research above). If you've ever reasoned about JPA's `@Transactional(isolation = Isolation.SERIALIZABLE)` assuming it gives you the textbook guarantee this lecture builds up to, the real answer depends entirely on which database is underneath — Postgres gives you real SSI-based serializability (with retry-on-failure obligations your application code must handle), while other systems historically have not. Separately, MongoDB's own multi-document transaction support (added in version 4.0, specifically in the post-2017 era the lecture's closing NoSQL retrospective describes) is a direct instance of the industry U-turn the lecture narrates — worth keeping in mind that "NoSQL doesn't support real transactions" is now an outdated assumption for any MongoDB deployment you touch going forward.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before Lecture 18 (Two-Phase Locking), be able to state from memory why conflict serializability is checkable via a graph cycle test while view serializability is not, and why that gap is the entire reason real systems only implement the former.
- [ ] Audit one read-modify-write code path in your own stack and classify its exposure to dirty read / unrepeatable read / lost update, per the Real-world implementation guide checklist above.
- [ ] Run `Examples/Lecture17-precedence-graph.py` and hand-construct one new 3+ transaction schedule, predicting the cycle/no-cycle result before running it.

## Questions / things to decide for your own vault
- Whether to build a short standing note cataloguing the actual isolation-level semantics (not just the nominal SQL-standard names) of every database you personally operate (Oracle, MongoDB, Postgres) at work, since this lecture and the community research above only establish that the gap exists, not a full per-system reference.
- Whether a future lecture's dedicated phantom-read and write-skew material (explicitly deferred here to Lecture 18 and the MVCC lectures) should get a forward cross-link added back into this note once those lectures are built.

## Practice
- Exercises: [[Lecture 17 - Exercises]] · Answers: [[Lecture 17 - Exercises - Answers]]
- Quiz: [[Lecture 17 - Quiz]] · Answers: [[Lecture 17 - Quiz - Answers]]
- First-principles assignments: [[Lecture 17 - First-Principles Assignments]] · Answers: [[Lecture 17 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture17` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [PostgreSQL docs — Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) — confirms Postgres's actual `REPEATABLE READ`/`SERIALIZABLE` semantics vs. the SQL standard's nominal definitions
- [PostgreSQL wiki — Serializable Snapshot Isolation (SSI)](https://wiki.postgresql.org/wiki/SSI) — the write-skew anomaly and how SSI detects it, extending the lecture's deferred write-skew mention
- [MySQL 8.4 Reference Manual — InnoDB Locking](https://dev.mysql.com/doc/refman/8.2/en/innodb-locking.html) — gap locks and next-key locks, InnoDB's real phantom-read prevention mechanism
- [MySQL Reference Manual — InnoDB Transaction Isolation Levels](https://dev.mysql.com/doc/refman/9.7/en/innodb-transaction-isolation-levels.html) — MySQL's default isolation level and its concrete locking behavior
- ["Transactions, Serializability, and Isolation Levels" — Elijah's Notes](https://notes.elimelt.com/systems/databases/transactions-serializability-isolation) — cross-system comparison of how Postgres, MySQL, and Oracle each diverge from the ANSI SQL isolation-level table

## Footnotes
[^1]: Härder, Theo; Reuter, Andreas. "Principles of Transaction-Oriented Database Recovery." ACM Computing Surveys, 1983 — the paper that coined the ACID acronym, referenced via the lecture's aside at ~21:09–21:41.
[^2]: Gray, Jim; Reuter, Andreas. *Transaction Processing: Concepts and Techniques.* Morgan Kaufmann, 1992 — the foundational transaction-processing reference Pavlo credits throughout for shadow paging and early transaction concepts, at ~11:43–11:52.
[^3]: Mohan, C., et al. "ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging." ACM TODS, 1992 — the write-ahead-logging recovery algorithm named explicitly at ~37:26–37:42 as the subject of a later dedicated lecture.
[^4]: Corbett, James C., et al. "Spanner: Google's Globally-Distributed Database." OSDI 2012 — the paper quoted directly at ~1:19:02–1:19:30 regarding Google's reversal on transactions.

## Claude's pick — what I'd flag as most important
- The precedence-graph cycle test (§10, and the first-principles breakdown above) is the single most reusable idea in this lecture: it reduces an abstract correctness question ("is this interleaving safe?") to a concrete, mechanical graph-theory check, and it's worth being able to derive and run by hand on a fresh schedule without looking anything up.
- The conflict-serializability-vs-view-serializability gap (§11) is worth internalizing precisely because it explains *why* every production "SERIALIZABLE" isolation level is stricter than it theoretically needs to be — it's not a limitation of database engineering, it's a fundamental limitation of what's mechanically checkable without reading the application's mind.
- The closing NoSQL-to-Spanner retrospective (§12) is the most concretely useful "so what" in the lecture for anyone doing real backend work today: it's a direct, named historical argument against ever repeating the 2010s-era assumption that transactions are an optional feature you can skip for performance.

## Related
- Previous: [[Lecture 16 - Query Optimization Part 2]]
- Next: [[Lecture 18 - Transactions with Two-Phase Locking]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
