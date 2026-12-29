---
title: "MIT 6.824 Distributed Systems — Cheat Sheet"
tags: [book-notes, cheat-sheet, distributed-systems, course-notes]
status: done
---

# MIT 6.824 Distributed Systems — Cheat Sheet

One dense, low-prose reference page. Every named system/paper, one line each, organized by lecture number, linking back to its full unit note. See [[MIT 6.824 Distributed Systems - MOC]] for the narrative version.

## If you're trying to understand X, see lecture Y

| You're trying to... | See |
|---|---|
| Avoid split-brain (two nodes both think they're in charge) | L6 (Raft majority overlap), L4 (VMware FT's test-and-set, and its admitted limits) |
| Get strong consistency across datacenters/continents | L13 (Spanner + TrueTime) |
| Replicate without a majority-vote leader | L9 (CRAQ chain replication), L11 (Frangipani's lock-service recovery) |
| Scale read throughput past what one leader can serve | L8 (ZooKeeper drops linearizable reads), L10 (Aurora read replicas) |
| Decide between locking and optimistic concurrency | L12 (2PL) vs. L14 (FaRM/OCC) |
| Make atomic commits across multiple shards/machines | L12 (2PC) |
| Fix 2PC's "coordinator crash blocks everyone" problem | L13 (Paxos-replicate the coordinator) |
| Build a cache that doesn't go stale forever | L16 (Memcached leases, invalidate-not-update) |
| Get consistency without ever leaving your own datacenter | L17 (COPS causal+ consistency) |
| Recover from a crash without re-running everything | L7 (Raft snapshotting), L15 (Spark lineage recompute) |
| Detect (not prevent) a lying server | L18 (Certificate Transparency fork consistency) |
| Reach consensus with anonymous/untrusted/open membership | L19 (Bitcoin proof-of-work) |
| Build naming/identity without a central authority | L20 (Blockstack) |
| Reason about a race condition in your own Go code | L2, L5 (goroutines, mutexes, the two real Raft-lab bugs) |
| Understand quorums (why R+W>N works) | L10 (Aurora's N/W/R=6/4/3), compare to L6's majority-of-all |

## Lecture-by-lecture definitions

**L1 — Introduction / MapReduce**
- *MapReduce* — programmer writes pure `Map`/`Reduce` functions; framework handles distribution, scheduling, shuffle, and failure. [[Lecture 1 - Introduction]]
- *Scalable speedup* — N× machines → N× throughput, bounded by whatever single resource isn't multiplied (DB, network switch).
- *Availability* vs. *recoverability* — keeps serving through failure, vs. pauses then resumes correctly.
- *Shuffle* — the one genuinely networked step: regrouping map output by key for reduce.

**L2 — RPC and Threads**
- *Goroutine* — Go's lightweight thread; cheap enough to spawn liberally. [[Lecture 2 - RPC and Threads]]
- *Race* — unsynchronized shared access with ≥1 writer; passes tests silently, caught only by `-race` or careful invariant reasoning.
- *Closure-over-loop-variable bug* — closures capture the variable, not its value at creation time — the most common Lab 1 bug.
- *Channel* — synchronous, internally mutex-protected message pipe; an alternative to locks, not a complement.

**L3 — GFS**
- *GFS* — single master (metadata) + dumb chunkservers (64MB chunks) + primary/lease writes; buys scale and simplicity by accepting weak ("defined") consistency. [[Lecture 3 - GFS]]
- *Lease* — time-bounded exclusive write authority; "can't detect failure, only time it out" — reused conceptually by every later leader/primary design.
- *Version number* — distinguishes stale replicas after a master-driven reassignment; non-volatile, written before use.
- *Record append* — append-anywhere write that tolerates duplicates/padding instead of paying for exactly-once.

**L4 — Primary-Backup Replication (VMware FT)**
- *VMware FT* — replicates a whole VM at the instruction level by forwarding only non-deterministic inputs to a backup. [[Lecture 4 - Primary-Backup Replication]]
- *Output rule* — withhold any externally visible output until the backup has acked receipt of the log entry that caused it; the single most reused idea in the course (every later commit-before-reply design is a version of this).
- *Split-brain fix via test-and-set* — external atomic arbitration flag; Morris admits this only *relocates* the single point of failure, doesn't eliminate it (fixed properly by Raft).

**L5 — Go, Threads, and Raft**
- *"Locks protect invariants, not variables"* — the reframing that matters most for debugging Raft. [[Lecture 5 - Go, Threads, and Raft]]
- *Lock-across-RPC bug* — holding a mutex across a blocking network call risks deadlock/serialization; the #1 real Lab 2/3 bug.
- *Stale-term/role bug* — re-validate term and role immediately after reacquiring a lock released around an RPC; state may have changed underneath you.

**L6 — Fault Tolerance: Raft (1)**
- *Raft* — consensus protocol: elect one leader per term, commit log entries only once replicated to a majority. [[Lecture 6 - Fault Tolerance Raft (1)]]
- *Majority overlap* — any two majorities of 2F+1 servers share ≥1 server, so two conflicting decisions can never both reach quorum — the mathematical fix for split-brain.
- *Term* — a span of time with at most one leader; used to detect and discard stale leadership.

**L7 — Fault Tolerance: Raft (2)**
- *nextIndex backtracking* — a new leader forces each follower's log to match its own by probing backward until logs agree, then overwriting the rest. [[Lecture 7 - Fault Tolerance Raft (2)]]
- *Commit-own-term-only rule* — a leader may only commit (via majority count) entries from its *own* current term, never infer commitment of an older-term entry purely by replication count (Figure 8 danger).
- *Snapshot / InstallSnapshot RPC* — log compaction so replay doesn't grow unboundedly; the one part of Raft the lecturer admits is "genuinely messy."

**L8 — ZooKeeper**
- *ZooKeeper* — coordination service; linearizable writes + FIFO client ordering + ordered watches, but reads are **not** linearizable by default (can be stale) to get scale. [[Lecture 8 - Zookeeper]]
- *Zab* — ZooKeeper's internal replication protocol, "almost identical to Raft."
- *zxid* — monotonic per-write ID clients use to detect/bound staleness; `sync()` is the escape hatch for a guaranteed-fresh read.
- *Watch* — ordered, one-shot change notification; the primitive client "recipes" (locks, leader election, ready-files) are built from.

**L9 — More Replication, CRAQ**
- *Chain replication* — writes flow head→tail through every replica in a fixed order; commit = reaching the tail, not a majority vote. [[Lecture 9 - More Replication, CRAQ]]
- *CRAQ* — Chain Replication with Apportioned Queries; nodes tag versions dirty/clean so **any** node (not just the tail) can answer reads, at the cost of needing an external configuration manager.
- *Configuration manager* — the (typically Raft/Paxos/ZooKeeper-backed) authority deciding chain membership/order.

**L10 — Cloud Replicated DB, Aurora**
- *Aurora* — ships only small redo-log records (not full 8KB pages) to a quorum of storage nodes; 35x MySQL-on-mirrored-EBS throughput because network bytes, not server count, was the bottleneck. [[Lecture 10 - Cloud Replicated DB, Aurora]]
- *N/W/R quorum* — write to W of N replicas, read from R, with R+W>N guaranteeing any read overlaps the latest write; Aurora uses 6/4/3.
- *Protection Group* — ~10GB shard; sharding the log (not the whole DB) lets failures be repaired by fast parallel re-replication of just the lost shard.

**L11 — Cache Consistency, Frangipani**
- *Frangipani* — one distributed lock service does cache coherence, atomicity, and crash recovery simultaneously, over a shared virtual disk (Petal). [[Lecture 11 - Cache Consistency Frangipani]]
- *No-cache-without-lock invariant* — a node may only cache data it currently holds the lock for; lock revoke forces write-back.
- *Log-in-shared-storage* — the write-ahead log lives in Petal, not local disk, so another workstation can replay a crashed one's log and finish its work.

**L12 — Distributed Transactions**
- *2PL* — two-phase locking: acquire-only phase, then release-only phase; gives serializability. [[Lecture 12 - Distributed Transactions]]
- *2PC* — two-phase commit: prepare (durable vote) then commit/abort; gives atomicity across shards, but a "yes" voter can block indefinitely if the coordinator crashes before resolving.
- *2PC vs. Raft* — 2PC needs *every* participant to do the same work; Raft needs only a *majority* — different problems, not competing solutions to the same one.

**L13 — Spanner**
- *Spanner* — runs 2PC over Paxos-replicated participant groups (removing 2PC's coordinator-crash blocking) and uses TrueTime to assign timestamps with external consistency. [[Lecture 13 - Spanner]]
- *TrueTime / TT.now()* — returns an honest `[earliest, latest]` uncertainty interval instead of a single clock value.
- *Commit-wait* — delay a commit until `earliest > chosen timestamp`, converting "we don't know exactly when" into "provably happened before now."
- *Snapshot isolation* — multi-version reads "as of" a timestamp; gives serializability on its own, even without TrueTime (TrueTime+commit-wait adds *external* consistency on top).

**L14 — Optimistic Concurrency Control (FaRM)**
- *FaRM* — ~100x Spanner's per-transaction latency via one-sided RDMA (zero remote CPU involvement) + no geo-replication. [[Lecture 14 - Optimistic Concurrency Control]]
- *One-sided RDMA* — remote NIC reads/writes memory directly, bypassing the remote CPU entirely — which is exactly why FaRM *can't* do remote locking, and is forced into OCC.
- *OCC* — read without locking, buffer writes locally, validate a packed version+lock word via atomic CAS at commit time; abort on conflict instead of blocking.

**L15 — Big Data, Spark**
- *Spark / RDD* — immutable distributed collection built lazily via a recorded lineage graph (DAG) of deterministic transformations. [[Lecture 15 - Big Data Spark]]
- *Narrow vs. wide transformation* — narrow = per-partition, cheap to recompute on failure; wide = needs a shuffle/sync barrier, expensive to recompute.
- *cache()/persist()* — materialize an RDD's output instead of recomputing it from lineage every time it's needed again.

**L16 — Cache Consistency, Memcached**
- *Memcached at Facebook* — a dumb, database-agnostic lookaside cache; the app checks the cache, falls through to the DB on miss, and fills the cache itself. [[Lecture 16 - Cache Consistency Memcached]]
- *Invalidate (delete), never update* — delete is idempotent and order-independent; a stale `set` after a delete would silently resurrect wrong data.
- *Lease* — token given to the first thread that misses a key; collapses a thundering herd of simultaneous misses into one DB query.
- *Gutter server* — idle fallback pool absorbing load when a real memcached server dies, preventing a full cache-miss stampede on the DB.

**L17 — COPS, Causal Consistency**
- *COPS* — clients track a "context" (key-version pairs read/written) and attach it to every write; remote datacenters delay applying a write until its dependencies are locally visible. [[Lecture 17 - COPS Causal Consistency]]
- *Causal+ consistency* — causal ordering, plus a deterministic last-writer-wins rule (Lamport clocks) for resolving genuinely concurrent conflicts.
- *Cascading dependency wait* — a hidden cost: one write's dependency chain can transitively delay visibility far more than it looks like at a glance.

**L18 — Fork Consistency, Certificate Transparency**
- *Certificate Transparency (CT)* — a public, append-only Merkle-tree log of issued TLS certificates that a malicious CA/log can't quietly falsify without leaving proof. [[Lecture 18 - Fork Consistency Certificate Transparency]]
- *Signed Tree Head (STH)* — a signed Merkle root; a non-repudiable commitment to one specific log history.
- *Fork consistency* — once a client is shown one version of history, it's "pinned" to that fork — any later attempt to show it a different, incompatible history is detectable (via gossip), even though it isn't always *preventable* in advance.

**L19 — Bitcoin**
- *Bitcoin* — solves consensus under open, anonymous, possibly-malicious membership by replacing "majority of known servers" with "majority of CPU/energy spent" (proof-of-work). [[Lecture 19 - Bitcoin]]
- *Proof of work / mining* — find a nonce making the block's hash have N leading zero bits; the scarce resource substituting for a vote.
- *Longest-chain rule* — always extend the chain with the most cumulative work; gives *probabilistic* convergence, not Raft's mathematical guarantee — don't conflate the two.
- *Confirmations* — extra blocks mined on top of a transaction, turning "probably final" into "economically infeasible to reverse."

**L20 — Blockstack**
- *Blockstack* — decouples *ordering* (piggybacked on real Bitcoin transactions) from *data storage* (off-chain, user-owned, referenced by hash+signature). [[Lecture 20 - Blockstack]]
- *Zooko's triangle* — a naming system can't easily be unique/global, human-readable, *and* decentralized all at once; Blockstack trades on-chain first-come-first-served registration for the first two, decentralization for the third.
- *Secret-validation problem* — a purely client-side architecture has no trusted referee for comparing two parties' private data (e.g. sealed auction bids) — a real expressiveness ceiling, not a bug to be patched.

## See also
- [[MIT 6.824 Distributed Systems - MOC]] — narrative overview, lecture-dependency diagram, vault structure
- [[MIT 6.824 Distributed Systems - Canvas]] — visual skim of every lecture's gist
- [[MIT 6.824 Distributed Systems - Links]] — every external link used across the course
- [[MIT 6.824 Distributed Systems - Flashcards]] — spaced-repetition deck
