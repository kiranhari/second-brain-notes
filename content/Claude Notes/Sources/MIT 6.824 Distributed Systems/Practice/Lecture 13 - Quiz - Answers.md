---
title: "Lecture 13 — Quiz — Answers"
tags: [practice, mit-6824, lecture13, quiz, answers]
---

# Lecture 13 — Quiz — Answers

Main note: [[Lecture 13 - Spanner]]. Questions: [[Lecture 13 - Quiz]].

## Medium

**M1. B** — Two-phase commit over Paxos-replicated participants, and synchronized time for efficient read-only transactions.
Why B: this is stated almost verbatim in the lecture's opening minute. Why not the others: A, C, and D describe real distributed-systems techniques, but none are what the lecture credits as Spanner's two signature ideas — vector clocks/gossip (A) and CRDTs (C) belong to eventually-consistent systems not covered here, and sharding/caching (D) are generic infrastructure, not Spanner's distinguishing contributions.

**M2. B** — Only at the Paxos leader of the relevant shard.
Why B: the lecture explicitly says "the locks are maintained... the read locks in Spanner are maintained only in the Paxos leader." Why not the others: A and C describe designs Spanner doesn't use (follower-held locks or a separate lock manager would reintroduce coordination problems the leader-based design avoids); D is wrong because the client never holds the authoritative lock state — it would lose it on a crash.

**M3. C** — A pair `[earliest, latest]` bounding the true time.
Why C: this is TrueTime's defining feature, stated directly in the lecture and the main note. Why not the others: A is the opposite of TrueTime's whole point (it explicitly refuses to claim nanosecond precision); B describes Lamport/logical clocks, a different mechanism from an earlier part of the course, not TrueTime; D confuses TrueTime with a commit-index or watermark, which is a different concept.

**M4. C** — A crashed coordinator blocking every transaction it was managing, indefinitely, with locks held.
Why C: the lecture calls this "widely hated" about 2PC and explicitly frames Spanner's Paxos-replicated coordinator as the fix. Why not the others: A describes a different (and not actually solved by replication alone) class of partition issue; B is simply false — 2PC supports arbitrarily many participants; D is a real cost of Spanner's design but isn't the problem replicating the coordinator fixes (replication doesn't reduce cross-datacenter latency, it only removes the single-point-of-failure).

**M5. C** — Overwhelmingly read-only transactions (billions), with far fewer read-write transactions (millions).
Why C: the lecture cites Table 6 directly for this. Why not the others: A, B, and D all contradict the specific figures the lecture quotes, and this workload skew is exactly why the read-only design received so much extra engineering effort.

**M6. B** — If transaction A finishes committing and transaction B starts afterward in real time, B must see A's writes.
Why B: this is the lecture's own definition, used throughout the note. Why not the others: A, C, and D are plausible-sounding but invented alternatives not found anywhere in the lecture's actual definition.

## Hard

**H1. B** — Because the resulting combination of values (Y from T1, X from T2) doesn't match any possible one-at-a-time ordering of T1, T2, and T3.
Why B: the lecture's own argument is exactly this — there are only two candidate serial positions for T3 relative to T1 and T2, and neither reproduces the actual mixed result T3 obtained. Why not the others: A invents a replica-divergence explanation not present in the example (the example is about timing, not replica divergence); C invents lock-mode incompatibility, irrelevant to a read-only transaction that uses no locks at all; D is false — T3 genuinely is read-only in the example, that's the whole point of showing the naive read-only design breaks.

**H2. A** — It guarantees a replica never answers a read for a timestamp it isn't yet certain to have fully caught up to, delaying the reader if necessary.
Why A: this is precisely the safe-time mechanism as described in the lecture (leaders send log entries in strictly increasing timestamp order; a replica delays until it's caught up). Why not the others: B invents an unrelated coordinator-abort timeout; C confuses safe time with garbage collection, a separate (and, per the lecture, unspecified) policy; D conflates two genuinely distinct mechanisms — safe time concerns read-only transactions reading from followers, commit-wait concerns read-write transactions' own commit timing.

**H3. B** — The transaction is simply delayed (via the safe-time mechanism) until the local replica catches up to that timestamp — correct, but slower.
Why B: the lecture explicitly separates the "too big" (slow, but correct) case from the "too small" (genuinely incorrect) case — a fast clock only costs latency. Why not the others: A describes the "too slow" case, the opposite of what's asked; C invents a reaction (abort) the lecture never describes for this situation; D is false — read-only transactions depend entirely on their chosen timestamp.

**H4. B** — Because different computers independently choose timestamps, and nothing ties those timestamps to the real-time order in which events actually happened, unless the timestamps are synchronized and bounded.
Why B: this is the lecture's own explicit "two-piece decomposition" (section 14 of the main note). Why not the others: A is an unrelated, invented claim about fault tolerance; C is false — the lecture shows both guarantees can coexist, just not from snapshot isolation alone; D is false — Spanner's snapshot isolation design specifically avoids locks for read-only transactions, so there's no lock-based conflict with external consistency.

**H5. C** — Either order is permitted — external consistency imposes no constraint between genuinely concurrent transactions.
Why C: this is exactly the resolution of the T2/T3 "why is it okay to read an old value" discussion in the lecture — external consistency only constrains transactions that don't overlap in time. Why not the others: A and B both invent a mandatory ordering that external consistency's actual definition does not require; D invents a tie-breaking rule (transaction ID) never mentioned in the lecture.

## Very Hard

**V1. B** — It could allow a read-only transaction that starts at the exact boundary moment to end up with a timestamp equal to, rather than strictly greater than, T1's — requiring careful tie-breaking, but this edge case is explicitly addressed in Spanner's real-world documentation (simultaneous-timestamp transactions are treated as having no causal relationship).
Why B: the community-research section of the main note cites Google's own Cloud Spanner documentation on exactly this edge case — equal timestamps are possible and are treated as concurrent, with no defined happens-before relationship, which is consistent with external consistency only constraining non-overlapping transactions. Why not the others: A is false — in principle two calls could return abutting intervals making `≥` vs `>` matter at the boundary; C overstates the consequence — equal timestamps don't "break" external consistency, they fall into the explicitly-concurrent case where no ordering is required; D is unrelated to the question asked.

**V2. B** — The leader can accept the request and attempt the protocol, but can never gather a majority acknowledgment for its `Prepare`/commit messages, so the transaction can never actually commit — it simply stalls, without violating correctness.
Why B: this directly combines this lecture's 2PC-over-Paxos mechanism with Lecture 6's majority-overlap safety argument — a minority leader can accept work but never commit it, which is safe (if unavailable). Why not the others: A contradicts the majority requirement fundamental to Paxos/Raft; C describes exactly the split-brain scenario Raft/Paxos's majority rule is designed to prevent, and would only happen if the majority requirement were violated, which it isn't here; D invents a redirection mechanism not described anywhere in the lecture.

**V3. B** — T1's commit-wait simply continues using whatever `TT.now()` returns going forward (now with wider intervals); the loop's exit condition — current `earliest > T1.timestamp` — still correctly certifies that true time has passed T1's timestamp regardless of how wide future intervals are, so correctness is unaffected, only the wait may take a bit longer.
Why B: the commit-wait loop's correctness depends only on the *current* call's `earliest` exceeding the *fixed* chosen timestamp — it never depended on ε staying constant, so a later widening only changes how long the loop takes to satisfy that condition, not whether satisfying it is meaningful. Why not the others: A, C, and D all invent unnecessary restart/invalidation behavior that the actual mechanism (a simple polling loop with a fixed comparison target) doesn't require.

**V4. B** — Both are defined in terms of a real-time ordering constraint: a total order over operations/transactions that respects the real-time order in which non-overlapping ones completed and started, with no requirement placed on genuinely concurrent ones.
Why B: Lecture 8's definition of linearizability (a total order respecting real time, where a read sees the most recent preceding write) and this lecture's external consistency (a transaction finishing before another starts must have its writes seen) are structurally the same kind of guarantee applied to transactions instead of individual reads/writes — which is exactly why the lecturer answers "yes" when asked if they're equivalent. Why not the others: A dismisses a genuine structural parallel; C invents a scope restriction not actually present (linearizability as covered in Lecture 8 is about histories of operations generally, and Spanner's external consistency generalizes the identical idea to transactions); D is false — external consistency is not about allowing stale reads, it specifically forbids them for non-concurrent transactions.

**V5. B** — No — even though 2PL/2PC alone serializes read-write transactions correctly regardless of clock accuracy, the timestamp a read-write transaction chooses becomes the version-tag later read-only transactions rely on via snapshot isolation, so its correctness (that it reflects a real, provably-past moment via commit-wait) matters to every future read-only transaction, even though it doesn't matter to the read-write transaction's own serialization with other read-write transactions.
Why B: this is the connective tissue between sections 5 (read-write transactions) and 8–13 (read-only transactions via snapshot isolation) in the main note — the read-write transaction's timestamp is irrelevant to *its own* correctness (2PL/2PC handles that) but essential to *every future read-only transaction's* correctness, which is exactly why commit-wait (a mechanism that exists only because of this timestamp) is required even though plain 2PC never needed it before Spanner. Why not the others: A and C both ignore this downstream dependency entirely; D is factually wrong — read-write transactions do receive timestamps, per the start rule.
