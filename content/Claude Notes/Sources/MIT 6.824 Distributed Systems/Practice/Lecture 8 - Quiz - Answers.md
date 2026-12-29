---
title: "Lecture 8 — Quiz — Answers"
tags: [book-notes, practice, mit-6824, lecture8, answers]
---

# Lecture 8 — Quiz — Answers

Answer key and explanations for [[Lecture 8 - Quiz]].

## Medium

**M1. Correct answer: B.**
Linearizability is defined precisely as the existence of a total order over all operations that (1) respects real time (an operation that finished before another started must come first) and (2) has every read return the value of the most recently preceding write in that order. A is close but wrong because it ignores the real-time ordering requirement entirely. C describes a much stronger, unnecessary condition (replicas can transiently differ as long as clients never observe it). D is irrelevant to the definition.

**M2. Correct answer: C.**
The lecture is explicit: every request (read or write) has to go through the leader, and the leader has to forward a copy of every request to every replica — so adding replicas adds more outgoing work for the leader without subtracting any of its existing work, making throughput roughly inversely proportional to server count. A and B contradict the lecture's stated result. D is wrong in the *naive* design under discussion — reads haven't yet been moved off the leader at this point in the argument.

**M3. Correct answer: B.**
This is the paper's Section 2.3 guarantee, discussed at length in the note: writes are linearizable, and FIFO client order holds (each client's own ops happen in the order it issued them). A overstates the guarantee (full linearizability is explicitly NOT what ZooKeeper offers). C and D are both wrong — C's "reads always fresh" directly contradicts the lecture's central point, and D's "eventually consistent, no ordering" undersells the real guarantees ZooKeeper does provide.

**M4. Correct answer: B.**
A zxid is essentially a log-entry/transaction sequence number, used to let clients and replicas compare "how far along" any given state or watch registration is. A, C, and D describe unrelated or nonexistent properties.

**M5. Correct answer: B.**
`sync()` is injected into the replicated log as if it were a write (without changing data), and subsequent reads from that client are then guaranteed (by FIFO client order) to reflect state at least as current as where the sync landed. A, C, and D describe mechanisms not discussed in (or inconsistent with) the lecture.

## Hard

**H1. Correct answer: C.**
FIFO client order requires that this client's reads never go backward in zxid. R2 must not hand back anything reflecting less than zxid 40 for this client — it must delay, or otherwise decline, until it has caught up (or redirect, per the lecture's own admitted uncertainty about the exact mechanism — but "just answer with stale zxid 35 data" is specifically ruled out). A directly violates the guarantee. B and D are not supported by anything in the lecture — there is no "permanently stuck with one replica" rule, and no silent-forwarding mechanism described.

**H2. Correct answer: C.**
This is exactly the scenario the note walks through in Part 4: without a watch, the worker has no way to know the master started a second update mid-read, so it can end up reading a damaged mix of old and new files. A is wrong — the worker does see `ready` exists initially; the problem happens afterward. B and D describe failure modes not discussed and inconsistent with the scenario (ZooKeeper allows sequential writes from one client; nothing about this scenario involves data loss from a crash).

**H3. Correct answer: B.**
The lecture states that at a high level, because every request still goes through the one leader (who still has to send it out to every replica regardless of what key it touches), exploiting commutativity doesn't help in this basic framework — though the lecturer flags it as a useful idea other systems do exploit. A is factually wrong (nothing rules out commutative operations). C is a non-sequitur. D is not stated anywhere.

**H4. Correct answer: C.**
Writes go through the leader and are committed in client-specified order (useful especially for asynchronous write sequences); reads bypass the leader and go to arbitrary replicas, with the only guarantee being per-client monotonic forward movement through log position — not an ordering relative to other clients' reads. A is wrong (there is a real, substantive difference). B invents an irrelevant criterion (IP address). D reverses the actual guarantee (writes, not reads, are the linearizable half).

**H5. Correct answer: B.**
This mirrors the Raft mechanism from Lectures 6–7: an entry can be present in a replica's log without that replica yet knowing it has been committed (reached a majority), since commit-notification can lag the entry itself. A and C are factually wrong per the lecture's own description of Zab as closely resembling Raft's log mechanics. D is wrong — the entire point of this part of the lecture is that replicas OTHER than the leader do answer reads.

## Very Hard

**V1. Correct answer: B.**
Since A's two writes are sequential (not concurrent), real time fully determines their order: write(1) then write(2). B's read, occurring after both complete, must — by the value rule — see the most recently preceding write in the total order, which is 2. Seeing 1 instead violates this, making the history not linearizable. A misapplies "same client" reasoning (that rule doesn't exist; linearizability cares about real time and value freshness for ALL operations, not special-casing same-client writes this way). C is a distractor with no basis. D is wrong; network topology plays no role in evaluating a given history against the definition.

**V2. Correct answer: B.**
This is exactly the lecture's reasoning (note section "Part 1," item 5): linearizability for a retransmitted request should be evaluated over the FULL real-time extent of the request as experienced by the application — from the first transmission to the final received response — not from the moment of retransmission. Since the write at t1.5 falls inside [t0, t2], the read's interval genuinely overlaps the write, so either value is legal. A and C both incorrectly assume the narrower window (post-retransmit or post-write) is the relevant one; the lecture explicitly argues against that. D invents an irrelevant opt-in mechanism.

**V3. Correct answer: B.**
The watch-ordering guarantee is a per-client, not cross-client, promise: each worker individually will see its own notification before any of its own subsequent reads that reflect data at or after the triggering zxid. Nothing in the mechanism as described synchronizes delivery timing across different clients (W1 vs W2), and nothing about registering a watch "first" grants any priority over another client's watch. A, C, and D all invent cross-client guarantees or priority rules that don't exist in the mechanism as described.

**V4. Correct answer: B.**
Watching only the immediate predecessor means a release triggers exactly one notification (to the next-in-line waiter); watching the whole directory means every waiter is notified on every single release, most of whom immediately discover they still aren't first in line — wasted notifications and re-checks scaling with N per release, which is exactly the thundering-herd cost the recipe is designed to avoid. A and C are factually backwards relative to the actual cost tradeoff. D is an unsupported claim — the same herd-effect concern applies equally to lock recipes and leader-election recipes built on the same underlying mechanism.

## Practice
- Note: [[Lecture 8 - Zookeeper]]
- Quiz: [[Lecture 8 - Quiz]]
