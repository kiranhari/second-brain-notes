---
title: "Lecture 13 — Quiz"
tags: [practice, mit-6824, lecture13, quiz]
---

# Lecture 13 — Quiz

Multiple choice, four options each, no answers in this file — see [[Lecture 13 - Quiz - Answers]]. Main note: [[Lecture 13 - Spanner]].

## Medium

**M1.** What are the two "neat ideas" the lecture says Spanner uses to make wide-area distributed transactions practical?
A. Vector clocks and gossip-based replication
B. Two-phase commit over Paxos-replicated participants, and synchronized time for efficient read-only transactions
C. Eventual consistency and conflict-free replicated data types
D. Sharding by hash range and client-side caching

**M2.** In Spanner's read-write transaction protocol, where are read locks maintained?
A. On whichever replica the client happens to contact
B. Only at the Paxos leader of the relevant shard
C. At a separate, dedicated lock-manager service
D. On the client itself, until commit

**M3.** What does Spanner's TrueTime `TT.now()` call return?
A. A single precise timestamp, accurate to the nanosecond
B. A logical (Lamport) clock value with no relation to wall-clock time
C. A pair `[earliest, latest]` bounding the true time
D. The time of the last committed transaction on that server

**M4.** What specific problem with ordinary two-phase commit does Spanner's design address by making the transaction coordinator Paxos-replicated?
A. The two-phase commit protocol's vulnerability to network partitions during the prepare phase
B. The fact that 2PC cannot support more than two participants
C. A crashed coordinator blocking every transaction it was managing, indefinitely, with locks held
D. The latency cost of cross-data-center messages

**M5.** According to the lecture, what did the measured workload (per the paper's Table 6) look like for the system that motivated Spanner's design?
A. Roughly equal numbers of read-only and read-write transactions
B. Overwhelmingly read-write transactions, with few read-only ones
C. Overwhelmingly read-only transactions (billions), with far fewer read-write transactions (millions)
D. Almost entirely administrative/schema-change operations

**M6.** What is "external consistency," as defined in the lecture?
A. Consistency between a database and an external audit log
B. If transaction A finishes committing and transaction B starts afterward in real time, B must see A's writes
C. The requirement that all replicas apply writes in the same order, regardless of timing
D. A guarantee that external (non-Google) clients see the same data as internal clients

## Hard

**H1.** In the lecture's T1/T2/T3 example (section 7 of the main note), why does having T3 simply read "the latest value" of X and Y produce a non-serializable result?
A. Because T3 reads X and Y from different replicas that have diverged permanently
B. Because the resulting combination of values (Y from T1, X from T2) doesn't match any possible one-at-a-time ordering of T1, T2, and T3
C. Because T1 and T2 used incompatible lock modes
D. Because T3 is a read-write transaction disguised as read-only

**H2.** What is the role of "safe time" in Spanner's read-only transaction design?
A. It guarantees a replica never answers a read for a timestamp it isn't yet certain to have fully caught up to, delaying the reader if necessary
B. It specifies the maximum time a transaction coordinator may wait before aborting
C. It is the time window during which a server is permitted to garbage-collect old multi-version records
D. It is an alternate name for the commit-wait period

**H3.** A read-only transaction's clock is running fast (its chosen timestamp is somewhat ahead of true time), but TrueTime's reported uncertainty bound is still accurate. What is the practical consequence, per the lecture?
A. A correctness violation: the transaction may miss writes it was required to see
B. The transaction is simply delayed (via the safe-time mechanism) until the local replica catches up to that timestamp — correct, but slower
C. The transaction immediately aborts
D. No effect at all, since read-only transactions ignore clock values

**H4.** Why does snapshot isolation alone (multi-version storage plus per-transaction timestamps) fail to guarantee external consistency in a distributed system, even though it does guarantee serializability?
A. Because multi-version storage cannot be made fault-tolerant
B. Because different computers independently choose timestamps, and nothing ties those timestamps to the real-time order in which events actually happened, unless the timestamps are synchronized and bounded
C. Because serializability and external consistency are mathematically incompatible
D. Because snapshot isolation requires locks, which conflict with external consistency's requirements

**H5.** Two transactions, T1 (read-write) and T2 (read-only), are concurrent — meaning their real-time execution intervals overlap, with neither one finishing before the other starts. What does external consistency require about their relative serial order?
A. T2 must always be ordered before T1
B. T1 must always be ordered before T2
C. Either order is permitted — external consistency imposes no constraint between genuinely concurrent transactions
D. The transaction with the lower transaction ID must come first

## Very Hard

**V1.** Suppose Spanner's commit-wait rule were changed so that a read-write transaction waits until `TT.now().earliest ≥ T1.timestamp` (using `≥` instead of the actual rule's strict `>`). Combined with the start rule (timestamp = `latest` of `TT.now()` at commit-start), what is the consequence?
A. No consequence — `≥` and `>` are equivalent here because TrueTime intervals never have exactly matching endpoints across calls
B. It could allow a read-only transaction that starts at the exact boundary moment to end up with a timestamp equal to, rather than strictly greater than, T1's — requiring careful tie-breaking, but this edge case is explicitly addressed in Spanner's real-world documentation (simultaneous-timestamp transactions are treated as having no causal relationship)
C. It always breaks external consistency with no possible fix
D. It makes commit-wait unnecessary entirely

**V2.** A Paxos group's leader for shard X is partitioned away from a majority of its own followers, but a client can still reach it directly over the network. The client attempts a read-write transaction touching X. What is the correct analysis, combining this lecture with Lecture 6's majority-overlap reasoning?
A. The leader will successfully commit the transaction because it can still reach the client
B. The leader can accept the request and attempt the protocol, but can never gather a majority acknowledgment for its `Prepare`/commit messages, so the transaction can never actually commit — it simply stalls, without violating correctness
C. The leader will incorrectly commit the transaction using only its own vote, causing a split-brain
D. The transaction will be silently redirected to a different shard

**V3.** Consider a read-write transaction T1 with chosen timestamp 104 (per the worked numeric example in [[Lecture13-truetime-commit-wait-worked-example]]) and ε = 7ms. If ε were to double to 14ms for all future TrueTime calls (but T1 already chose its timestamp using the old, narrower ε), what happens to T1's *already-in-progress* commit-wait, and why does this not threaten correctness?
A. T1's commit-wait would need to restart from scratch with the new ε, or else correctness is violated
B. T1's commit-wait simply continues using whatever `TT.now()` returns going forward (now with wider intervals); the loop's exit condition — current `earliest > T1.timestamp` — still correctly certifies that true time has passed T1's timestamp regardless of how wide future intervals are, so correctness is unaffected, only the wait may take a bit longer
C. T1 must abort and restart with a freshly chosen timestamp
D. Widening ε retroactively invalidates T1's already-chosen timestamp of 104

**V4.** Why does the lecture treat "external consistency equals linearizability" (per the lecturer's own answer to a student question) as a reasonable claim, given what you know about linearizability from Lecture 8?
A. It isn't reasonable; the two concepts are unrelated
B. Both are defined in terms of a real-time ordering constraint: a total order over operations/transactions that respects the real-time order in which non-overlapping ones completed and started, with no requirement placed on genuinely concurrent ones
C. Linearizability only applies to single-object systems, while external consistency applies to multi-object transactions, so they cannot be equated
D. External consistency is strictly weaker than linearizability because it allows stale reads

**V5.** The lecture states that read-write transactions "don't care" about clock synchronization because they use two-phase locking and two-phase commit rather than snapshot isolation. Does this mean a read-write transaction's chosen timestamp (assigned via the start rule at commit-start) is functionally irrelevant to anyone other than that same transaction?
A. Yes — the timestamp is purely a formality with no downstream use
B. No — even though 2PL/2PC alone serializes read-write transactions correctly regardless of clock accuracy, the timestamp a read-write transaction chooses becomes the version-tag later read-only transactions rely on via snapshot isolation, so its correctness (that it reflects a real, provably-past moment via commit-wait) matters to every future read-only transaction, even though it doesn't matter to the read-write transaction's own serialization with other read-write transactions
C. Yes, because read-only transactions never interact with read-write transactions' timestamps
D. No, because read-write transactions do not actually receive timestamps in Spanner
