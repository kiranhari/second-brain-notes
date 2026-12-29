---
title: "Lecture 15 — Exercises"
tags: [exercises, database-systems, course-notes]
---

# Lecture 15 — Exercises

Open-ended exercises for [[Lecture 15 - Query Optimizer Implementation 3]]. Answers: [[Lecture 15 - Exercises - Answers]].

1. Explain, in your own words, why the lecture identifies inaccurate cardinality estimation (rather than, say, CPU speed or disk I/O) as the recurring root cause of bad query plans in analytical workloads. What does this imply about where engineering effort should go if you wanted to improve an optimizer's real-world plan quality?

2. Reversion-based plan correction and Plan Stitch are both in "Category 1" (benefit future invocations) in this lecture's framing. Describe one concrete scenario where reversion alone would fail to find a good plan but Plan Stitch could succeed, and explain mechanically why.

3. The lecture states that determining whether two arbitrary logical sub-plans are equivalent is undecidable. Explain what "undecidable" means here precisely (as opposed to merely "hard" or "slow"), and describe the practical workaround Plan Stitch uses to make progress anyway.

4. Apache Quickstep's look-ahead information passing technique is explicitly restricted to star schemas. Describe what structural property of a star schema makes Bloom-filter-based sampling of dimension tables useful for reordering fact-table probes, and explain why this same trick would not obviously work on an arbitrary (non-star) join graph.

5. Parametric optimization and proactive reoptimization are both "Category 3" (pivot points) techniques, and the lecture describes proactive reoptimization as a combination of pivot-point switching and full replanning. Walk through a scenario where proactive reoptimization's bounding-box mechanism would trigger a fallback to full reoptimization, and explain what parametric optimization alone would have done differently (and worse) in the same scenario.
