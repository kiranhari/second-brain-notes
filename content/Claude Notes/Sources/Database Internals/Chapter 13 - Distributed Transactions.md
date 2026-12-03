---
title: "Chapter 13 — Distributed Transactions"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 13
tags: [book-notes, distributed-systems, distributed-transactions, consensus]
status: done
---

# Chapter 13 — Distributed Transactions

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 13: "Distributed Transactions," pages 257–277. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Atomic commitment (2PC/3PC) answers a narrower question than consensus does — "do all participants agree to accept this one proposed outcome" versus "what value should we agree on" — and every real production system covered here (Calvin, Spanner, Percolator, RAMP) is really a different strategy for either avoiding that narrower question's cost or paying it as cheaply as possible.

## Why this matters
This chapter is the distributed-systems counterpart to [[Chapter 5 - Transaction Processing and Recovery|Chapter 5]]: single-node transaction processing scaled up to multiple partitions. It directly sets up [[Chapter 14 - Consensus|Chapter 14]] — the book explicitly frames atomic commitment as a *weaker*, more limited cousin of consensus, and every production system surveyed here (Calvin, Spanner) actually leans on consensus (Paxos) under the hood to make atomic commitment itself fault-tolerant.

## Direct quotes from the source
> [!quote] On what atomic commitment actually solves
> "The problem that atomic commitment is trying to solve is reaching an agreement on whether or not to execute the proposed transaction. Cohorts cannot choose, influence, or change the proposed transaction or propose any alternative: they can only give their vote on whether or not they are willing to execute it."

> [!quote] On 2PC's core weakness
> "If the coordinator fails after collecting the votes, but before broadcasting vote results... cohorts will not be able to learn about the final decision in case of a permanent coordinator failure. Because of this property, we say that 2PC is a blocking atomic commitment algorithm."

> [!quote] On why consensus is the more general tool
> "Consensus algorithms are more involved than atomic commit ones, but have much better fault-tolerance properties, and decouple decisions from their initiators and allow participants to decide on a value rather than on whether or not to accept the value."

## The chapter in full (so you never need to go back to the source)

### Why distributed transactions are hard
A transaction is an atomic unit of execution: all its effects become visible, or none do — and for this to hold despite failures, transactions must be **recoverable** (a failed/aborted/timed-out transaction rolls back completely, leaving no partial trace). In a distributed setting, this atomicity has to extend *across nodes*: changes must be durably propagated to every node involved in the transaction, or to none of them — node failures and recoveries happen independently, but the overall state they jointly represent must stay consistent.

**Atomic commitment** is the specific algorithm class that makes multi-node operations appear atomic: no participant disagreement is tolerated — if even one cohort votes against committing, the transaction doesn't commit, full stop. A critical scoping fact: atomic commitment algorithms **do not work under Byzantine failures** — they assume participants vote honestly, since a lying/adversarial participant directly breaks the unanimity requirement the whole mechanism depends on. Atomic commitment also only answers a narrow question — "accept or reject this one proposed transaction" — cohorts have zero ability to propose alternatives or modify what's being voted on; they only ever vote yes or no on exactly what's handed to them.

### Two-phase commit (2PC)
The standard, simplest distributed commit protocol, run by a **coordinator** (leader) and **cohorts** (the partitions holding disjoint data the transaction touches). Both phases:
1. **Prepare** — the coordinator sends `Propose` to every cohort; each cohort decides locally whether it *can* commit its portion and replies accordingly (yes/no), persisting that decision in its own log and in the coordinator's log.
2. **Commit/abort** — if *every* cohort voted yes, the coordinator sends `Commit` to all; if even one voted no, it sends `Abort` to all (Figure 13-1).

The central promise underpinning 2PC: once a cohort votes yes, **it cannot change its mind** — only the coordinator can still decide to abort (e.g., because some *other* cohort voted no). Both coordinator and cohorts persist every step durably, since recovery/replay depends on it; transaction contents are transferred to cohorts during prepare, executed locally into a **precommitted** state, and only finalized (committed or aborted) in the second phase.

**Cohort failure.** If a cohort is unreachable during the propose phase, the coordinator simply can't collect a positive vote from it — so it aborts the whole transaction (Figure 13-2) — a direct, measurable availability cost: one down node blocks the entire transaction. Spanner's workaround (previewed here, detailed below) is running 2PC over **Paxos groups** rather than individual nodes specifically to avoid this fragility. If a cohort fails *after* voting yes but before learning the final outcome, it must recover that final decision (from the coordinator's log, or from peer cohorts) before it can safely serve requests again — until then, it's stuck in an inconsistent, unservable state.

**Coordinator failure.** If a cohort doesn't hear the final commit/abort in the second phase (Figure 13-3), it can usually recover the decision from replicated logs/peers/a backup coordinator — safe because 2PC's outcome is unanimous by construction (one cohort committing implies all committed). But if the coordinator fails **before** it even finishes broadcasting any decision (Figure 13-4), cohorts are left in genuine uncertainty with no way to determine the real outcome — this is precisely why **2PC is a blocking protocol**: a permanently-failed coordinator leaves the cluster stuck undecided indefinitely, and a replacement coordinator has to re-collect votes from scratch. Despite this, 2PC remains extremely widely used (MySQL, PostgreSQL, MongoDB*) specifically because it's simple to reason about, implement, and debug, and has low message/round-trip overhead — with the caveat that production use demands real recovery mechanisms and backup coordinators to limit exposure to its blocking failure mode. (*The book flags that MongoDB's own documentation, as of v3.6, described only "transaction-like" semantics, not full 2PC.)

### Three-phase commit (3PC)
3PC's explicit goal: eliminate 2PC's blocking-on-coordinator-failure problem, at the cost of an extra round trip and a **synchronous-system assumption** (communication failures are assumed not to happen — a strong, costly assumption). Three phases (Figure 13-5): **Propose** (same as 2PC's prepare — collect votes), **Prepare** (new: the coordinator broadcasts the vote *outcome* itself, so cohorts know whether a commit is coming, even before the final commit message arrives), **Commit** (final execution). Crucially, cohorts also get **timeouts**: if they've already reached the prepared state and don't hear further from the coordinator in time, they can safely default to **commit** (since reaching "prepared" across all cohorts already implies universal agreement on the outcome); if they time out *before* reaching prepared, they default to **abort**. This is the specific mechanism that removes 2PC's indefinite blocking — cohorts have enough shared state to make a safe, deterministic decision alone.

**The catch: network partitions.** 3PC's "cohorts can proceed independently" safety net actively backfires under partition (Figure 13-6): some cohorts, isolated with the coordinator, successfully reach prepared and correctly commit after timeout; others, cut off, never reach prepared and correctly abort after timeout — both following the protocol correctly, yet landing on **contradictory outcomes**, a genuine split-brain scenario the protocol itself cannot prevent. Combined with higher message overhead and the unrealistic synchronous-communication assumption, this is exactly why 3PC sees little real-world adoption despite solving 2PC's headline weakness on paper.

### Calvin: deterministic ordering, avoiding coordination
A fundamentally different strategy: instead of coordinating a decision about *whether* to commit, pre-agree on **exactly what order** transactions will execute in, before execution even starts. If every replica deterministically applies the same sequence of operations to the same starting state, they necessarily converge on equivalent results *without* needing to coordinate during execution — node failures stop being commit-blocking events, since any surviving replica already independently has (or can derive) the correct resulting state.

Calvin's **sequencer** is the single entry point establishing this global order, batching transactions into short (the original paper: ~10ms) **epochs** — which conveniently double as the unit of replication, so transactions needn't be separately communicated. Once a batch replicates successfully, it's handed to the **scheduler**, which runs a deterministic scheduling protocol: transactions execute in parallel where possible, while strictly preserving the sequencer's serial order — crucially, since every replica gets the *same* inputs in the *same* order, they never need to communicate execution results back to each other; local execution alone is guaranteed sufficient. Each transaction has a declared **read set** (data it depends on) and **write set** (its effects) — a real limitation: Calvin doesn't natively support transactions whose read/write sets depend on intermediate reads *during* execution, since the whole design assumes dependencies are knowable upfront.

A worker thread's four-step execution: (1) determine, from the read/write sets, which nodes actually hold relevant data and which are "active participants" (holders of write-set data); (2) gather locally-held read-set records and forward them to active participants; (3) if this node is itself an active participant, receive the forwarded records from others; (4) execute the batch locally and persist results — with no need to forward *results*, since every node computes the same thing from the same deterministic inputs (Figure 13-7 shows the colocated sequencer/scheduler/worker/storage architecture). To make sequencers themselves agree on exactly which transactions land in a given epoch, Calvin uses **Paxos** (detailed next chapter) or a single-leader asynchronous-replication scheme (lower latency, but costlier recovery, since a new leader must fully reconstruct the failed one's state). **FaunaDB** is the book's named prominent real-world Calvin-based implementation.

### Spanner: 2PC over Paxos groups, plus TrueTime
Spanner takes the opposite strategy from Calvin: rather than eliminating coordination via determinism, it makes coordination itself fault-tolerant by running 2PC **over Paxos groups** instead of individual nodes — so a single node's failure within a group doesn't block the whole transaction, since the group's Paxos-elected leader can represent it. Spanner's defining extra ingredient is **TrueTime**: a wall-clock API that additionally exposes an *uncertainty bound* on the returned timestamp, letting the system deliberately wait out that uncertainty window ("commit-wait") to guarantee strict, externally-consistent transaction ordering even across geographically distant datacenters.

Three operation types: **read-write transactions** (locking, pessimistic concurrency control, require a group leader), **read-only transactions** (lock-free, can run on any replica, though reading the absolute latest value still needs the leader), and **snapshot reads** (consistent because every record is timestamped at its commit time, and multiple historical versions are retained — reading at a fixed timestamp is inherently stable, since that version can never change after the fact). Architecture (Figure 13-8): each **spanserver** holds multiple **tablets**, each attached to a Paxos state machine; tablets replicated together form a **Paxos group**, each with a long-lived leader; group leaders coordinate directly for cross-shard (multi-partition) transactions. Writes always go through the group leader (which holds the lock table for 2PL-based concurrency control, plus the transaction manager for cross-shard coordination); reads can be served directly from any sufficiently up-to-date replica.

For a cross-shard transaction: the (Paxos) leader acquires write locks, picks a commit timestamp guaranteed greater than every prior transaction's timestamp, and logs a 2PC prepare entry through its own Paxos group; the overall transaction coordinator then picks a final commit timestamp greater than every participating shard's prepare timestamp, logs the commit entry through Paxos, and **waits until that chosen timestamp has actually passed** (the TrueTime commit-wait) before letting any client see the result — guaranteeing no client can ever observe a "future" timestamp's effects before real time has caught up to it. Single-shard transactions skip the cross-shard transaction manager and 2PC entirely, needing only their own Paxos group + lock table. The resulting guarantee, **external consistency**, is linearizability's real-time property applied to distributed transaction ordering: if transaction T1 commits before T2 even starts, T1's timestamp is guaranteed smaller. Net cost comparison (explicit in the book): Spanner's extra 2PC round makes multipartition transactions more expensive than Calvin's approach, in exchange for not requiring Calvin's upfront-declared-read/write-set restriction.

### Percolator: transactions layered on top of an existing store
**Percolator** demonstrates that you don't need to build a whole new database to get distributed transactions — it's a transactional API layered on top of **Bigtable**, using extra columns to store data, write metadata (committed-data-point locations), and locks, leaning on Bigtable's conditional-mutation API for atomic read-modify-write in a single RPC. Each transaction consults a **timestamp oracle** (a cluster-wide, monotonically increasing timestamp source) twice: once for its start timestamp, once at commit. Writes are buffered client-side and committed via a client-driven 2PC:
1. **Prewrite** — attempt to acquire a lock on every cell the transaction writes; one lock is designated **primary** (used for recovery bookkeeping). Any conflict (a newer write already present, or an unreleased lock at any timestamp) aborts the transaction outright.
2. **Commit** — once every lock is acquired with no conflicts, the client releases locks starting with the primary, replacing each lock with a write record pointing at the new data's timestamp (Figure 13-9 walks a concrete $150 transfer between two accounts through this exact lock/prewrite/commit sequence).

Because the *client* drives this 2PC and could itself crash mid-transaction, Percolator needs a recovery rule: if a later transaction encounters a stuck/incomplete transaction's state, it can roll it forward (release the primary lock and complete the commit) or roll it back, depending on whether the primary lock is still held — since only one transaction can ever hold a given lock at a time and every state transition is atomic, this recovery process is itself race-free. **TiDB** is the book's named real-world Percolator-model implementation. Percolator's transactional model rests on **snapshot isolation (SI)** (reviewed from Chapter 5's anomaly vocabulary): reads see a consistent snapshot of everything committed before the transaction's start, write-write conflicts resolve via **first-committer-wins**, and SI specifically prevents **read skew** (the book's worked example: reading `x=70` under an in-flight concurrent transaction, then `y=50` after that transaction commits, producing an inconsistent combined view that the 70+50≠100 invariant would reject) — but, as Chapter 5 already flagged, SI still permits **write skew**, since only same-cell write-write conflicts are checked, not cross-cell invariants.

### Coordination avoidance
A more aggressive strategy still: can some operations execute **with no coordination at all**, while still preserving correctness? Yes, specifically for operations that are **Invariant Confluent (I-Confluent)** — meaning any two independently-diverged, each-individually-valid database states can always be merged back into a single valid state (a direct generalization of [[Chapter 11 - Replication and Consistency|Chapter 11]]'s CRDT merge idea, applied to whole-transaction invariants rather than single data types). If an operation is I-Confluent, there is *never* a scenario where merging two valid divergent histories produces an invalid one — so coordination (which exists specifically to *prevent* invalid divergence) becomes genuinely unnecessary for that operation. A system supporting coordination avoidance needs four properties: **global validity** (invariants always hold, merged or not), **availability** (a reachable transaction always reaches a commit-or-abort decision), **convergence** (nodes reach the same state eventually, absent further writes/indefinite partition), and **coordination freedom** (one node's local execution never depends on another node's concurrent operations).

**RAMP (Read-Atomic Multi-Partition) transactions** are the book's concrete named implementation: using MVCC plus in-flight-operation metadata, readers can detect and repair overlapping writes without ever blocking on locks. RAMP's two headline properties: **synchronization independence** (no client's transaction can stall or force another client's transaction to wait) and **partition independence** (a client only ever needs to contact partitions actually relevant to its own transaction, never the whole cluster). RAMP introduces its own named isolation level, **read atomic**: a transaction either sees *all* of another transaction's writes or *none* of them — precluding **fractured reads** (seeing only a subset of another transaction's effects). RAMP achieves this via a lighter two-phase write process (prepare: place writes without making them visible yet; commit/abort: publish atomically across all involved partitions, or roll back) combined with metadata that lets readers detect and fetch newer concurrent versions on demand rather than blocking — multiple record versions (latest, in-flight, stale-but-still-needed-by-an-in-progress-reader) can coexist, with stale versions discarded only once no in-progress reader still needs them.

### Database partitioning (brief aside, in service of the chapter's examples)
Since a single node can't realistically hold an entire modern dataset, **partitioning** (sharding) splits data into manageable, independently-replicated segments, routed by a key. Partitions need deliberate sizing against actual load/value distribution (hot or dense ranges may need finer splitting), and cluster resizing requires careful relocation *before* updating routing metadata, to avoid misrouting. **Hashing the routing key** (rather than using it directly) helps avoid range hot-spotting, since lexicographically adjacent keys land on different nodes after hashing — but naive `hash(key) mod N` relocates most data on every cluster resize, since nearly every key's target changes when N changes. **Consistent hashing** (Cassandra, Riak) fixes this: map hash values onto a ring, each node owning the range between its predecessor and itself; a resize only disturbs the immediate neighbors of the joining/leaving node — on average only K/n keys relocate for K total keys and n nodes, a direct, measurable efficiency gain over naive modulo partitioning.

### Summary (the book's own)
2PC and 3PC are simple, well-understood atomic commitment protocols, but each has a real structural weakness: 2PC blocks indefinitely on permanent coordinator failure; 3PC avoids that specific blocking but is itself vulnerable to split brain under network partition, while demanding an unrealistic synchronous-communication assumption. Modern systems increasingly build distributed transactions on top of **consensus** instead (both Calvin and Spanner use Paxos under the hood) — consensus is strictly more general and fault-tolerant than atomic commitment, since it lets participants actually decide *on a value* collectively, rather than merely vote yes/no on one externally-proposed value with no ability to negotiate.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Atomic commitment | Unanimous accept/reject on one proposed transaction; no Byzantine tolerance |
| Coordinator / cohort | The process driving the commit round / the participants voting on it |
| 2PC (prepare, commit/abort) | Collect votes, then commit if unanimous or abort if any vote is negative |
| Blocking (2PC's failure mode) | Permanent coordinator failure before broadcasting a decision leaves cohorts stuck |
| 3PC (propose, prepare, commit) | Adds a prepare broadcast + cohort timeouts to avoid indefinite blocking |
| 3PC's split-brain risk | A partition can let some cohorts commit and others abort, both "correctly" |
| Calvin | Deterministic pre-agreed transaction order; avoids execution-time coordination |
| Sequencer / scheduler (Calvin) | Establishes global order / executes it deterministically in parallel |
| Spanner | 2PC over Paxos groups + TrueTime for externally-consistent ordering |
| TrueTime / commit-wait | Timestamp API with uncertainty bound; wait out the bound before exposing a commit |
| External consistency | Linearizability's real-time property applied to distributed transaction order |
| Percolator | Transactional API layered atop Bigtable; client-driven 2PC with lock columns |
| Snapshot isolation (SI) | Reads see a fixed commit-time snapshot; write-write conflicts: first-committer-wins |
| Read skew | SI-prevented anomaly: inconsistent combined view from reading at different times |
| Coordination avoidance / I-Confluence | Operations whose divergent valid states always merge validly need no coordination |
| RAMP transactions | MVCC + in-flight metadata; read atomic isolation; no blocking locks |
| Consistent hashing | Ring-based partitioning; resize only disturbs a joining/leaving node's neighbors |

## Explain it simply (the Feynman test)
**Two-phase commit** is like a wedding officiant asking "does anyone object?" before pronouncing a couple married: first, everyone present silently votes (raise a hand if you object); if nobody objects, the officiant declares it official; if the officiant collapses right after collecting everyone's silent votes but before announcing the result, the whole room is stuck not knowing whether the wedding is official — that's 2PC's blocking problem exactly.

**Calvin** sidesteps this entirely by pre-printing the full wedding program (who does what, in what order) and handing identical copies to several backup officiants in advance — if the main officiant collapses, any backup can just read from their own identical copy of the program and the ceremony proceeds exactly the same way, with no need to ask anyone anything in the moment.

**Spanner's TrueTime** is like a courtroom clock that's honest about its own margin of error: instead of saying "it's exactly 3:00:00 PM," it says "it's 3:00:00 PM, give or take 7 milliseconds" — and if you need everyone in different time zones to agree something happened *strictly* before something else, you just wait out that margin of error before declaring it "officially happened," so nobody can ever claim it happened too early.

**Percolator** is like adding a reservation system on top of an existing restaurant's seating chart, without rebuilding the restaurant — you just use sticky notes (locks) and a logbook (write metadata) layered on top of tables the restaurant already has, rather than designing a whole new restaurant from scratch.

## First-principles breakdown

**Claim: "Atomic commitment and consensus solve genuinely different problems, even though both involve nodes agreeing on something."**

1. **State it plainly.** Atomic commitment agrees on *whether to accept a single, externally-given proposal* (yes/no, nothing else); consensus agrees on *what the actual value itself should be*, among potentially many competing candidate values.
2. **Ground truths.** In 2PC, cohorts have zero ability to suggest an alternative transaction or modify the proposed one — their only degree of freedom is "yes, I can commit this exact thing" or "no, abort it." In consensus (covered fully next chapter), participants can propose genuinely different candidate values, and the protocol's job is to pick *one* of them and get everyone to agree on which one won — a strictly richer decision space.
3. **What's empirical vs. assumed.** That atomic commitment can't tolerate Byzantine failures (a participant that lies about its vote) is a structural consequence of relying on unanimity with no cross-checking mechanism — any single dishonest "no" or "yes" directly breaks the protocol's core guarantee, which is a logical fact about the protocol's design, not a quality-of-implementation issue.
4. **Rebuild.** Precisely because atomic commitment's decision space is narrower (accept/reject one fixed proposal) than consensus's (pick one value among many), atomic commitment ends up being *easier* to reason about and implement, but also *more fragile* under coordinator failure — there's no redundancy or fallback built into "wait for the coordinator's one authoritative decision," unlike consensus protocols, which are explicitly designed around surviving the failure of whichever participant happens to be proposing at a given moment.
5. **Boundary condition.** This is exactly why both of this chapter's flagship production systems (Calvin, Spanner) reach for actual consensus (Paxos) to make their *own* coordination points fault-tolerant, rather than relying on bare 2PC/3PC for that job — the chapter is making a specific, falsifiable claim that real, high-availability distributed transaction systems need consensus's fault-tolerance properties somewhere in their design, even if the outward-facing API still looks like a transaction/commit protocol.

## Visual representation

![Two-phase commit protocol](../Database%20Internals/Images/Ch13-Figure-13-1-Two-Phase-Commit.png)
*Figure 13-1 (book's original). Prepare phase collects votes; commit/abort phase finalizes based on unanimity.*

```mermaid
sequenceDiagram
    participant C as Coordinator
    participant A as Cohort A
    participant B as Cohort B
    C->>A: Propose
    C->>B: Propose
    A-->>C: Vote Yes
    B-->>C: Vote Yes
    Note over C: All votes positive
    C->>A: Commit
    C->>B: Commit
```

![Cohort failure during propose phase](../Database%20Internals/Images/Ch13-Figure-13-2-Cohort-Failure-Propose.png)
*Figure 13-2 (book's original). An unreachable cohort during propose forces the coordinator to abort — an availability cost.*

![Coordinator failure after propose phase](../Database%20Internals/Images/Ch13-Figure-13-3-Coordinator-Failure-After-Propose.png)
*Figure 13-3 (book's original). A cohort missing the final decision can usually recover it from peers/logs.*

![Coordinator failure before contacting any cohorts](../Database%20Internals/Images/Ch13-Figure-13-4-Coordinator-Failure-Before-Contact.png)
*Figure 13-4 (book's original). This is the genuinely unrecoverable case — 2PC's defining blocking failure mode.*

![Three-phase commit](../Database%20Internals/Images/Ch13-Figure-13-5-Three-Phase-Commit.png)
*Figure 13-5 (book's original). Propose, Prepare, Commit — the extra Prepare broadcast is what lets cohorts proceed alone.*

![Coordinator failure during the second phase (3PC split brain)](../Database%20Internals/Images/Ch13-Figure-13-6-Coordinator-Failure-Second-Phase.png)
*Figure 13-6 (book's original). A partition lets some cohorts correctly commit and others correctly abort — split brain by design.*

```mermaid
flowchart TD
    A[Network partition occurs\nduring 3PC's prepare phase] --> B[Cohorts with coordinator:\nreach prepared, commit after timeout]
    A --> C[Cohorts cut off:\nnever reach prepared, abort after timeout]
    B --> D[Split brain:\nsome committed, some aborted]
    C --> D
```

![Calvin architecture](../Database%20Internals/Images/Ch13-Figure-13-7-Calvin-Architecture.png)
*Figure 13-7 (book's original). Colocated sequencer, scheduler, worker, and storage — no execution-time coordination needed.*

![Spanner architecture](../Database%20Internals/Images/Ch13-Figure-13-8-Spanner-Architecture.png)
*Figure 13-8 (book's original). Spanservers holding tablets attached to Paxos state machines, grouped into Paxos groups.*

![Percolator transaction execution steps](../Database%20Internals/Images/Ch13-Figure-13-9-Percolator-Execution.png)
*Figure 13-9 (book's original). A $150 transfer walked through prewrite (lock acquisition) and commit (lock release + write record).*

## Worked example — built directly in your vault
This chapter's 2PC state machine (propose → collect votes → commit/abort, with explicit cohort/coordinator failure handling) is a strong, well-scoped candidate for a Part II toy artifact — a simulated 3-cohort 2PC round with injectable coordinator/cohort failures, directly demonstrating the blocking failure mode from Figure 13-4.

## Real-world implementation guide
1. If you operate a system using 2PC (many relational databases' distributed transaction support), verify it has backup coordinator / recovery mechanisms configured — this chapter's blocking failure mode is a real, not theoretical, operational risk.
2. If you're evaluating a distributed SQL database (CockroachDB, YugabyteDB, Spanner, TiDB), map its actual architecture onto this chapter's Calvin-vs-Spanner framing to understand its real latency/availability tradeoffs, rather than trusting marketing claims of "serializable, globally consistent" without the underlying mechanism.
3. If your application has operations that are naturally commutative or mergeable (counters, additive balances within bounds), evaluate whether coordination avoidance / RAMP-style techniques could remove unnecessary locking, rather than defaulting to full distributed transactions everywhere.
4. If you're choosing a routing/sharding strategy for a new partitioned system, default to consistent hashing over naive modulo hashing — the resize cost difference is concrete and significant at any nontrivial cluster size.

Checklist for this week:
- [ ] Verify your production 2PC-based system (if any) has tested, working coordinator-failure recovery.
- [ ] If evaluating a distributed SQL database, identify whether its consistency model is Calvin-like (deterministic ordering) or Spanner-like (2PC over consensus groups + synchronized clocks).
- [ ] Check your partitioning/sharding scheme for whether it uses consistent hashing or naive modulo hashing.

## What the source doesn't tell you — community perspective (2025–2026)
- **FaunaDB, the book's named flagship Calvin-based production system, shut down its hosted database service entirely in 2025.** Fauna announced in March 2025 that it would end its hosted FaunaDB service on May 30, 2025, citing the high capital intensity of operating a globally distributed database-as-a-service and an inability to secure further funding on viable terms — reportedly affecting over 195 databases and 3,000+ development teams, with customer data deleted after the shutdown deadline. The company committed to open-sourcing the core database engine (including its query language, FQL) and drivers, and a subsequent FaunaDB Foundation did release the core engine under an Apache-2.0 license. This is a concrete, significant instance of a book's named "prominent example" becoming unavailable as a commercial product within six years of publication — Calvin's underlying design remains academically and architecturally relevant, but the specific product the book points readers toward no longer exists in its original form. [FaunaDB shutters but hints at open source future (The Register)](https://www.theregister.com/2025/03/24/faunadb_shut_down/), [The Future of Fauna (official blog)](https://fauna.com/blog/the-future-of-fauna)
- **CockroachDB and YugabyteDB, both Spanner derivatives the book names, use hybrid logical clocks (HLC) rather than Spanner's hardware-based TrueTime — a meaningfully different, software-only approach to the same ordering problem, with its own distinct tradeoffs.** Instead of Spanner's GPS/atomic-clock-backed uncertainty bound and commit-wait, CockroachDB and YugabyteDB combine physical wall-clock time with a logical counter and handle clock uncertainty via **read restarts** rather than waiting out a hardware-guaranteed bound — making their consistency guarantees conditional on a configured maximum clock skew assumption rather than a hardware-enforced one. Recent (2025) work has explored integrating higher-precision clock synchronization (including AWS Time Sync Service with Precision Hardware Clock, offering roughly 50-microsecond bounds) into these systems specifically to narrow this gap with Spanner's original hardware-based guarantee. [Google Spanner vs. Calvin: Is There a Clear Winner? (YugabyteDB)](https://www.yugabyte.com/blog/google-spanner-vs-calvin-global-consistency-at-scale/), [Use of Time in Distributed Databases, Part 4 (2025)](http://muratbuffalo.blogspot.com/2025/01/use-of-time-in-distributed-databases.html)

## Deeper commentary — how this applies to your setup specifically
Same open item as every chapter so far. A concrete, checkable question this chapter raises directly: if you operate a distributed SQL database, do you know whether it uses hardware-synchronized clocks (Spanner-style) or hybrid logical clocks with read restarts (CockroachDB/YugabyteDB-style) — and have you verified its configured max-clock-skew assumption actually holds in your deployment environment?

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to explain, from memory, exactly why 2PC blocks on permanent coordinator failure, and why 3PC's fix for that introduces a split-brain risk instead.
- [ ] Be able to contrast Calvin's deterministic-ordering approach with Spanner's 2PC-over-Paxos-plus-TrueTime approach, including each one's distinct cost/restriction tradeoff.
- [ ] Check your own partitioning scheme for consistent hashing vs. naive modulo hashing.

## Questions / things to decide for your own vault
- Should a toy 2PC simulation (with injectable coordinator/cohort failures) be built now as a Part II artifact, alongside the Merkle tree and CRDT candidates flagged in Chapters 11-12?
- Given FaunaDB's 2025 shutdown, would it be useful to note in the MOC (once built) which of this book's named "prominent example" systems are still active/maintained as of today, as a standing caveat for future rereads?

## Practice
- Exercises: [[Chapter 13 - Exercises]] · Answers: [[Chapter 13 - Exercises - Answers]]
- Quiz: [[Chapter 13 - Quiz]] · Answers: [[Chapter 13 - Quiz - Answers]]
- First-principles assignments: [[Chapter 13 - First-Principles Assignments]] · Answers: [[Chapter 13 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch13` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [FaunaDB shutters but hints at open source future (The Register)](https://www.theregister.com/2025/03/24/faunadb_shut_down/)
- [The Future of Fauna (official blog)](https://fauna.com/blog/the-future-of-fauna)
- [Google Spanner vs. Calvin: Is There a Clear Winner? (YugabyteDB)](https://www.yugabyte.com/blog/google-spanner-vs-calvin-global-consistency-at-scale/)
- [Use of Time in Distributed Databases, Part 4 (2025)](http://muratbuffalo.blogspot.com/2025/01/use-of-time-in-distributed-databases.html)

## Footnotes
[^1]: Lampson, Butler W., and Howard E. Sturgis. 1979. "Crash Recovery in a Distributed Data Storage System." Cited for the cross-node atomicity requirement.
[^2]: Hadzilacos, Vassos. 2005. "On the relationship between the atomic commitment and consensus problems." Cited for atomic commitment's Byzantine-failure limitation.
[^3]: Robinson, Henry. 2008. "Consensus Protocols: Two-Phase Commit." Cited for the cohort voting model.
[^4]: Skeen, Dale, and M. Stonebraker. 1983. "A Formal Model of Crash Recovery in a Distributed System." Source of 3PC.
[^5]: Babaoglu, Ozalp, and Sam Toueg. 1993. "Understanding Non-Blocking Atomic Commitment." Cited for 3PC's nonblocking property and synchronous-system assumption.
[^6]: Thomson, Alexander, et al. 2012. "Calvin: Fast distributed transactions for partitioned database systems." *SIGMOD '12*. The original Calvin paper.
[^7]: Corbett, James C., et al. 2012. "Spanner: Google's Globally-Distributed Database." The original Spanner paper.
[^8]: Karger, D., et al. 1997. "Consistent hashing and random trees." The original consistent hashing paper.
[^9]: Berenson, Hal, et al. 1995. "A critique of ANSI SQL isolation levels." Cited for read skew and snapshot isolation.
[^10]: Bailis, Peter, et al. 2014b. "Coordination Avoidance in Database Systems." Source of I-Confluence and coordination avoidance.
[^11]: Bailis, Peter, et al. 2014c. "Scalable Atomic Visibility with RAMP Transactions." The original RAMP transactions paper.
[^12]: Gray, Jim, and Leslie Lamport. 2004. "Consensus on Transaction Commit." Cited for the consensus-vs-atomic-commitment distinction closing the chapter.
[^13]: Abadi, Daniel. 2017. "Distributed consistency at scale: Spanner vs. Calvin." Cited for the explicit Calvin/Spanner cost comparison.

## Claude's pick — what I'd flag as most important
- The atomic-commitment-vs-consensus distinction (narrow accept/reject vs. genuine value agreement) is the single most important conceptual hinge in this chapter — it's the exact reason the book spends the next chapter on consensus rather than treating 2PC/3PC as the final word.
- 2PC's blocking failure mode (Figure 13-4) is worth being able to reproduce from memory precisely, since it's the most commonly-cited real operational risk of a protocol that's otherwise extremely widely deployed.
- The Calvin-vs-Spanner contrast (deterministic pre-ordering vs. 2PC-over-consensus-plus-synchronized-clocks) is a genuinely practical piece of vocabulary for evaluating any "distributed SQL" or "NewSQL" database's actual architecture, beyond marketing claims of "ACID at scale."

## Related
- Previous: [[Chapter 12 - Anti-Entropy and Dissemination]]
- Next: [[Chapter 14 - Consensus]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
