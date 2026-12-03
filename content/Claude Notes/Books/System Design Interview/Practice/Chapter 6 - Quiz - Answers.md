---
title: "Chapter 6 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 6 quiz — answers

Quiz: [[Claude Notes/Books/System Design Interview/Practice/Chapter 6 - Quiz]].

## Medium

1. **B.** CAP theorem states a distributed system cannot simultaneously guarantee all three properties. (A) is the opposite of the theorem. (C) reverses the book's actual claim, partition tolerance is the one that cannot be sacrificed in practice. (D) conflates two distinct properties.

2. **B.** W=1 means the write still goes to all N replicas, but the coordinator only waits for one acknowledgment before declaring success. (A) is the common misconception this chapter explicitly corrects. (C) and (D) are unrelated.

3. **C.** The book explicitly recommends eventual consistency, following Dynamo's and Cassandra's own choice. (A) conflicts directly with the book's stated recommendation. (B) is too vague, eventual consistency is the specific, named form chosen. (D) is false, the system very much has a consistency model, just not a strong one.

4. **B.** Vector clocks detect and help resolve conflicts between concurrently written versions. (A) describes NTP/clock synchronization, a different problem entirely (and one Chapter 7 explicitly defers). (C) and (D) are unrelated.

5. **B.** A Bloom filter narrows down candidate SSTables without needing to scan all of them, using its no-false-negative property. (A), (C), (D) are not what Bloom filters do in this design.

## Hard

6. **B.** The book is explicit that real distributed systems cannot avoid network partitions, so partition tolerance cannot be the sacrificed property, making CA impossible in practice. (A), (C), (D) are not the book's stated reasoning.

7. **B.** Sloppy quorum uses the first W/R healthy servers on the ring, skipping down ones, instead of strictly requiring the original N-server set. (A) overstates it, there is still a required count (W or R), just not from a fixed original set. (C) and (D) are false.

8. **B.** The ancestor rule requires every one of Y's counters to be greater than or equal to X's corresponding counter. (A) describes timestamp-based ordering, not vector clocks. (C) and (D) are not the actual rule.

9. **B.** Truncation can make descendant relationships inaccurate after the fact, since some of the causal history gets discarded. (A) understates the real tradeoff. (C) and (D) are false; truncation does not block future writes or change the clock's fundamental type.

10. **B.** Hinted handoff lets a healthy neighbor temporarily take over a down node's reads/writes, then hands the accumulated data back once the original node recovers. (A) describes a permanent reassignment, which is not what hinted handoff does (that is closer to anti-entropy's role after a permanent failure). (C) and (D) are unrelated.

## Very Hard

11. **B.** With W=1, only one replica is guaranteed to have the write acknowledged; a subsequent read quorum of size R might not include that specific replica unless W+R>N is satisfied, so strong consistency is not guaranteed at W=1 unless R is large enough relative to N to force overlap. (A) is false, this is exactly the configuration that does NOT guarantee strong consistency on its own. (C) and (D) misstate the scenario.

12. **C.** Neither clock dominates the other: `[s0,2],[s1,3]` has a smaller s0 counter (2 vs 3) but a larger s1 counter (3 vs 2) compared to `[s0,3],[s1,2]`. Since neither version's counters are all greater-than-or-equal to the other's, they are siblings, a genuine, unresolved conflict. (A) and (B) would require one version to fully dominate the other, which does not hold here. (D) is false, the counters differ.

13. **B.** W + R > N specifically guarantees that any write quorum (W replicas out of N) and any read quorum (R replicas out of N) must share at least one common replica, by a straightforward pigeonhole-style argument: if W + R exceeds N, there are not enough total replicas for the two quorums to be fully disjoint. (A), (C), (D) are not the actual mathematical reasoning.

14. **A.** The entire point of comparing Merkle tree root hashes first is that a match proves the replicas are already identical; no further bucket-by-bucket checking is needed at all, which is exactly what makes this technique efficient. (B) directly contradicts the chapter's own stated logic: a matching root hash is treated as conclusive, not merely suggestive. (C) and (D) contradict the entire purpose of comparing root hashes first, which is to avoid unnecessary work when replicas already agree.

15. **B.** The book is explicit that surviving a full data center outage requires replicating data across multiple distinct data centers, not merely across multiple servers within the same one, since all servers in one data center can fail together from a single shared cause (one power grid, one network connection). (A) and (C) address different problems (storage capacity and load balance, not data-center-level fault tolerance). (D) would not have prevented the outage; it is an orthogonal consistency decision.
