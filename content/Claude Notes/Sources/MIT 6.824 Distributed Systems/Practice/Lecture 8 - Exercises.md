---
title: "Lecture 8 — Exercises"
tags: [book-notes, practice, mit-6824, lecture8]
---

# Lecture 8 — Exercises

Applied, open-ended questions on [[Lecture 8 - Zookeeper]]. Answers (with full worked explanations) are in [[Lecture 8 - Exercises - Answers]] — kept separate so you can attempt these cold.

1. **Construct and prove.** Construct a history with two clients, two concurrent writes to the same key, and two reads (one per client) such that the history IS linearizable, and explain the total order that proves it. Then, change only the ordering of the two reads (swap which client's read comes "first" in real time) so that the history becomes NOT linearizable, and show the cycle in the precedence graph that proves it.

2. **Trace the staleness.** Suppose a 5-server ZooKeeper/Zab ensemble commits a write W after hearing from a majority (3 of 5, including the leader). Walk through a concrete scenario in which a client sends a direct read request to one of the two replicas that did NOT acknowledge W, and explain exactly what that replica is and is not allowed to return, under ZooKeeper's actual guarantees (not full linearizability).

3. **Design under FIFO client order.** You are building a feature where a client writes a user's profile update and then, within the same request handler, needs to read that profile back to return it in an API response. The read goes to a (possibly different) ZooKeeper replica. Explain precisely which guarantee ensures this works correctly, and describe one concrete way your client code could violate that guarantee by accident (e.g., by not tracking something it should).

4. **Extend the `ready`-file example.** The lecture's configuration-management example (Part 4 of the note) handles the case of a worker reading a multi-file configuration while the master might be mid-update. Suppose instead there are now TWO masters that can both legitimately write configuration updates (e.g., an active/passive pair that hasn't fully coordinated). Explain what new failure mode this introduces for the `ready`-file pattern, and whether watches alone are sufficient to fix it, or whether something else (hint: think about what ZooKeeper's "writes are linearizable" guarantee implies about two concurrent writers of the SAME file) would be needed.

5. **Why not just read from a majority?** A student in the lecture asks, in effect, "why not have the client ask several replicas and take the most recent one?" Design a sketch of this alternative read protocol, and explain specifically why it would (or would not) restore linearizability, and what it would cost compared to ZooKeeper's actual leader-only-for-writes design.

6. **Apply the lock recipe's anti-herd trick elsewhere.** The lock recipe in `Examples/Lecture8-zk-lock-recipe.go` has each waiter watch only its immediate predecessor, not the whole lock directory, specifically to avoid a "thundering herd" on every release. Describe one OTHER coordination problem (not a mutual-exclusion lock) where this same "watch only your immediate predecessor in some ordering" trick could be applied, and explain what the ordering key would be in your example.

## Practice
- Note: [[Lecture 8 - Zookeeper]]
- Quiz: [[Lecture 8 - Quiz]]
- First-principles assignments: [[Lecture 8 - First-Principles Assignments]]
