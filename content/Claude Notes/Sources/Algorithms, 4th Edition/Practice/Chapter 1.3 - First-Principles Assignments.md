---
title: "Chapter 1.3 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 1.3 — First-Principles Assignments
Unit note: [[Chapter 1.3 - Bags, Queues, and Stacks]] · Answers: [[Chapter 1.3 - First-Principles Assignments - Answers]]

**1. The linked list achieves "exactly optimal," the resizing array only "almost."**
Restate this claim plainly. Name the assumption about *which* operations are being measured that the claim depends on. Identify the ground truth (a general tradeoff in how memory/data can be organized) this is really an instance of. Rebuild the explanation of why a linked list never needs a size-proportional operation, from that ground truth. Find a realistic case where the array version would actually be preferred despite being "only almost" optimal.

**2. Why `java.util.Stack`'s wide interface is a problem, not a bonus.**
Restate the claim in one sentence. Name the assumption about what an API is *for* that this claim depends on. Identify the ground truth about software systems (not specific to stacks) that explains why fewer available operations can be more valuable than more. Rebuild the reasoning for why this applies to `Stack` specifically. Find a case where a wider interface genuinely would be the better design choice, to test the boundary of the claim.

**3. The asymmetric resize thresholds (double on full, shrink only at one-quarter).**
Restate why the shrink threshold is one-quarter, not one-half. Name the assumption about the pattern of future operations (pushes vs. pops) that this choice is implicitly optimizing for. Identify the ground truth (a general principle about amortized cost analysis) this is an instance of. Rebuild the argument for why one-quarter avoids "thrashing" from that ground truth. Find a sequence of operations where even the one-quarter threshold would still result in noticeably wasted resizing work.
