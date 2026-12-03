---
title: "Chapter 11 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 11 — Exercises — Answers

See questions in [[Chapter 11 - Exercises]].

### 1. N=5, W=3, R=3
R+W = 3+3 = 6 > N = 5, so yes, this satisfies the overlap requirement — any read quorum of 3 and any write quorum of 3 out of 5 nodes must share at least one common node, guaranteeing the read touches at least one replica holding the latest completed write. For failure tolerance: with N=5 and needing 3 nodes to respond for either a read or a write, the system can tolerate up to 2 simultaneous node failures (5-3=2) while still being able to gather a quorum for both reads and writes.

### 2. Overlapping writes, then a read
Since write(x,1) and write(x,2) both overlap each other (neither fully completes before the other starts), and the read comes after both have presumably completed (or possibly still overlaps one of them, depending on exact timing — but assuming the read starts after both writes have returned), linearizability allows either final value to have "won," since the two writes' relative order is undetermined when they overlap. The read can legitimately return **either 1 or 2** — whichever write's effects the implementation chose to apply last is a valid linearization, as long as the read is consistent with *some* total order where both writes happen (in either order) before the read. It cannot return the original/initial value, since both writes have already completed by the time the read starts in this scenario, and it cannot return any value other than 1 or 2, since linearizability forbids values that were never actually written.

### 3. Why sequential consistency isn't composable
Consider two separate registers, x and y, each individually sequentially consistent on its own. Suppose Process 1 does `write(x,1)` then `write(y,1)`, and Process 2 does `write(y,2)` then `write(x,2)`. It's possible for each register, viewed independently, to satisfy sequential consistency (e.g., all observers agree x's writes happened in order "1 then 2," and all agree y's writes happened in order "2 then 1") — yet when you combine the two registers' histories together, there's no single consistent interleaving that respects *both* processes' own program order simultaneously, because the combined ordering would require x's write to precede y's write for Process 1, while also requiring y's write to precede x's write for Process 2, creating a cycle across the combined system that neither register's local order alone reveals. Linearizability avoids this because it additionally respects real, wall-clock time ordering — combining two linearizable histories still respects actual time, which provides a single global reference frame no combination of merely-process-order-consistent histories can guarantee on their own.

### 4. Merging three grow-only counter vectors
Starting vectors: Node 1 = [2,0,0], Node 2 = [0,1,0], Node 3 = [0,0,3]. The merge function takes the maximum value in each slot across all vectors being merged. Merging all three: slot 0 → max(2,0,0)=2; slot 1 → max(0,1,0)=1; slot 2 → max(0,0,3)=3. The converged vector is **[2,1,3]**, regardless of the order in which the three vectors are merged pairwise (commutativity guarantees this). The total count is the sum of the converged vector: 2+1+3 = **6**.

### 5. Stale read despite satisfied quorum
Suppose a write reaches only 1 of 3 replicas before the coordinator times out or fails, so the write is "incomplete" from the system's perspective, even though one replica now has the new value. A subsequent read, needing only R=2 out of 3 replicas to respond, might happen to contact the 2 replicas that do NOT include the one with the new value — in that case, both contacted replicas report the old value, and the read returns stale data, even though the formal quorum requirement (2 out of 3 responded) was technically satisfied. The read quorum guarantees *some* replica in the full set has the latest value, but doesn't guarantee that any *specific* read's randomly-selected quorum will include that particular replica when the write never achieved its own full quorum in the first place.

### 6. Causal consistency receiving M2 before M1
The receiving process checks M2's declared dependency (it depends on M1) against what it has already applied locally. Since M1 hasn't arrived yet, M2 cannot be safely applied — doing so would violate the causal ordering guarantee (a dependent operation becoming visible before its dependency). The process therefore **buffers M2**, withholding it from being applied/made visible, until M1 actually arrives; once M1 is applied, the process can then apply the now-satisfied M2 in the correct logical order. This differs sharply from a plain eventually consistent system, which would typically apply messages in whatever order they happen to arrive, with no buffering or dependency-checking step at all — M2 would simply be applied immediately upon arrival, potentially exposing an observer to an effect (M2) before its cause (M1), which causal consistency is specifically designed to prevent.
