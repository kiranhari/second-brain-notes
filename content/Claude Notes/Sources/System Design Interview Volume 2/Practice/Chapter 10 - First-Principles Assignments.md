---
title: "Chapter 10 - First-Principles Assignments"
chapter: 10
tags: [practice, first-principles, sources/system-design-interview-vol2, chapter/10]
---

See [[Chapter 10 - Real-time Gaming Leaderboard]]. Answers: [[Chapter 10 - First-Principles Assignments - Answers]].

1. **Derive why rank is a "global" query from first principles.** Define precisely what makes a query "global" vs. "local" in terms of how many other records its answer depends on, and use that definition to explain why "fetch top 10" survives sharding much better than "fetch this user's exact rank."
2. **Re-derive the skip list's O(log n) bound.** Starting from a base list of n nodes and a rule "each level skips every other node of the level below," derive how many levels are needed before the topmost level has O(1) nodes, and use that to derive the O(log n) search bound informally.
3. **Challenge the "no message queue" decision.** The chapter decides against a queue because there's no stated multi-consumer requirement. Derive, from first principles, what would have to become true about the product (not the technology) for that decision to flip — i.e., name the category of requirement change that would justify adding a queue here.
4. **Derive why percentile estimation requires an assumption the chapter states explicitly.** The percentile-ranking fallback assumes "score distributions are roughly similar across shards." Derive what goes wrong with the percentile answer if that assumption is false — construct a concrete scenario where two shards have very different score distributions and show how the cached percentile boundaries would give a misleading answer.
5. **Derive the trade-off between partition count and leaderboard query cost in write sharding.** Using N as the number of partitions a month's data is split across, derive (informally) how per-partition write load and top-K read fan-out cost each change as N increases, and explain why there's no single N that minimizes both simultaneously.
