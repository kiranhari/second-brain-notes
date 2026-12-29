---
tags: [book-notes, course-notes, cmu-db, practice, quiz, answers]
---

# Lecture 24 - Quiz - Answers

Questions: [[Lecture 24 - Quiz]]

## Medium

**M1. C** — Essentially the same thing, named differently by each community.
- A is wrong: the lecture explicitly equates them. B is backwards/unsupported. D is wrong: atomic commit protocols are specifically needed because transactions span multiple nodes.

**M2. B** — Immediately switches to Phase 2 and sends `ABORT`, without waiting.
- A is wrong: the lecture explicitly says you don't wait once you have one denial. C is wrong: unanimity means one `ABORT` dooms the whole transaction, not just that participant. D is not discussed as automatic behavior.

**M3. B** — BFT assumes malicious participants, unneeded in real DB clusters, and is slower.
- A is not the lecture's reasoning. C is wrong: BFT protocols (blockchains) do provide atomicity, just at high cost. D is not a real constraint of BFT.

**M4. A** — Paxos needs majority; 2PC needs unanimity.
- B is wrong: Paxos has proposers, an analogous role. C is backwards — Paxos is the more resilient one. D is not discussed/true.

**M5. B** — Availability over consistency.
- A describes relational/distributed-SQL systems' choice, not NoSQL's. C misstates CAP (partition tolerance isn't "chosen" independently like this). D is wrong — CAP is explicitly used to frame NoSQL's design choice.

## Hard

**H1. B** — Prevents proposers from repeatedly clobbering each other's proposals.
- A is wrong: majority quorum is still required even with a leader. C is wrong: acceptors still vote. D is wrong: Multi-Paxos is not a BFT protocol.

**H2. B** — Transaction is considered committed; recovery must eventually reflect this everywhere.
- A is wrong: once everyone agrees in Phase 1, the decision is effectively locked in per the lecture's "once decided, can't be reverted" property — the missing Phase 2 messages are a recovery/bookkeeping problem, not grounds to abort. C and D contradict the "everyone agrees simultaneously" guarantee.

**H3. B** — Needs everyone to weigh in unless checked in a reconnaissance pass beforehand.
- A is false — constraints are discussed at length. C contradicts the lecture's explicit point. D is not discussed/true.

**H4. B** — CAP only concerns partitions; PACELC adds the no-partition latency/consistency trade-off.
- A, C, D all misstate what PACELC actually adds.

**H5. A** — Both tables need repartitioning since neither is aligned or small enough to broadcast.
- B is wrong: that describes a broadcast join, a different strategy. C is wrong: both tables' partitioning matters for correctness and efficiency. D is wrong: shuffle joins do move data physically across nodes.

## Very Hard

**V1. A** — Any unanimous-agreement protocol, unable to distinguish slow from dead, can't safely proceed without waiting on the least-reachable required participant.
- B, C, D all contradict or trivialize the actual logical argument the lecture (and the main note's first-principles section) makes.

**V2. B** — The group now blocks; majority consensus just relocates the blocking threshold, it doesn't eliminate the underlying problem.
- A is the exact claim this question tests as false in the extreme case. C and D are not real behaviors of Paxos groups.

**V3. B** — Raft favors the candidate with the freshest log.
- A, C, D all misstate or invert Raft's actual election criterion as described in the lecture.

**V4. B** — Neither table aligns on `product_id`'s partitioning; both must be repartitioned; the shuffle phase itself dominates cost, not the local join.
- A and C misdescribe the scenario's partitioning. D incorrectly asserts broadcast is always the dominant cost, contradicting the lecture's explicit correction that shuffle (not the join or broadcast) is usually the bottleneck in the shuffle-join case.

**V5. A** — False positives only cost a few extra unneeded rows sent (performance); false negatives would silently drop valid results (correctness failure).
- B conflates two very different failure severities. C misstates Bloom filter properties (they can have false positives, never false negatives, by construction). D is false — the optimization's entire point is correct-enough filtering to avoid shipping unnecessary data.
