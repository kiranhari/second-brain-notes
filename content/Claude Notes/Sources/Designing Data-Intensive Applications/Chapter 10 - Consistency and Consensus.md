---
title: "Chapter 10 — Consistency and Consensus"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, linearizability, consensus, ddia]
status: done
---

# Chapter 10 — Consistency and Consensus

> [!cite] Book reference
> *Designing Data-Intensive Applications*, 2nd Edition — Martin Kleppmann & Chris Riccomini. Chapter 10: "Consistency and Consensus." Source: the user's uploaded file.

> [!summary] One-line takeaway
> Linearizability is the precise definition of "strong consistency" (making a replicated system behave as if there were only one up-to-date copy of the data), and the only way to get it while still tolerating node failures is consensus, a provably-necessary but expensive mechanism that requires a majority of nodes to agree on every write, which is why it is used selectively (coordination services, leader election) rather than everywhere.

## Prerequisite concepts (read this first if you are new to this topic)

Before tackling consistency and consensus, make sure these three ideas from Chapters 6 and 9 feel familiar:

- **Replication (Ch. 6).** Keeping copies of the same data on multiple servers so if one crashes, others survive.
- **Partial failure (Ch. 9).** Some servers or network links break while others keep running — and you can't tell a dead server from a slow one.
- **Quorum (Ch. 6).** Asking a majority of servers (for example, 2 out of 3, or 3 out of 5) to agree before declaring an operation done.

## Why this chapter matters

Chapter 9 showed everything that can go wrong in a distributed system. This chapter asks the positive question: given all that, what is the strongest guarantee we can still build, and what does it cost? It gives a precise name (linearizability) to the vague phrase "strong consistency," connects it to the seemingly unrelated problem of generating ordered IDs, and arrives at consensus as the one mechanism that can deliver linearizability without sacrificing fault tolerance — directly explaining why ZooKeeper, etcd, Raft, and Paxos exist and what they're actually for.

## Direct quotes from the book

> [!quote] On what linearizability really guarantees
> "In a linearizable system, as soon as one client successfully completes a write, all clients reading from the database must be able to see the value just written... linearizability is a recency guarantee."

> [!quote] On linearizability vs. serializability
> "Serializability is an isolation level of transactions... Linearizability is a guarantee on reads and writes of a register (an individual object). It doesn't group operations together into transactions."

> [!quote] On the real cost of linearizability
> "Attiya and Welch prove that if you want linearizability, the response time of read and write requests is at least proportional to the uncertainty of delays in the network... A faster algorithm for linearizability does not exist."

> [!quote] On the CAP theorem's actual scope
> "The CAP theorem as formally defined is of very narrow scope. It considers only one consistency model (namely, linearizability) and one kind of fault (network partitions)... it has little practical value for designing systems."

> [!quote] On what consensus actually buys you
> "Consensus is essentially 'single-leader replication done right,' with automatic failover on leader failure, ensuring that no committed data is lost and split brain is not possible."

## The chapter in full (so you never need to re-read it)

### Two philosophies for replicated data

Replication (Chapter 6) buys fault tolerance but introduces the risk of inconsistency: reads can hit a stale replica, and concurrent writes to different replicas can conflict. The book frames two competing philosophies for handling this: **eventual consistency**, where the application developer is made aware of replication and must handle conflicts themselves (typical of multi-leader and leaderless replication), and **strong consistency**, where the system hides replication entirely and behaves as if it were a single node, at the cost of performance and some fault tolerance. This chapter focuses on the strong-consistency side, developing three connected ideas: a precise definition of strong consistency (linearizability), the surprisingly related problem of ID/timestamp generation, and consensus algorithms as the mechanism that achieves linearizability while remaining fault-tolerant.

### Linearizability: what makes a system linearizable

Linearizability (also called atomic, strong, immediate, or external consistency) means a system behaves as if there is only one copy of the data and every operation on it is atomic. Concretely, it is a **recency guarantee**: once a write completes, every subsequent read, by any client, must see that write or something newer. The book's sports-website example (Figure 10-1) makes the violation concrete: Aaliyah refreshes and sees the final score, excitedly tells Bryce, who refreshes his own phone a moment later but hits a lagging replica and sees the game as still ongoing. If they'd refreshed simultaneously, differing results wouldn't be surprising (neither would know which happened "first"), but since Bryce's query definitely started after Aaliyah already saw the new value, his stale result is a genuine linearizability violation.

Figure 10-2/10-3 formalize this with a timeline of read/write bars: a read that completes entirely before a write begins must return the old value; a read that begins entirely after a write completes must return the new value; a read that overlaps with the write may return either — but, critically, once *any* read returns the new value, every subsequent read (by any client) must also return the new value. Values cannot "flip back and forth." Figure 10-4 extends this with a **CAS operation** (`CAS(x, v_old, v_new) ⇒ r`: atomically set x to v_new only if it currently equals v_old) and shows the general rule precisely: draw a vertical marker inside each operation's time-bar at the instant you believe it took effect; join the markers in order; the result must read as a valid, single-copy history, and those markers must only ever move forward in time, never backward. The chapter notes this model assumes no transaction isolation at all — another client can change the value at any moment, which is exactly why linearizability (a single-register guarantee) is a different concept from serializability (a multi-object transaction guarantee).

### Linearizability vs. serializability

These two terms are easy to confuse because both evoke "a valid sequential order," but they guarantee different things. **Serializability** is a transaction isolation guarantee across potentially many objects: the outcome must be equivalent to *some* serial execution order of transactions, but that order need not match real-time order — stale reads are explicitly allowed. **Linearizability** is a recency guarantee on a single register: if operation A finishes before operation B starts, B must observe a state at least as new as A's effect, with no grouping into transactions, and therefore no protection against multi-object anomalies like write skew. A database that provides both together is called **strict serializability** (or strong one-copy serializability, strong-1SR) — Spanner and FoundationDB provide this; CockroachDB provides serializability with some recency guarantees but not full strict serializability, since that would require expensive extra coordination. The two properties can, in principle, be chosen largely independently of each other.

### Where linearizability is actually needed

Three recurring use cases:
- **Locking and leader election.** A single-leader system must guarantee exactly one leader exists at a time — no matter how a lease-based election is implemented, it must be linearizable, or two nodes could both believe they'd acquired the lease (split brain). ZooKeeper and etcd implement this via consensus; ZooKeeper's writes are linearizable but its reads may be stale unless served by the current leader, while etcd has provided linearizable reads by default since version 3.
- **Constraints and uniqueness guarantees.** Enforcing "this username/filename/seat must be unique, checked at write time" requires linearizability — it's conceptually the same as acquiring a lock on the chosen value, or performing an atomic CAS. Softer constraints (foreign keys, attribute checks) don't need it; and even hard constraints like flight overbooking are sometimes handled loosely in practice (bump a passenger and compensate) rather than paying for linearizability.
- **Cross-channel timing dependencies.** This is the chapter's subtlest and most generalizable point: the sports-score bug was only *noticed* because there happened to be a second communication channel (Aaliyah's voice) racing against the database's own replication. The book's video-transcoding example (Figure 10-5) makes this a real engineering risk: a web server writes a video to file storage, then separately queues a "transcode this" message; if the storage layer isn't linearizable, the message queue can outrace internal replication, and the transcoder can fetch a stale or missing file — permanently desynchronizing the original and transcoded video. The same pattern recurs with mobile push notifications racing a data fetch. Whenever two independent channels both reference the same underlying write, a lack of linearizability becomes a race condition.

### Can existing replication methods provide linearizability?

- **Single-leader replication (potentially linearizable)** — if you always read and write via the leader, and you're *certain* who the leader actually is. The danger: a node can wrongly believe it's still the leader (per Chapter 9's zombie/fencing discussion) and keep serving requests, violating linearizability; async replication can also lose committed writes on failover, violating both durability and linearizability at once. Sharding with a leader per shard doesn't break single-object linearizability, since that guarantee is inherently per-object.
- **Consensus algorithms (likely linearizable)** — essentially single-leader replication engineered with safe automatic failover (Zab in ZooKeeper, Raft in etcd), but even here, a system using consensus internally isn't automatically linearizable for *every* operation: if reads are served without confirming the serving node is still the real leader, they can return stale data.
- **Multi-leader replication (not linearizable)** — writes are accepted concurrently on multiple nodes and asynchronously propagated, producing conflicts by design.
- **Leaderless replication (probably not linearizable)** — the common belief that quorum reads/writes (w + r > n) alone guarantee strong consistency is not quite true. Figure 10-6 shows a concrete nonlinearizable execution despite a satisfied quorum condition: a writer sets x=1 across all three replicas; client A's quorum read of two nodes sees one old and one new value; client B's quorum read (starting after A's completed) reads two old values from a *different* pair of nodes — the quorum condition holds, yet B's later-starting read returns an older result than A's, an outright linearizability violation. It is possible to force Dynamo-style quorums to behave linearizably (synchronous read repair before returning to the client, writers reading the latest timestamp before writing), but it costs real performance, and even then only plain reads/writes can be made linearizable this way — a linearizable CAS on a leaderless system genuinely requires a full consensus algorithm, which Riak and Cassandra don't implement (Cassandra specifically loses linearizability because of its time-of-day-clock-based LWW timestamps). The chapter's blunt conclusion: assume a Dynamo-style leaderless system is *not* linearizable, even with quorums.

### The cost of linearizability, and the CAP theorem

Multi-region, multi-leader deployments can keep operating locally during a cross-region network partition, simply queuing writes for later exchange. A single-leader deployment cannot: any client connected only to a follower region, during a partition that cuts it off from the leader's region, cannot perform writes or linearizable reads at all — only potentially-stale reads from its local follower, or nothing. This is a **structural** trade-off, not an implementation detail: **any** linearizable system faces exactly this choice during a partition, whether single-leader, multi-leader, or leaderless under the hood.

This is the real content behind the much-abused **CAP theorem** (Eric Brewer, 2000, though the trade-off was known since the 1970s): during a network partition, you must choose between remaining **consistent** (CP — correctly reject/block requests on the disconnected side) or remaining **available** (AP — keep serving requests everywhere, accepting non-linearizable results). CAP deserves credit for triggering the mid-2000s NoSQL movement's exploration of alternatives to linearizable shared-storage clusters, but the book is unusually blunt that the formal theorem itself is now "of mostly historical interest": it covers exactly one consistency model (linearizability) and exactly one fault type (network partitions, which Google data says cause under 8% of real incidents), says nothing about latency or dead nodes, and its own formal definition of "availability" doesn't match how the word is normally used — some well-designed, genuinely fault-tolerant systems are neither strictly CP nor strictly AP by CAP's own idiosyncratic definitions. "Consistency, availability, partition tolerance — pick two" is explicitly flagged as a misleading framing, since you don't get to *choose* whether partitions happen; a more honest phrasing is "consistent or available, when partitioned." A later attempt to generalize CAP, **PACELC** (also choose between latency and consistency even when there's no partition), inherits most of the same definitional problems.

Separately and more fundamentally: linearizability is costly even with no faults at all. Even multi-core CPU RAM is not linearizable by default (per-core caches and store buffers mean a write on one core isn't guaranteed visible to another core without an explicit memory barrier) — the reason here is pure performance, nothing to do with fault tolerance, since a CPU doesn't expect to keep working if disconnected from the rest of itself. The same logic applies to distributed databases that skip linearizability: it's usually a latency decision, not a fault-tolerance one. Attiya and Welch's theorem makes this rigorous: **the response time of a linearizable read or write is provably bounded below by the network's delay uncertainty** — there is no cleverer algorithm that escapes this, it is a mathematical result, not an engineering gap waiting to be closed.

### ID generators and logical clocks

A single-node autoincrementing counter is linearizable (its order reflects true creation order) but is a single point of failure, forces a round trip to one region for every ID, and can bottleneck under high write throughput. Figure 10-8's chat-app example shows why ordering matters: IDs that increase in creation order let you display messages in a sensible thread order. Alternatives trade away this ordering guarantee for better scaling:
- **Sharded ID assignment** (e.g. one shard generates evens, another odds) — compact, but you lose the ability to tell which of two IDs was actually created first.
- **Preallocated ID blocks** — same ordering loss, since different nodes hand out IDs from different ranges independently.
- **Random UUIDs (v4)** — generated locally with zero coordination, at the cost of 128 bits and completely random, meaningless ordering.
- **Wall-clock-timestamp-based IDs** (UUID v7, Snowflake, ULIDs, MongoDB ObjectIDs) — embed a timestamp in the high bits plus a uniquifier in the low bits, giving *approximate* time ordering, but inheriting every clock-skew danger from Chapter 9 — a fast clock's earlier write can still get a numerically later ID than a slow clock's later write, so these schemes are not linearizable.

**Logical clocks** solve the ordering problem differently: instead of measuring physical time, they count events, guaranteeing only that comparison tells you relative order, consistent with causality (if A happened-before B, A's timestamp is less than B's). A **Lamport clock** is the simplest version: a `(counter, node ID)` pair; every operation increments the local counter; every time a node observes a timestamp greater than its own, it jumps its local counter up to match. Figure 10-9's chat example shows two users (Aaliyah, Caleb) independently posting at counter value 1 (truly concurrent, neither saw the other), after which Bryce's reply correctly gets counter value 2, strictly greater than both — causality preserved, with no coordination required beyond the comparison rule itself (compare counters first, break ties by node ID lexicographically). Lamport clocks have two real limitations: they have no relationship to actual wall-clock time at all (you can't ask "what happened on March 1st" from them alone), and if two nodes never communicate, their counters can drift arbitrarily far apart even for genuinely-concurrent, same-moment events. **Hybrid logical clocks** fix the first limitation by tracking physical seconds/microseconds while still jumping forward on observing a greater remote timestamp, guaranteeing monotonic forward movement even through an NTP backward jump — used in practice by CockroachDB. Both Lamport and hybrid logical clocks share one more limitation: given two arbitrary timestamps, you generally can't tell whether they were concurrent or truly ordered (only equal counters reveal concurrency for certain) — if you need to detect concurrency explicitly, you need a **vector clock** instead (one counter per node, stored with every write), at the cost of timestamps that grow with cluster size.

Crucially, none of these logical-clock schemes are linearizable. Figure 10-10's photo-privacy example shows exactly why that distinction matters in practice: a user sets their account to private on their laptop, then uploads an embarrassing photo from their phone — two separate databases/shards, each independently timestamped by a logical clock that never directly observed the other. Because the photos database's local counter happens to lag slightly behind the accounts database's counter, the photo upload can end up with a *lower* logical timestamp than the privacy-setting change, even though the user clearly performed them in that intended order. A viewer's MVCC snapshot read, landing between those two timestamps, then incorrectly concludes the account is still public and shows the private photo to someone who shouldn't see it. The chapter's own fix: use a genuinely linearizable ID generator instead — either a single, replicated node doing a disk-persisted, batch-optimized atomic counter (as TiDB/TiKV's "timestamp oracle," inspired by Google's Percolator), or Spanner's TrueTime-based approach (deliberately waiting out the clock's own confidence interval before returning, guaranteeing correct ordering with zero cross-node coordination, at the cost of needing tightly synchronized clock hardware).

Logical clocks and linearizable ID generators both fall short of solving one further problem directly: using a logical clock's "lowest timestamp wins" rule to settle something like a lock or a unique username requires knowing for certain that your own timestamp really is the lowest — which requires hearing from literally every other node that might have generated a competing one. If even one such node is unreachable, the whole thing grinds to a halt, exactly the fault-intolerance this chapter is trying to escape. This is the direct bridge to **consensus**: implementing locks, leases, or uniqueness constraints in a genuinely fault-tolerant way needs something strictly stronger than any logical clock or ID generator alone can offer.

### Consensus

Consensus, formally, is the problem of getting multiple nodes to agree on a single value, despite faults. The chapter proves (informally) that a surprising range of distributed-systems problems are all **equivalent** to consensus — solve one, and you can mechanically build a solution to any of the others:
- **Single-value consensus / CAS**: proposing values and deciding one, satisfying four properties — *uniform agreement* (no two nodes decide differently), *integrity* (a decision can't be reversed), *validity* (the decided value must have actually been proposed by someone, ruling out trivial "always decide null" solutions), and *termination* (every non-crashed node eventually decides — the chapter's liveness property, formalizing fault tolerance itself; the other three are safety properties). It is provable that any consensus algorithm requires a majority of nodes functioning correctly to guarantee termination, which is exactly why quorums appear everywhere in this space — but even under total majority failure, the *safety* properties (agreement, integrity, validity) must never be violated; an outage can only ever halt progress, never corrupt the decision.
- **Shared logs / total order broadcast**: an append-only log where every node sees the same entries in the same order, formalized by eventual append, reliable delivery, append-only, agreement, and validity properties. Deciding "the value in the first log entry" directly solves single-value consensus; conversely, running one consensus instance per future log slot builds a shared log. In practice, this is the formulation that actually matters most — Raft, Viewstamped Replication, and Zab all natively provide a shared log; Paxos technically provides single-value consensus, but production systems almost always use the Multi-Paxos extension, which also yields a shared log. This directly underlies **state machine replication** (every replica deterministically executes the same ordered log of operations, arriving at identical state) and event sourcing.
- **Fetch-and-add**: equivalent to consensus, but only for exactly 2 nodes — the chapter calls this a "consensus number of 2," versus CAS and shared logs, which have a consensus number of infinity (work for any number of competing nodes). The reasoning given: with more than two proposers, the "winner" (the one who read the initial 0) must somehow inform everyone else who won, and if that winner crashes mid-notification, the rest are stuck, unable to proceed and unable to safely fall back — with exactly two nodes this ambiguity never arises, since whichever node reads the incremented value (1) can always safely infer the other node won.
- **Atomic transaction commit (2PC's problem)**: similar to consensus but stricter — it's fine for consensus to decide *any* proposed value, but atomic commit must abort if *any* participant voted to abort (its own extra *nontriviality* property: if everyone votes commit and nothing times out, the outcome must be commit, ruling out an algorithm that simply always aborts). The chapter shows this reduces to, and is reducible from, ordinary consensus.

**The FLP impossibility result** (Fischer, Lynch, Paterson) proves no deterministic algorithm in the pure asynchronous model (no clocks, no timeouts) can *guarantee* it will always terminate if even one node might crash. This sounds devastating, but the book is careful to narrow the claim: FLP doesn't say consensus is impossible, only that *guaranteed* termination is impossible under that specific, maximally pessimistic model; allowing an algorithm to use timeouts (even imperfect, sometimes-wrong ones) or random numbers is already enough to make consensus solvable in practice — which is exactly what every real consensus algorithm does.

### Leader-based consensus in practice

Raft, Multi-Paxos, Viewstamped Replication, and Zab are all, structurally, "single-leader replication done right": a leader is elected by a quorum vote, tagged with a monotonically increasing **epoch number** (ballot number in Paxos, view number in VR, term number in Raft), and any later leader with a higher epoch always wins over an earlier one. Before appending any new log entry, the current leader must also win a second quorum vote confirming no higher-epoch leader exists — so there are always two overlapping rounds of quorum voting (elect a leader; confirm each log append), and these overlapping quorums are what guarantee a higher-epoch leader's view always eventually prevails. This superficially resembles 2PC but differs fundamentally: in consensus, *any* node can trigger an election and only needs a quorum (not unanimous) response; in 2PC, only the coordinator can request votes, and it needs every single participant to say yes.

The algorithms differ in subtle but consequential details — notably how a newly elected leader reconciles its own log with entries the old leader may have already appended before failing (Raft requires a candidate's log to be at least as up-to-date as a majority of followers before it can even become leader; Paxos instead allows any node to become leader but then requires it to catch its log up before appending anything new). **Weakening these guarantees is possible but dangerous**: Kafka's "unclean leader election" setting allows a non-up-to-date replica to become leader for faster recovery, explicitly trading away the formal consensus guarantees — this works fine as long as nothing goes wrong, but reopens exactly the data-loss and corruption risks Chapter 9 described. For true linearizable *reads* (not just writes) under consensus, a read also needs its own quorum confirmation that the serving node really is still the current leader — this is how etcd implements linearizable reads.

**Pros and cons of consensus, concretely**: it is a genuine breakthrough (safe, automatic failover with no split brain and no lost committed data, even under everything Chapter 9 describes), but it is never free. Every operation needs quorum communication, so adding nodes to a consensus cluster *slows it down*, it never increases throughput the way sharding does; a network partition leaves only the majority-side able to make progress at all; and because these algorithms rely on timeouts to detect failed nodes, tuning them in geographically distributed, high-variance-latency deployments is genuinely difficult — too-short timeouts can trigger unnecessary, repeated leader elections that can burn more time electing leaders than doing real work. Raft specifically has a documented pathological case: one consistently-unreliable network link (not even a full outage) can make leadership bounce endlessly between two nodes, or force the current leader to keep resigning, effectively starving the whole system of progress — addressed in later Raft implementations with an added "pre-vote" phase. Leaderless alternatives like Egalitarian Paxos (EPaxos) exist specifically to be more robust against this class of problem.

### Coordination services

**ZooKeeper, etcd, and Consul** are a distinct, particularly important application of consensus: not general-purpose databases, but small, memory-resident, consensus-replicated stores purpose-built to coordinate other distributed systems (Kubernetes relies on etcd; Spark and Flink's HA modes rely on ZooKeeper). Modeled on Google's Chubby lock service, they bundle several genuinely useful capabilities on top of raw consensus:
- **Locks and leases** via a fault-tolerant atomic CAS.
- **Fencing token support**, generated as a monotonically increasing ID attached to every log entry (ZooKeeper's zxid/cversion, etcd's revision number) — directly reusing Chapter 9's fencing mechanism.
- **Failure detection** via long-lived client sessions and heartbeats; ZooKeeper's "ephemeral nodes" disappear automatically if a client's session times out, which is how other clients learn a peer died.
- **Change notifications**, letting clients react to key changes instead of having to poll constantly.

Only the atomic/fencing pieces actually require consensus; failure detection and notifications are useful independent of it. Practical uses beyond locking include **configuration management** (processes load settings at startup and subscribe to changes — though this specific use doesn't strictly need consensus, and periodic polling of a plain file/URL is a legitimate, simpler alternative), **work allocation** (deciding which node owns which shard, rebalancing automatically as nodes join/leave — genuinely hard to get right even with these primitives, hence libraries like Apache Curator), and **service discovery**. The book is explicit that service discovery is usually *overkill* for consensus: it mostly needs to be fast and highly available, not linearizable, so caching with TTL-based refresh (as DNS does) is normally preferable — ZooKeeper's own "observer" replicas exist for exactly this: they receive the replicated log and serve reads without participating in voting, trading linearizability for availability and higher read throughput. Coordination services are explicitly *not* meant for fast-changing data (thousands of writes/second); that's what a conventional database, or a tool like Apache BookKeeper, is for.

### Summary

Linearizability gives applications the simplicity of pretending a replicated system is a single node, but it is provably expensive in proportion to network delay uncertainty and is not provided by most replication strategies except single-leader (when you're sure who the leader is) and properly implemented consensus. ID generation turns out to be a specific, concrete instance of the exact same underlying problem, logical clocks solve causally-consistent ordering cheaply but not recency, and only a genuinely linearizable ID generator (single coordinating node, or Spanner-style clock-uncertainty waiting) avoids subtle cross-shard ordering bugs. Consensus is the one mechanism that gives you linearizability without sacrificing fault tolerance, and a wide family of apparently distinct problems (CAS, shared logs, fetch-and-add, atomic commit) all turn out to be the exact same problem in disguise. Consensus is not free — it costs a quorum round-trip on every operation — which is why coordination services exist to centralize that cost in one small, purpose-built cluster rather than paying it everywhere.

## Core concepts (quick-scan version)

| Term | One-line definition |
|---|---|
| Linearizability | A recency guarantee: the system behaves as if there is only one copy of the data, operations are atomic |
| Register | The abstract single object (key, row, document) linearizability is defined over |
| Serializability | Transaction isolation: outcome matches some serial order of transactions, not necessarily real-time order |
| Strict serializability | Serializability + linearizability together |
| CAP theorem | During a network partition, choose consistency (CP) or availability (AP); narrow scope, now mostly historical |
| Lamport clock | `(counter, node ID)` pair; totally ordered, consistent with causality, not linearizable |
| Hybrid logical clock | Physical time + Lamport-style forward jump on observing a higher remote timestamp |
| Vector clock | Per-node counters; can detect true concurrency, unlike Lamport/hybrid clocks |
| TrueTime | Spanner's clock API exposing a confidence interval, used for linearizable cross-region IDs |
| Consensus | Getting multiple nodes to agree on one value despite faults; requires a majority |
| Safety vs. liveness (consensus) | Agreement/integrity/validity must always hold; termination ("eventually decides") is the liveness property |
| FLP impossibility result | No deterministic async algorithm can guarantee termination if a node might crash — but timeouts/randomness make it solvable in practice |
| Epoch / ballot / term / view number | A monotonically increasing number ensuring only one leader is valid per epoch |
| Shared log / total order broadcast | All nodes see the same sequence of entries; underlies state machine replication |
| Coordination service | A small, consensus-backed service (ZooKeeper, etcd, Consul) for locks, leases, fencing, discovery |

## Explain it simply (the Feynman test)

**Linearizability** means: even though your data is copied across 5 servers around the world, to anyone using it, it acts as if there is **only one single copy**. The instant I update the score of a football match from `0-0` to `1-0` and get "OK", nobody else calling to check the score can ever hear `0-0` again. Why is this hard? Because servers are separated by networks, and getting everyone to agree takes time.

**Consensus** is how a group of unreliable servers (where any server might crash or lose messages) reliably agrees on **one single decision** — like "who is the leader right now?" or "who gets the last concert ticket?" It works like a strict committee vote: you need a **majority** (more than half) to approve any decision, and every new vote carries a higher **term/epoch number** so an old, disconnected leader can never sneak back in and override the new leader.

**Lamport clocks** are a clever shortcut when you don't need full consensus: instead of asking everyone to vote, each server just carries a simple counter ("event #4 on Server B") and bumps it whenever it hears a higher number from someone else. That tells you *cause and effect* (A happened before B), without needing synchronized wall clocks.

## First-principles breakdown

**Claim: "CAP theorem says pick two of consistency, availability, partition tolerance."** Decompose this slogan to what the theorem actually constrains: it covers exactly one consistency model (linearizability) and exactly one kind of fault (a network partition). Partition tolerance was never a design choice in the first place — a network, once built, either experiences partitions or it doesn't, and you have no control over that; the only genuine choice available to a system designer is what to do *when* a partition occurs: serve potentially stale data (AP) or refuse to serve (CP). The deeper structural point the "pick two" framing obscures: when the network is healthy, there is no trade-off at all, a well-designed system can be both consistent and available simultaneously; the trade-off only activates during the (hopefully rare) partition window itself. This reframing also explains why the theorem has "little practical value" per the book's own assessment: real systems care about many other dimensions entirely outside CAP's scope (latency under normal operation, which nodes crashed rather than merely partitioned, how long a partition actually lasts), and a framework that only models one narrow failure mode against one narrow consistency definition cannot, by construction, help you reason about the rest of your actual design space.

**Claim: "A faster linearizable algorithm is probably out there, we just haven't found it yet."** This intuition is actively wrong, and worth rebuilding from the ground up rather than accepted or dismissed on faith. Attiya and Welch's result isn't an empirical observation about current algorithms being slow, it's a mathematical lower bound: the response time of any linearizable operation is *provably* tied to the network's own delay uncertainty, meaning the limiting factor is not algorithmic cleverness but a fact about information itself — a linearizable read, to honestly guarantee it reflects the most recent write, must in the worst case wait long enough to rule out the possibility that a more recent write is still in flight somewhere in the network, and "how long is long enough" is set by the network's own unbounded-delay nature from Chapter 9, not by any property of the consensus algorithm layered on top. This is exactly analogous to Chapter 9's clock-synchronization lower bound (clock accuracy capped by network round-trip time): in both cases, a seemingly separate problem (ID ordering, read freshness) turns out to be bottlenecked by the same root constraint, the network's delay is fundamentally unknowable in advance, so any guarantee that depends on knowing "has anything more recent happened yet" inherits that same unknowability as a hard floor, not a soft target future engineering might lower.

## Visual representation

![Figure 10-1: the nonlinearizable sports website](Images/Ch10-Figure-10-1-sports-linearizability.png)
*The book's own Figure 10-1 — Bryce's reload hits a lagging replica after Aaliyah has already seen (and announced) the final score, a textbook linearizability violation.*

![Figure 10-4: visualizing linearizability's timeline](Images/Ch10-Figure-10-4-linearizability-timeline.png)
*The book's own Figure 10-4 — operation markers joined into a single valid order; client B's final read (shaded) is the one that breaks linearizability.*

![Figure 10-6: a nonlinearizable execution despite a satisfied quorum](Images/Ch10-Figure-10-6-nonlinearizable-quorum.png)
*The book's own Figure 10-6 — quorum reads/writes alone (w + r > n) do not guarantee linearizability under variable network delay.*

![Figure 10-9: Lamport timestamps](Images/Ch10-Figure-10-9-lamport-timestamps.png)
*The book's own Figure 10-9 — a total order consistent with causality, built from nothing but a local counter and "jump forward when you see a higher one."*

```mermaid
flowchart TD
    A["Need strong consistency\nacross replicas?"] -->|No| B["Eventual consistency\n(multi-leader / leaderless)"]
    A -->|Yes| C{"Can you tolerate a\nquorum round-trip per operation?"}
    C -->|No, need raw speed| D["Single-leader, reads/writes\npinned to the leader\n(fragile without fencing)"]
    C -->|Yes| E["Consensus algorithm\n(Raft, Paxos, Viewstamped Replication, Zab)"]
    E --> F["Linearizable shared log\n= state machine replication"]
    E --> G["Coordination service\n(ZooKeeper, etcd, Consul)\nfor locks, leases, fencing, discovery"]
```

```mermaid
sequenceDiagram
    participant N1 as Node 1 (candidate)
    participant N2 as Node 2
    participant N3 as Node 3
    N1->>N2: Request vote (epoch 5)
    N1->>N3: Request vote (epoch 5)
    N2-->>N1: Yes (no higher epoch seen)
    N3-->>N1: Yes (no higher epoch seen)
    Note over N1: Quorum reached, N1 is leader for epoch 5
    N1->>N2: Append log entry (epoch 5)
    N1->>N3: Append log entry (epoch 5)
    N2-->>N1: Ack
    N3-->>N1: Ack
    Note over N1: Quorum confirmed, entry committed
```

## Worked example — built directly in your vault

See [[Chapter 10 - Lamport Clock Simulation]] for a small, runnable Python simulation of Lamport timestamps across three simulated nodes passing messages, reproducing the exact ordering behavior Figure 10-9 shows (including which pairs of events are revealed as concurrent and which are causally ordered).

## Real-world implementation guide

How to apply consensus and consistency in real projects without over-engineering:

1. **Don't write your own Raft or Paxos.** Use battle-tested coordination services (**etcd**, **ZooKeeper**, **Consul**) or consensus-backed databases (**CockroachDB**, **TiDB**, **FoundationDB**).
2. **Save linearizability for where it actually matters.** Use consensus for leader election, distributed locks with fencing tokens, and global uniqueness checks — *not* for caching or service discovery where a slightly stale TTL cache is faster and more available.
3. **Remember that $w + r > n$ quorums are NOT linearizable by default.** If you use Cassandra or Dynamo-style leaderless quorums, don't assume a reader always sees the latest completed write unless synchronous read repair is enabled.
4. **Use Lamport / Hybrid Logical Clocks** when you only need causal ordering or tie-breaking IDs without paying cross-datacenter consensus latency.

## What the book doesn't tell you — community perspective (2026)

- **Raft's pre-vote fix is well-established, but still has its own edge cases.** Community reports from 2026 on Raft implementations (including production systems like Qdrant) describe a recurring pattern: a leader's heartbeat thread stalls briefly under I/O contention (not a real failure), a follower's election timer fires, and without a pre-vote phase the follower can force a needless leader change even though it has a shorter log and could never actually win the election outright. Enabling Raft's pre-vote extension (mentioned briefly in the book itself) fixes this specific case by letting a follower first check, without changing anyone's term, whether it could plausibly win, before actually disrupting the current leader.
- **The pre-vote fix is not itself bulletproof.** The same 2026 reports also describe subtler regressions once pre-vote is added: stale or late pre-vote replies being miscounted, asymmetric network partitions (a leader's writes failing to reach followers while its own vote rejections still arrive) preventing a legitimate new election, and multiple followers passing pre-vote simultaneously and then splitting the real vote, forcing another full election-timeout cycle. This is a concrete, current illustration of the book's own warning that "the devil is in the details" of these algorithms — pre-vote narrows one failure mode while opening a different, narrower one.

## Deeper commentary — how this applies to your setup specifically

If you ever reach for a coordination service (ZooKeeper, etcd, Consul) in your own projects, the chapter's own advice is worth internalizing literally: use it for the things that genuinely need consensus (a lock, a lease, a fencing token, a uniqueness decision), and prefer a cache with TTL refresh for things that merely need to be fast and available, like service discovery. Conflating the two is a common design mistake the chapter explicitly warns against. Separately, if you ever design your own ID scheme (order IDs, event IDs, message IDs), this chapter gives you the right question to ask up front: do you actually need true creation-order (linearizable) ordering, or merely causal ("this clearly happened after that") ordering? The former needs a single coordinating resource or synchronized-clock hardware; the latter is cheap and fully distributable with a Lamport or hybrid logical clock.

## In your own words (fill this in yourself)

Without looking above, explain in 2–4 sentences: what is the difference between **linearizability** and **serializability**, and why do you need consensus to enforce a global uniqueness constraint?

> *(leave this blank until you've tried recalling the chapter yourself)*

## Practical / actionable takeaways

- [ ] Before claiming a database or cache layer is "strongly consistent," check whether it specifically guarantees linearizability, or only a weaker read-your-writes/monotonic-reads guarantee.
- [ ] Audit any place your own code uses a wall-clock timestamp to decide "which write is newer" across more than one node or shard — this is exactly the Figure 10-10 bug pattern.
- [ ] If you operate a coordination service, confirm whether you are using it for something that genuinely requires consensus (locks, fencing) versus something that would be better served by a cache (service discovery).
- [ ] If you're tuning a Raft- or Paxos-based system's election timeouts, treat it as an explicit trade-off between failover speed and unnecessary-election risk, not a one-time default to leave alone.

## Questions / things to decide for your own vault

- Does any system you operate rely on quorum reads/writes (w + r > n) while assuming that alone makes it linearizable? Per this chapter, that assumption is very likely false.
- If you use a coordination service today, is every feature you use it for one that actually requires consensus, or could some be safely moved to a simpler, cached alternative?

## Glossary (chapter-specific, beginner-oriented)

- **Causality**, the rule that cause must come before effect (for example, a question must appear before its answer).
- **Single-copy illusion**, another way to describe linearizability: multiple replicas behave externally like one single copy.
- **Split-brain**, two nodes both believing they are the leader at the same time (prevented by epoch numbers + majority quorums in consensus).
- **Total order broadcast**, a messaging primitive that delivers the exact same messages in the exact same order to every node (equivalent to consensus).

## Practice

- Exercises: [[Chapter 10 - Exercises]] · Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]] · Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]] · Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards for this chapter: tagged `#flashcards/ddia/ch10` in [[Designing Data-Intensive Applications - Flashcards]]

## Video

- ["Distributed Systems 7.2: Linearizability" — Martin Kleppmann's Cambridge course (YouTube)](https://www.youtube.com/watch?v=noUNH3jDLC0) — part of the book's own co-author's university lecture series, directly covering this chapter's central topic; confirmed as a real, correctly titled video before including it.

## Sources (external, beyond the book)

- ["Distributed Systems lecture series" by Martin Kleppmann — Class Central](https://www.classcentral.com/course/youtube-distributed-systems-lecture-series-53062)

## Footnotes

[^4]: The sports-website example and the chapter's broader critique of the CP/AP classification scheme are both drawn from the book's own cited source: Martin Kleppmann, "Please Stop Calling Databases CP or AP," martin.kleppmann.com, May 2015.

## Claude's pick — what I'd flag as most important

- The single most load-bearing fact in this chapter is that quorum reads/writes (w + r > n) do **not** guarantee linearizability — a very common and easy-to-make assumption that Figure 10-6 disproves directly.
- The Attiya-Welch result (linearizable response time is bounded below by network delay uncertainty) deserves to be remembered as a hard mathematical limit, not an engineering gap, every time a "why can't we just make it faster" conversation about strong consistency comes up.
- The chapter's own skepticism toward the CAP theorem is worth internalizing over the popular "pick two" framing most engineers learn first — it's a historically important but narrowly-scoped result, not a general design principle.

## Related

- Previous: [[Chapter 9 - The Trouble with Distributed Systems]]
- Next: [[Chapter 11 - Batch Processing]]
- MOC: [[Designing Data-Intensive Applications - MOC]]
- Worked example: [[Chapter 10 - Lamport Clock Simulation]]
- Practice: [[Chapter 10 - Exercises]], [[Chapter 10 - Quiz]], [[Chapter 10 - First-Principles Assignments]]
