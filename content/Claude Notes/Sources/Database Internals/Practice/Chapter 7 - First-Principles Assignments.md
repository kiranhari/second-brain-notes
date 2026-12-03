---
title: "Chapter 7 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 7 — First-Principles Assignments

No answers here — see [[Chapter 7 - First-Principles Assignments - Answers]].

### Assignment 1 — "Bloom filters make LSM reads as fast as B-Tree reads"
1. Restate this claim in one sentence, without using the word "Bloom."
2. Name the assumption about false-positive rate and table count this claim depends on.
3. What are the ground truths about what a Bloom filter actually eliminates (and doesn't) that bound how far this claim can go?
4. Rebuild a more precise version of the claim from those ground truths.
5. Find the boundary: describe a realistic scenario where Bloom filters provide little to no benefit, even when correctly configured.

### Assignment 2 — "The RUM Conjecture means there is no 'best' storage engine, only better-fit-for-workload engines"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about workloads having genuinely different read/write/space priorities this claim depends on.
3. What are the ground truths about the RUM triangle that make a universally-best engine provably impossible, not just currently unavailable?
4. Rebuild the argument for why "which engine is best" is consequently the wrong question.
5. Find the boundary: describe one axis (not read/update/memory) along which one engine design really could be unconditionally better than another, independent of workload.
