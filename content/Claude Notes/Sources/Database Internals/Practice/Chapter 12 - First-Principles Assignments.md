---
title: "Chapter 12 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 12 — First-Principles Assignments

No answers here — see [[Chapter 12 - First-Principles Assignments - Answers]].

### Assignment 1 — "Merkle trees are always more efficient than naive full comparison, regardless of how much data has actually changed"
1. Restate this claim in one sentence, without using the word "Merkle."
2. Name the assumption about the proportion of changed vs. unchanged data this claim depends on.
3. What are the ground truths about hash recomputation cost that complicate this claim under heavy write load?
4. Rebuild a more precise version of the claim: under what conditions is a Merkle tree comparison actually cheaper than full comparison, and under what conditions might it not be?
5. Find the boundary: describe a workload where Merkle-tree-based comparison would offer little to no advantage over naive full comparison.

### Assignment 2 — "Gossip protocols' redundancy is a necessary cost, not wasted overhead"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about network reliability this claim depends on.
3. What are the ground truths about randomized peer selection that make some redundant delivery unavoidable if reliability is the goal?
4. Rebuild the argument for why reducing redundancy below a certain point would actually reduce reliability, not just efficiency.
5. Find the boundary: describe a scenario where gossip's redundancy genuinely is excessive waste, not a necessary reliability cost.
