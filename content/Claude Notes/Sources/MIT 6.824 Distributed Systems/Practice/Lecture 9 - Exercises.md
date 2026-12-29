---
title: "Lecture 9 — Exercises"
tags: [book-notes, practice, mit-6824, lecture9]
---

# Lecture 9 — Exercises

Applied, open-ended practice questions for [[Lecture 9 - More Replication, CRAQ]]. No answers here — see [[Lecture 9 - Exercises - Answers]].

1. **The naive ZooKeeper counter.** Explain, step by step, exactly how two concurrent clients using plain `Get`-then-`Put` (no version checking) on a ZooKeeper-backed counter can lose an increment. Then explain precisely which single change (what gets checked, and by whom) fixes it, and why that change is sufficient even if 100 clients retry at once.

2. **Herd effect, quantified.** Suppose 10 clients are all waiting on the naive (non-scalable) ZooKeeper lock from section 1.5 of the note, and the current lock holder releases. Trace through exactly what happens, RPC by RPC, among the 10 waiters. Then do the same for the scalable lock from section 1.6. Explain in your own words why one scheme is O(n²) in total work to drain all waiters and the other is O(n) (one O(1) step per waiter).

3. **Chain replication failure analysis.** For a 4-node chain (Head, N2, N3, Tail), trace through what must happen in each of these three scenarios: (a) the Head crashes after forwarding a write to N2 but the write hasn't yet reached the Tail; (b) N3 crashes after having forwarded a write to the Tail; (c) the Tail crashes after applying a write but before acknowledging the client. For each, say whether the write is "committed," what (if anything) must be resent, and whether the client might see duplicate behavior.

4. **Chain replication vs. Raft, under load.** A system designer tells you: "Chain replication is strictly better than Raft because the head does less work than a Raft leader." Explain what's wrong with this claim, citing at least two specific scenarios from the note where chain replication performs worse than Raft/majority replication.

5. **CRAQ's dirty window.** Using the CRAQ mechanism described in Part 3 of the note, design a scenario (you can use a 3-node chain) where a read at the head is forced onto the slow path (asking the tail) even though the object in question was last written 10 minutes ago. What real-world condition would have to be true for this to happen, and why does that reveal a limit on how well CRAQ's read-scaling benefit holds up?

6. **Design question — your own system.** Suppose you are designing a small internal service that stores feature flags (rarely written, read extremely often, by every server in your fleet, many times per second). Explain whether you would choose (a) a ZooKeeper-style any-replica-may-be-stale read model, (b) plain chain replication (all reads at the tail), or (c) CRAQ, and justify your choice using at least two specific tradeoffs from this lecture.

## Related
- Unit note: [[Lecture 9 - More Replication, CRAQ]]
- Answers: [[Lecture 9 - Exercises - Answers]]
