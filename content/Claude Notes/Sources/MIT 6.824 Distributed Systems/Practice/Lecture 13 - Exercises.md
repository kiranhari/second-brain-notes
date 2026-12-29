---
title: "Lecture 13 — Exercises"
tags: [practice, mit-6824, lecture13]
---

# Lecture 13 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 13 - Exercises - Answers]]. Main note: [[Lecture 13 - Spanner]].

1. **Coordinator failure mid-commit.** A read-write transaction T spans shards A, B, and C; shard B's Paxos group is acting as transaction coordinator. All three shards' leaders have sent "yes" votes, and B's leader has just finished logging the commit decision into its own Paxos log (reaching a majority) when B's leader process crashes. Trace through what happens next: does T eventually commit or abort? What has to happen for A and C to find out the outcome? What would have gone differently if B's leader had crashed *before* logging the commit decision?

2. **Designing a minority-partition scenario.** Describe a network partition affecting one of Spanner's three-replica Paxos groups such that (a) the group's leader is cut off from a majority of its own followers, and (b) a client using that group for a read-write transaction is also cut off from the rest of the system. What does the client observe? Does this violate external consistency? Why or why not?

3. **Tracing snapshot isolation without TrueTime.** Suppose Spanner used snapshot isolation (multi-version storage + per-transaction timestamps) but assigned timestamps using each server's own *unsynchronized* local clock (no TrueTime, no commit-wait). Construct a concrete scenario, with specific (even if wrong) timestamps, where this setup still gives every read-only transaction a valid serializable result, but violates external consistency. Explain precisely which guarantee survives and which doesn't, and why.

4. **Safe time under a slow follower.** A read-only transaction reads from a local replica that is a Paxos follower currently 40ms behind its leader (in terms of the most recent log entry it has received). The transaction's chosen timestamp corresponds to "right now." Walk through, step by step, what the safe-time mechanism does, how long (roughly) the reader is delayed, and what would happen instead if the replica had no safe-time mechanism and simply answered immediately with whatever data it had.

5. **Changing commit-wait's trigger condition.** Suppose an engineer proposes changing the commit-wait rule so that a read-write transaction waits until `TT.now().latest` (instead of `.earliest`) exceeds its own timestamp, reasoning that this is "even more conservative." Is this change correct, too conservative, or actually incorrect? Justify your answer using the same kind of inequality-chain reasoning used in [[Lecture 13 - Spanner]] section 13.

6. **Read-only transaction with a stale clock, concretely.** A client's local clock has drifted to be 500ms behind true time, but TrueTime's reported uncertainty (`ε`) is only 10ms — i.e., the client's `TT.now()` calls are *wrong by far more than the system believes is possible*. Walk through what a read-only transaction issued by this client would actually see, and explain exactly which of Spanner's guarantees breaks, and why the system has no way to detect that this has happened.
