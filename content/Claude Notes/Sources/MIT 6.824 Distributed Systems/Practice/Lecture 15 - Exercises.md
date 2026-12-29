---
title: "Lecture 15 — Exercises"
tags: [practice, mit-6824, lecture15]
---

# Lecture 15 — Exercises

Applied, open-ended practice on Spark/RDDs. No answers here — see [[Lecture 15 - Exercises - Answers]]. Back to the note: [[Lecture 15 - Big Data Spark]].

1. **Narrow or wide?** For each of the following Spark operations on an RDD of `(userId, event)` records, state whether it is narrow or wide, and justify your answer in one sentence each: (a) `filter(lambda r: r.event == "click")`, (b) `groupByKey()` on `userId`, (c) `map(lambda r: (r.userId, 1))`, (d) a `join()` between this RDD and a second RDD of `(userId, profile)` records.

2. **Trace the lineage graph.** Suppose you write: `a = sc.textFile(f); b = a.map(parse); c = b.filter(valid); d = c.distinct(); e = d.collect()`. At the moment right after the `d = c.distinct()` line executes (before `e = d.collect()` runs), how much of this computation has actually happened? Explain what `d` actually "is" at that point.

3. **Design a checkpoint policy.** You're running an iterative Spark job with 200 iterations, where each iteration's lineage graph gets one `join` (wide) and one `reduceByKey` (wide) appended. Without any checkpointing, what happens to recovery cost as the iteration count grows? Propose a concrete checkpointing policy (which RDD(s) to checkpoint, how often) and justify the trade-off you're making.

4. **Cache versus checkpoint.** A colleague says: "I called `.cache()` on my RDD, so I don't need to worry about losing it if a worker crashes." Is this correct? Walk through what actually happens if (a) the RDD was never touched by a wide transformation downstream, versus (b) it was, and the cached copy is lost when a worker dies.

5. **Spark vs. MapReduce, concretely.** Suppose you had to implement the lecture's exact 21-line PageRank program as a sequence of ordinary MapReduce jobs instead. Sketch roughly how many separate MapReduce jobs you'd need and what would have to happen to the data between each one. Where, specifically, does Spark's model save work that this MapReduce version cannot avoid?

6. **When Spark is the wrong tool.** A team wants to use Spark to implement a live shopping-cart service (users add/remove items, and the service must reflect changes within ~1 second). Explain, using this lecture's own reasoning (not just "the lecture said no"), why Spark's RDD model is a poor fit for this specific requirement.
