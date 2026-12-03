---
title: "Chapter 8 — Transactions"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 8
tags: [book-notes, transactions, acid, isolation, ddia]
status: done
---

# Chapter 8 — Transactions

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition — Martin Kleppmann & Chris Riccomini. Chapter 8: "Transactions." Source: the user's uploaded file.

> [!summary] One-line takeaway
> A transaction lets an application group several reads and writes into one logical operation and trust the database to make it all-or-nothing (atomicity) and to hide the effects of other concurrently running transactions (isolation); but most real databases trade away the strongest form of isolation, serializability, for performance, which opens the door to several specific, nameable race conditions you have to understand and defend against yourself.

## Prerequisite concepts (read this first if you are new to this topic)

If you have never used database transactions before, keep these four ideas in mind:

- **Concurrent requests.** A web server rarely handles one user at a time. Two users (or two background jobs) can run queries against the *exact same* database tables in overlapping milliseconds.
- **Commit vs. abort (rollback).** A transaction is like a shopping cart: you add a few changes, and either click **Commit** (save all of them permanently) or **Abort/Rollback** (throw away every change in the cart so it is as if you never started).
- **Lock.** A temporary "do not touch" sign the database puts on a row while one transaction is modifying it, so another transaction does not overwrite it mid-way.
- **Invariant.** A rule about your data that must *always* stay true (for example, "an account balance must never go below $0" or "at least one doctor must be on call").

## Why this chapter matters

Chapter 7 (Sharding) showed how to split data across nodes to scale. This chapter asks: once many clients can read and write that data concurrently, and faults can strike mid-operation, how do you keep the data correct? Transactions are the primary tool the database world built to answer that. The chapter's distributed-transaction material (two-phase commit) also sets up Chapter 9's exploration of why distributed coordination is so fragile, and Chapter 10's consensus-based fixes.

## Direct quotes from the book

> [!quote] On why transactions exist
> "A transaction is a way for an application to group several reads and writes together into a logical unit. Conceptually, all the reads and writes in a transaction are executed as one operation; either the entire transaction succeeds, resulting in a commit, or it fails, resulting in an abort or rollback."

> [!quote] On ACID consistency being different from the other letters
> "In the context of ACID, consistency refers to an application-specific notion of the database being in a 'good state' ... the C in ACID often depends on how the application uses the database and is not a property of the database alone."

> [!quote] On why "ACID compliant" is close to meaningless marketing
> "Today, when a system claims to be 'ACID compliant,' it's unclear what guarantees you can actually expect. 'ACID' has unfortunately become mostly a marketing term."

> [!quote] On the defining risk of weak isolation
> "A transaction reads something, makes a decision based on the value it saw, and writes the decision to the database. However, by the time the write is made, the premise of the decision is no longer true. Only serializable isolation prevents this anomaly." (describing write skew, [^38])

> [!quote] On the two "points of no return" in two-phase commit
> "The protocol contains two crucial 'points of no return': when a participant votes yes, it promises that it will definitely be able to commit later (although the coordinator may still choose to abort); and once the coordinator decides, that decision is irrevocable. Those promises ensure the atomicity of 2PC."

## The chapter in full (so you never need to re-read it)

### The case for transactions

Data systems can fail in many ways: hardware or software crashes mid-write, the application crashes mid-operation, the network cuts a client off from the database, two clients overwrite each other's changes, a client reads a half-updated record, or race conditions between clients cause surprising bugs. For 50 years, since IBM System R introduced the style in 1975, transactions have been the standard mechanism for hiding these faults from application code: group several reads and writes together, and let the database guarantee either all of them happen or none do. The late-2000s NoSQL movement briefly popularized the idea that transactions were inherently unscalable, but "NewSQL" systems (CockroachDB, TiDB, Spanner, FoundationDB, YugabyteDB) have since shown that transactional systems can scale to large data volumes by combining sharding with consensus protocols (Chapter 10). Still, not every application needs transactions — simple access patterns (e.g. reading and writing a single record) can often manage without them.

### The meaning of ACID

ACID — atomicity, consistency, isolation, durability — was coined in 1983 by Theo Härder and Andreas Reuter to give fault-tolerance terminology some precision. In practice, no two databases implement it identically, and the term has become mostly marketing. Systems that don't meet ACID criteria are sometimes labeled BASE (basically available, soft state, eventual consistency), a term the book calls "even more vague" than ACID, really just meaning "not ACID."

- **Atomicity** is not about concurrency (that's isolation's job). It describes what happens if a client's multi-write transaction is interrupted by a fault partway through: the database must discard or undo whatever writes it already made, so that a retried transaction can't accidentally double-apply partial work. The book suggests "abortability" would have been the more accurate word.
- **Consistency** is "terribly overloaded" — the book lists five distinct meanings used across the field (replica consistency, a consistent snapshot, consistent hashing, CAP-theorem consistency meaning linearizability, and ACID consistency). ACID consistency specifically means an application-defined invariant (e.g. "credits and debits must balance") that must hold before and after every transaction, even if briefly violated mid-transaction. The database can only enforce invariants you declare as schema constraints (foreign keys, uniqueness, check constraints); anything more complex is the application's own responsibility.
- **Isolation** means concurrently executing transactions can't step on each other's toes. The gold-standard formalization is serializability: each transaction behaves as if it's the only one running, and the result after all commits matches some serial (one-at-a-time) ordering, even though execution was concurrent. Serializability has a real performance cost, so many databases — even Oracle's own "serializable" mode — actually implement the weaker snapshot isolation instead.
- **Durability** means that once a transaction commits, its data survives crashes. On a single node this usually means writing to nonvolatile storage via `fsync` and a write-ahead log. In a replicated system it can also mean the write has reached enough replicas. The book is blunt that "perfect durability does not exist": SSDs can silently lose data within weeks of being powered off if worn out, `fsync` itself has had real correctness bugs (PostgreSQL used it incorrectly for over 20 years), disk firmware has bugs, filesystem/storage-engine interactions can corrupt files, and a correlated fault (power outage, a crash-triggering bug hitting every replica with the same input) can take out all copies at once. One study found 30-80% of SSDs develop at least one bad block within four years. The only real strategy is combining several imperfect risk-reduction techniques (disk, replication, backups) rather than trusting any one.

### Single-object vs. multi-object operations

Multi-object transactions are needed whenever several pieces of data must stay in sync — e.g. a foreign key reference, a denormalized counter next to the data it counts, or a secondary index that must match its primary data. In relational databases, a transaction is usually scoped to a client's TCP connection, bounded by `BEGIN TRANSACTION` and `COMMIT`. Many nonrelational databases lack this grouping entirely: even a multi-key API call can succeed for some keys and fail for others. Storage engines almost universally still guarantee atomicity and isolation for a *single* object/key on one node (via a crash-recovery log and a per-object lock), and some add atomic operations like increment or conditional write (compare-and-set) that remove the need for a read-modify-write cycle — but these single-object guarantees are not the same as a full multi-object transaction.

Error handling matters here too: ACID systems would rather abort a transaction entirely than let it remain half-finished, but retrying an aborted transaction isn't free of pitfalls — a successful commit whose acknowledgment was lost in the network will be retried and double-applied unless there's app-level deduplication; retrying under overload makes the problem worse (handle with backoff and separating overload errors); only transient errors are worth retrying, not permanent ones like a constraint violation; and any side effect outside the database (like sending an email) can still happen even though the transaction itself aborted.

### Weak isolation levels

Running every transaction one at a time would trivially give you serializability, but it kills throughput, so real systems commonly offer weaker isolation levels that protect against *some* race conditions, not all. These aren't just academic concerns — weak isolation bugs have bankrupted a Bitcoin exchange, triggered financial audits, and corrupted customer data; attackers can also deliberately send bursts of concurrent requests to exploit these bugs.

**Read committed** is the most basic level (the default in Oracle, PostgreSQL, SQL Server). It gives two guarantees: no dirty reads (you never see another transaction's uncommitted writes) and no dirty writes (you never overwrite another transaction's uncommitted writes — the second write waits for the first transaction to finish). Dirty-write prevention is what stops the "car sale" anomaly (Figure 8-5): without it, one buyer could win the listing-table write while another wins the invoice-table write, splitting a single sale across two different buyers. Read committed is almost always implemented with per-row locks for writes, and for reads, by keeping the old and new value of a row side by side and only switching readers to the new value once it commits (an early form of what becomes MVCC). It does **not** prevent the lost-update race (two concurrent counter increments landing on the same final value, Figure 8-1), since by the time the second write happens, the first transaction has already committed — it's correct by read-committed's rules, just still wrong.

**Snapshot isolation** (sometimes called "repeatable read," confusingly — PostgreSQL uses that name for it, Oracle calls it "serializable", and MySQL's "repeatable read" means something weaker still) fixes read skew: the anomaly where a long-running read transaction sees the database at inconsistent points in time (Figure 8-6 — Aaliyah checks her $500 + $500 balance mid-transfer and briefly "loses" $100 that is simply in transit between her own two accounts). This matters not just for a user's web page but critically for backups (which can take hours and must not freeze half-old, half-new data) and analytical/integrity-check queries that scan the whole database. The idea: each transaction reads from a single consistent snapshot taken at its start, ignoring any later writes regardless of whether they've committed.

Snapshot isolation is almost always implemented via **multiversion concurrency control (MVCC)**: readers never block writers and writers never block readers, because instead of one current value per row, the database keeps several committed versions side by side. Each row gets an `inserted_by` and `deleted_by` field tagged with transaction IDs; an update is internally a delete-plus-insert (Figure 8-7). Visibility rules then decide, for a given reading transaction, which row versions are visible: writes by transactions still in-progress at the reader's start are ignored, writes by later-started transactions are ignored, writes by aborted transactions are ignored, and everything else is visible. A background garbage-collection process eventually reclaims old versions nobody can see anymore. Index implementations under MVCC typically have each index entry point at one row version, with per-version chaining to older/newer versions; some systems (CouchDB, Datomic, LMDB) instead use immutable, copy-on-write B-trees where every write creates a new tree root that *is* a consistent snapshot.

### Preventing lost updates

The lost-update problem (Figure 8-1: read-modify-write races like counter increments, appending to a JSON list, or two people saving a wiki page) has several standard fixes, roughly in order of preference:
1. **Atomic write operations** (`UPDATE ... SET value = value + 1`), the best option whenever your logic fits this shape — usually implemented via an exclusive object lock or by forcing execution onto a single thread.
2. **Explicit locking** (`SELECT ... FOR UPDATE`) when application-level logic (e.g. "is this chess move legal?") can't be expressed as a database-native atomic op.
3. **Automatic detection**, where the database itself notices a lost update at commit time and aborts the offending transaction (PostgreSQL's repeatable read, Oracle's serializable, and SQL Server's snapshot isolation all do this automatically; MySQL/InnoDB's repeatable read notably does not).
4. **Conditional writes (compare-and-set)**, an update that only takes effect if the row still matches a previously-read value or version number — the database analogue of a CPU's CAS instruction, sometimes called optimistic locking.
5. In **replicated** databases with multi-leader or leaderless replication, there is no single up-to-date copy to lock against, so the usual fallback is to let concurrent writes create conflicting sibling versions and merge them afterward — which only avoids lost updates cleanly if the merge is commutative (as with CRDTs); the common "last write wins" default is explicitly prone to losing updates.

### Write skew and phantoms

Write skew is subtler and harder to defend against than a lost update, because it involves **two different objects**, not the same object being overwritten twice. The canonical example (Figure 8-8): a hospital rule requires at least one of several on-call doctors at all times. Aaliyah and Bryce, both feeling unwell, each check "are at least 2 doctors on call?" under snapshot isolation, both see 2, both proceed to take themselves off call, both commit — and now zero doctors are on call. Neither transaction wrote to a row the other wrote to, so it's neither a dirty write nor a lost update, and critically, **none of the standard lost-update fixes reliably prevent it**: atomic single-object operations don't apply (two objects are involved), and automatic lost-update detection in PostgreSQL/MySQL/Oracle/SQL Server does not catch write skew either. Options that do work: explicit row locking of everything the decision depends on (`SELECT ... FOR UPDATE` on the rows you read, not just the row you write), a multi-row database constraint if your database supports one, or — as a last resort — true serializable isolation.

The chapter lists further real write-skew scenarios sharing the identical shape: a **meeting-room booking system** checking for overlapping bookings before inserting a new one (not safe under snapshot isolation — two concurrent bookings can both pass the check), a **multiplayer game** where a lock on one game piece doesn't stop two players from moving different pieces onto the same square, **claiming a unique username** (fixable with a uniqueness constraint, since that's a true single-object/single-value conflict), and **preventing double-spending** by summing a user's ledger entries (two concurrent spends can each independently see a positive balance and both commit, together pushing it negative).

The common pattern across all these: (1) a `SELECT` checks whether some condition holds, (2) the app decides how to proceed based on that result, (3) a write changes the very condition the `SELECT` just checked — if you repeated the `SELECT` after the write, you'd get a different answer. When this write adds a *new* row matching a search condition that previously matched zero rows, it's called a **phantom** — and `SELECT FOR UPDATE` is powerless against it, because there was no existing row to lock in the first place. One workaround, **materializing conflicts**, artificially creates a lock-able row (e.g. pre-creating a row per room per 15-minute time slot) purely so there's something to attach a lock to — the book calls this "ugly," hard to get right, and a last resort; serializable isolation is preferable wherever possible.

### Serializability

Given how hard weak isolation levels are to reason about (and how inconsistently different databases implement the "same" named level), the chapter's conclusion is blunt: just use serializable isolation if you can afford it. Three implementation strategies exist:

1. **Actual serial execution** — run one transaction at a time, on a single thread, so there's no concurrency to worry about by construction. This became newly feasible in the 2000s (VoltDB/H-Store, Redis, Datomic) once RAM became cheap enough to hold entire active datasets in memory and database designers recognized that OLTP transactions are typically short, so you don't need full concurrency to get good throughput, and long analytical queries can run separately on a snapshot. The catch: this model forbids interactive, human-paced, multi-round-trip transactions (an application can't sit there issuing one query at a time with network latency in between, because the single thread would starve). Instead, transactions must be submitted as whole **stored procedures** ahead of time, so they run start-to-finish without ever waiting on the network. Stored procedures earned a bad historical reputation (vendor-specific archaic languages, hard to version/test/debug, more dangerous since one database instance is shared by many app servers, a security risk in multitenant systems), but modern implementations use regular languages (VoltDB: Java/Groovy, Datomic: Java/Clojure, Redis: Lua, MongoDB: JavaScript) and, when data is in memory, can be genuinely fast. Scaling past one CPU core requires sharding so each transaction touches only one shard; cross-shard transactions are possible but far slower (VoltDB: ~1,000 cross-shard writes/sec, a hard ceiling that doesn't improve by adding machines).
2. **Two-phase locking (2PL)** was, for roughly 30 years, the *only* widely used way to get real serializability. It strengthens ordinary dirty-write locking: as long as nobody is writing, many transactions may read an object concurrently (shared lock), but the instant anyone wants to write, they need exclusive access, and that write will block any reader or writer already holding the object until the writer's transaction finishes. The name comes from two phases: a growing phase (acquiring locks while running) and a shrinking phase (releasing them all at commit/abort) — the two must never overlap. Performance is the big downside: a single long-running read (a backup, an analytical scan) takes a shared lock across an entire table, forcing all writers to wait, essentially making the database briefly unavailable for writes. Deadlocks are also more frequent than under weaker levels and require automatic detection-and-abort. A full serializable implementation under 2PL also needs **predicate locks** — locks not on existing rows, but on the abstract condition of a query (so a phantom insert that would match the predicate gets blocked too) — but predicate locks are slow to check against many in-flight transactions, so real databases approximate them with cheaper, coarser **index-range locks** (locking a whole index entry or range rather than the exact predicate; falls back to a full-table lock if no suitable index exists).
3. **Serializable snapshot isolation (SSI)**, first described in 2008, is the newest approach and the one the book is most enthusiastic about: it achieves full serializability at only a small performance cost relative to plain snapshot isolation (used in PostgreSQL's serializable level, SQL Server's Hekaton, HyPer, CockroachDB, FoundationDB, BadgerDB). Where 2PL is *pessimistic* (block first, ask questions never — "if anything might go wrong, wait"), SSI is *optimistic*: let every transaction run against its own consistent snapshot without blocking anyone, and only check for actual serialization violations at commit time, aborting (and forcing a retry of) any transaction that turns out to have acted on an outdated premise. SSI detects two specific situations: (a) a transaction's read ignored another transaction's write under MVCC visibility rules, and that ignored write has since committed (Figure 8-10), and (b) another transaction has since written data that an earlier read depended on, tracked the same way 2PL tracks index-range locks, except the "lock" here is a tripwire notification rather than a blocker (Figure 8-11). SSI performs badly under high contention (many transactions competing for the same data cause a high abort-and-retry rate, which can make an already-saturated system worse), but with enough spare capacity and low contention, it tends to beat pessimistic approaches, and unlike serial execution it isn't capped at one CPU core's throughput (FoundationDB distributes serialization-conflict detection across machines).

### Distributed transactions

Everything above assumed a transaction executing on one node. When a transaction must touch multiple shards, or a shard plus a separately-sharded global secondary index, atomicity becomes a genuinely new problem. On a single node, a transaction's commit/abort fate is decided by one device: whichever disk writes the commit record to the local write-ahead log. Across multiple nodes, simply asking each node to commit independently is unsafe — any individual node can fail to commit for its own reasons (constraint violation, lost network message, crash before its commit record lands), leaving the nodes permanently inconsistent, and once one node's commit has become visible to other transactions under read-committed-or-stronger isolation, you can't safely retract it later. Ensuring all nodes commit together, or all abort together, is the **atomic commitment problem**.

**Two-phase commit (2PC)** is the classic solution (Figure 8-13). A **coordinator** (transaction manager) first sends a *prepare* request to every participant in phase 1; each participant must, before replying "yes," durably guarantee it can commit no matter what happens later (writing all transaction data to disk, checking constraints) — voting yes means surrendering the right to ever unilaterally abort. Only once every participant has voted yes does the coordinator write its own commit decision to its own local disk (the actual single-node "commit point" of the whole protocol) and then, in phase 2, tell every participant to commit (or, if anyone voted no, to abort). The protocol's safety rests on two genuine points of no return: a participant's "yes" vote, and the coordinator's own logged decision — the book's marriage-ceremony analogy ("I do," followed by the officiant's pronouncement) captures this neatly.

The sharp edge of 2PC is **coordinator failure**. If the coordinator crashes after a participant has voted yes but before that participant hears back, the participant is stuck **in doubt**: it cannot safely abort (some other participant may have already committed) and cannot safely commit (some other participant may have voted no), so it must simply wait, holding every lock it acquired, for however long the coordinator takes to recover — potentially forever, if the coordinator's log is lost, in which case an administrator must manually and painstakingly reconcile each participant's state by hand, usually during a live production outage. While a transaction sits in doubt, every row it touched stays locked, which can cascade into unrelated parts of the application becoming unavailable. This is why 2PC is called a *blocking* atomic-commit protocol. Three-phase commit was proposed as a non-blocking alternative but requires bounded network delay and bounded node response times, assumptions that don't hold in real networks (Chapter 9) — a better fix in practice is to replace the single coordinator with a fault-tolerant consensus protocol (Chapter 10).

The book draws a sharp distinction between **database-internal distributed transactions** (all participants run the same database software — e.g. CockroachDB, TiDB, Spanner, FoundationDB, YugabyteDB, even Kafka) and **heterogeneous distributed transactions** (participants are genuinely different technologies, e.g. a message broker plus an unrelated database, standardized via the 1991 **XA** protocol / Java Transaction API). Database-internal transactions can use purpose-built, efficient protocols since they don't need to interoperate with anything foreign, and the biggest problems with XA — a single-point-of-failure coordinator typically embedded in the application process itself, no way for coordinator and participants to talk directly except through that fragile application code, and a lowest-common-denominator feature set that can't do cross-system deadlock detection or work with SSI — can all be engineered away (replicate the coordinator with automatic failover, let it talk directly to shards, replicate the shards themselves, and couple the whole thing to a consensus-backed concurrency-control protocol).

Finally, the chapter revisits **exactly-once message processing**, which heterogeneous distributed transactions are often reached for (atomically committing "I processed this message" alongside the database writes it caused, so a message broker only redelivers on genuine failure). The book shows you usually don't need a distributed transaction for this at all: keep a table of already-processed message IDs *inside* the same database as your other writes, check-and-insert the ID as part of one single-node transaction, and only acknowledge the message to the broker after that transaction commits. A uniqueness constraint on the message-ID table handles any race from concurrent retries. This recording of the ID is what makes message processing **idempotent**, so retries are safe without needing atomicity to span the broker and the database at all — the same idea stream-processing frameworks like Kafka Streams use, previewed here for Chapter 12.

### Summary

The chapter's own anomaly table (Table 8-1) is the fastest way to hold the whole chapter in your head:

| Isolation level | Dirty reads | Read skew | Phantom reads | Lost updates | Write skew |
|---|---|---|---|---|---|
| Read uncommitted | Possible | Possible | Possible | Possible | Possible |
| Read committed | Prevented | Possible | Possible | Possible | Possible |
| Snapshot isolation | Prevented | Prevented | Prevented | Depends | Possible |
| Serializable | Prevented | Prevented | Prevented | Prevented | Prevented |

Transactions let an application pretend that certain concurrency problems and certain classes of hardware/software fault don't exist, collapsing a large class of errors down to "abort and retry." Not every application needs them, but for anything with multi-object invariants, transactions remove a huge amount of error-case reasoning you'd otherwise have to do by hand.

## Core concepts (quick-scan version)

| Term | One-line definition |
|---|---|
| Atomicity | All-or-nothing: an interrupted transaction leaves no partial writes behind |
| Consistency (ACID sense) | An application-defined invariant that must hold before and after every transaction |
| Isolation | Concurrent transactions can't see each other's in-progress effects |
| Durability | Once committed, data survives crashes (imperfectly, in practice) |
| Dirty read | Seeing another transaction's uncommitted write |
| Dirty write | Overwriting another transaction's uncommitted write |
| Read committed | Prevents dirty reads and dirty writes only |
| Read skew (nonrepeatable read) | Seeing the database at inconsistent points in time within one transaction |
| Snapshot isolation | Each transaction reads one consistent point-in-time snapshot |
| MVCC | Keeping multiple committed row versions side by side to implement snapshot isolation |
| Lost update | Two concurrent read-modify-write cycles; one write silently clobbers the other |
| Write skew | Two transactions read overlapping data and write to different objects, violating a cross-object invariant |
| Phantom | A write changes the result set of another transaction's search query |
| Serializability | The strongest isolation: result is as if transactions ran one at a time |
| Two-phase locking (2PL) | Serializability via shared/exclusive locks held until commit; writers block readers and vice versa |
| Serializable snapshot isolation (SSI) | Optimistic serializability: run freely, check and abort-if-needed at commit |
| Distributed transaction | A transaction spanning more than one node |
| Two-phase commit (2PC) | Coordinator-driven prepare-then-commit protocol for atomic cross-node commit |
| In doubt / uncertain | A participant that voted yes but hasn't heard the final decision |
| XA | Standard for heterogeneous (cross-vendor) distributed transactions |
| Idempotent message processing | Recording processed-message IDs in-database so retries don't duplicate side effects |

## Explain it simply (the Feynman test)

Imagine you and your partner share a joint bank account with $100, and you both walk up to different ATMs at the exact same second to withdraw $100. Without **isolation**, both ATMs check the balance ($100), both say "looks good!", and both hand out $100 — leaving the bank short $100. Transactions exist to stop that kind of overlap.

**Atomicity** is the "all-or-nothing" rule: if you are transferring $50 from Savings to Checking and the power goes out right after subtracting from Savings, the database erases that subtraction so your $50 doesn't vanish into thin air.

**Write skew** (the trickiest bug in this chapter) is like two doctors on call at a hospital. The rule says *at least one doctor must stay on call*. Both feel sick at the same time, both check the schedule ("are there 2 doctors on call? Yes!"), and both cross their *own* name off. Neither erased the other's line, yet the rule is broken: zero doctors are left. Most databases' default "snapshot" mode misses this bug because each doctor looked at a frozen photo of the schedule before the other crossed their name off.

## First-principles breakdown

**Claim: "ACID guarantees your data is safe."** Decompose this: atomicity, isolation, and durability are genuine, checkable engineering mechanisms (locks, logs, snapshots, disk flushes). But the "C" is not a mechanism at all — it is a promise that depends entirely on what invariants *you* declared, and the database can only enforce what you told it about via schema constraints. A database can be fully "ACID compliant" by every vendor's own definition and still let your data become logically nonsensical, if your real invariant (e.g. "at least one doctor on call," a cross-row rule) was never expressed as something the database could check. The deeper, more fundamental truth here: transactional guarantees only cover what's been formally stated; everything else is silently the application's job, no matter how "ACID" the marketing sounds.

**Claim: "Snapshot isolation is basically serializable in practice."** This is empirically false and worth rebuilding from fundamentals rather than taking on faith. Serializability is a guarantee about the *final result* being equivalent to some serial ordering — it has to account for every way a result could differ from any single-threaded execution. Snapshot isolation only guarantees something narrower: no transaction sees another's writes before it commits, and each transaction sees one fixed point in time. Those are properties about *visibility*, not properties about *the transitive effect of writes on each other*. Write skew is exactly the gap between the two: nothing about hiding concurrent writes from view stops two transactions from each correctly updating a different row based on a true-at-the-time premise that a third object (the combination of both rows) silently violates. The hidden assumption snapshot isolation's apparent safety relies on: that no invariant in your application spans more than one row/object. The moment an invariant crosses object boundaries (a balance summed across rows, a count summed across records, "at least one of N"), snapshot isolation stops being enough, and only true serializability (or careful manual locking/materialized conflicts) closes the gap.

## Visual representation

![Figure 8-1: A race condition between two clients concurrently incrementing a counter](Images/Ch8-Figure-8-1-race-condition-counter.png)
*The book's own Figure 8-1 — the simplest possible lost-update example: two clients each read 42, each compute 43, and the counter ends at 43 instead of the correct 44.*

![Figure 8-6: Read skew — Aaliyah observes the database in an inconsistent state](Images/Ch8-Figure-8-6-read-skew.png)
*The book's own Figure 8-6 — a $100 transfer appears to make $100 vanish, purely because the reader's two queries landed on either side of the transfer.*

![Figure 8-7: Implementing snapshot isolation using multiversion concurrency control](Images/Ch8-Figure-8-7-mvcc.png)
*The book's own Figure 8-7 — the `inserted_by`/`deleted_by` transaction-ID tagging that lets each reader see a consistent, private view of the row's history.*

![Figure 8-8: A write skew causing an application bug](Images/Ch8-Figure-8-8-write-skew.png)
*The book's own Figure 8-8 — the on-call doctors example: both Aaliyah and Bryce correctly see 2 doctors on call and both go off call, leaving zero.*

![Figure 8-13: A successful execution of 2PC](Images/Ch8-Figure-8-13-2pc.png)
*The book's own Figure 8-13 — the prepare phase (phase 1) and commit phase (phase 2) of two-phase commit, with the gray bar showing how long locks are held across both databases.*

```mermaid
flowchart TD
    A["Do you need cross-object invariants\n(balances, uniqueness, 'at least one of N')?"] -->|No, single-object only| B["Read committed is usually enough"]
    A -->|Yes| C{"Can you tolerate occasional\ntransient read-skew (seconds)?"}
    C -->|Yes, e.g. backups/analytics| D["Snapshot isolation (MVCC)"]
    C -->|No, invariant must always hold| E{"Is write throughput low enough\nfor one CPU core, or shardable\nwithout cross-shard transactions?"}
    E -->|Yes| F["Serial execution + stored procedures"]
    E -->|No, need real concurrency| G{"Is contention between\ntransactions low?"}
    G -->|Yes| H["Serializable snapshot isolation (SSI)\noptimistic, good throughput"]
    G -->|No, high contention| I["Two-phase locking (2PL)\npessimistic, predictable but slower"]
```

```mermaid
sequenceDiagram
    participant App
    participant Coordinator
    participant DB1 as Database 1
    participant DB2 as Database 2
    App->>Coordinator: Begin distributed transaction
    Coordinator->>DB1: Prepare
    Coordinator->>DB2: Prepare
    DB1-->>Coordinator: Yes (locks held, durable)
    DB2-->>Coordinator: Yes (locks held, durable)
    Coordinator->>Coordinator: Write decision to local log (commit point)
    Coordinator->>DB1: Commit
    Coordinator->>DB2: Commit
    DB1-->>Coordinator: OK
    DB2-->>Coordinator: OK
```

## Worked example — built directly in your vault

See [[Chapter 8 - Write Skew Simulation]] for a small, runnable Python simulation that reproduces the on-call doctors write-skew bug under naive snapshot-isolation-style logic, and shows how adding a single-row lock (simulated via a check-then-commit guard) prevents it.

## Real-world implementation guide

When you write backend code that reads and updates a database:

1. **Check your database's default isolation level.** PostgreSQL defaults to `READ COMMITTED`, MySQL/InnoDB defaults to `REPEATABLE READ`. Never assume "ACID" means serializable.
2. **Use atomic updates for counters.** Prefer `UPDATE items SET stock = stock - 1 WHERE id = 1 AND stock > 0` over reading `stock` in Python/JS, subtracting 1, and writing it back.
3. **Look for the `SELECT ... ; if (...) { INSERT/UPDATE ... }` smell.** Whenever your code checks a condition across multiple rows and then writes based on that check, you have a potential write-skew or phantom bug. Wrap it in `SERIALIZABLE` isolation (with a retry loop!) or use explicit `SELECT ... FOR UPDATE`.
4. **Make message consumers idempotent.** Store processed `message_id`s in a table with a `UNIQUE` constraint inside the same DB transaction as your business write, rather than trying to coordinate a message broker and a database with 2PC.

## What the book doesn't tell you — community perspective (2026)

- **Mixed isolation levels silently reopen the hole.** [The Augmented Dev's write-up on write skew](https://theaugmenteddev.com/blog/write-skew-snapshot-isolation-anomaly) stresses a point the chapter doesn't spell out as sharply: moving *one* of the transactions involved in a cross-object invariant to serializable isolation is not enough — every transaction that touches the same invariant must use the stronger level, or the protection has a gap. This is an easy mistake in a codebase where different code paths (an admin tool, a background job, an API endpoint) all write to the same table but were isolated-level-tuned independently.
- **The ANSI SQL anomaly list itself is incomplete, not just inconsistently implemented.** The same article argues the deeper issue isn't merely that vendors disagree on what "repeatable read" means (which the book covers in detail) — it's that the 1992 ANSI standard's entire anomaly-based framework was never actually equivalent to serializability in the first place, so a database can dodge every officially named anomaly and still permit non-serializable outcomes. This reframes the chapter's "nobody really knows what repeatable read means" line as an even more structural problem than a naming mixup.
- **Materializing conflicts has an escape hatch for the specific "at least one of N" pattern.** For the on-call-doctors-style invariant specifically, several practitioner write-ups suggest a pragmatic middle ground the chapter doesn't mention: enforce the invariant with a `CHECK` constraint computed from a maintained counter column (updated via a single-object atomic decrement) rather than full serializable isolation or lock-everything approaches — trading a small amount of denormalization for avoiding SSI's abort-and-retry overhead under high contention.

## Deeper commentary — how this applies to your setup specifically

If you're designing any schema with a cross-row invariant (a budget that must stay non-negative across several line items, a "one primary contact per account" rule, a seat that can only be claimed once), the first question this chapter trains you to ask is not "what isolation level am I using?" but "does my invariant span more than one row?" If yes, assume snapshot isolation alone will not protect you, and explicitly choose one of: a uniqueness/check constraint (cheapest, works for single-row-equivalent invariants like unique usernames), `SELECT FOR UPDATE` on every row the decision depends on, or serializable isolation. This is also a useful lens for reviewing other people's PRs: a `SELECT COUNT(*) ... ; if (...) { INSERT ... }` pattern anywhere in application code (the exact shape of every write-skew example in this chapter) is worth flagging for a second look regardless of which isolation level the team thinks it's running under.

## In your own words (fill this in yourself)

Without looking above, explain in 2–4 sentences: what is the difference between a **lost update** and **write skew**, and why doesn't snapshot isolation prevent write skew?

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] When you see a read-then-conditionally-write pattern in code, check whether the condition spans more than one row — if it does, snapshot isolation alone will not protect it.
- [ ] Before trusting a database's "serializable" isolation level, verify (from its own docs, not assumption) whether it actually means serializable, or is secretly snapshot isolation under another name (Oracle, pre-9.1 PostgreSQL historically).
- [ ] If adopting SSI, measure abort/retry rates under realistic contention before committing to it in a high-contention hot path.
- [ ] For cross-system "exactly-once" needs, default to the idempotent message-ID-table pattern before reaching for a heterogeneous distributed transaction (XA).

## Questions / things to decide for your own vault

- Does any system you maintain rely on an invariant that spans more than one row, and if so, which of the chapter's defenses (constraint, explicit lock, serializable isolation) does it actually use today?
- Have you ever verified which isolation level your production database is actually running at, versus the default you assumed?

## Glossary (chapter-specific, beginner-oriented)

- **Commit / Rollback**, finalizing a transaction's changes permanently vs. undoing all of them as if it never ran.
- **Deadlock**, two transactions each waiting for a lock the other one holds, so neither can move until the database aborts one.
- **Retry loop**, application code that catches a serialization/deadlock error and re-runs the whole transaction from the beginning.
- **Coordinator (2PC)**, the single referee machine that asks all participating databases "can you commit?" before telling them "go."
- **fsync**, an OS command telling the disk "do not just hold this in fast cache — write it physically to permanent storage now."

## Practice

- Exercises: [[Chapter 8 - Exercises]] · Answers: [[Chapter 8 - Exercises - Answers]]
- Quiz: [[Chapter 8 - Quiz]] · Answers: [[Chapter 8 - Quiz - Answers]]
- First-principles assignments: [[Chapter 8 - First-Principles Assignments]] · Answers: [[Chapter 8 - First-Principles Assignments - Answers]]
- Flashcards for this chapter: tagged `#flashcards/ddia/ch8` in [[Designing Data-Intensive Applications - Flashcards]]

## Video

- ["Transactions: myths, surprises and opportunities" — Martin Kleppmann (YouTube)](https://www.youtube.com/watch?v=5ZjhNTM8XU8) — a talk by the book's own co-author covering ACID, weak isolation levels, race conditions, serializability, and serializable snapshot isolation; confirmed via the author's own blog post linking to it.

## Sources (external, beyond the book)

- ["Write Skew: The Anomaly Snapshot Isolation Does Not Catch" — The Augmented Dev](https://theaugmenteddev.com/blog/write-skew-snapshot-isolation-anomaly)
- ["Transactions: myths, surprises and opportunities" — Martin Kleppmann's blog](https://martin.kleppmann.com/2015/09/26/transactions-at-strange-loop.html)

## Footnotes

[^38]: Named in the book's own references as the formal source characterizing write skew, dirty writes, and related anomaly definitions: A. Fekete, D. Liarokapis, E. O'Neil, P. O'Neil, and D. Shasha. "Making Snapshot Isolation Serializable." *ACM Transactions on Database Systems*, volume 30, issue 2, pages 492-528, June 2005.

## Claude's pick — what I'd flag as most important

- The single most load-bearing idea in this chapter is the write-skew/phantom distinction: it is the one race condition that survives snapshot isolation (the isolation level most teams actually run in production) and the one most engineers have never deliberately defended against.
- The "ACID consistency is not a database property" point deserves to change how you read any vendor's compliance claims — the C in ACID is a promise about *your* schema design, not a feature you get for free.
- The 2PC "in doubt" failure mode is the most important operational lesson here: it's the direct motivation for why distributed systems moved toward consensus-based coordination (Chapter 10) instead of a single fragile coordinator.

## Related

- Previous: [[Chapter 7 - Sharding]]
- Next: [[Chapter 9 - The Trouble with Distributed Systems]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Worked example: [[Chapter 8 - Write Skew Simulation]]
- Practice: [[Chapter 8 - Exercises]], [[Chapter 8 - Quiz]], [[Chapter 8 - First-Principles Assignments]]
