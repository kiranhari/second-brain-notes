---
title: "Chapter 5.2 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 5.2 — First-Principles Assignments
Unit note: [[Chapter 5.2 - Tries]] · Answers: [[Chapter 5.2 - First-Principles Assignments - Answers]]

**1. Trie optimality for search hits.**
Restate why a trie cannot be beaten on search-hit cost, without using the word "characters." Name the assumption about what "finding a key" means. Identify the ground truth (an argument about correctness under adversarial changes) that forces any correct algorithm to examine every symbol of the key. Rebuild the argument. Find a sense in which this "optimality" claim doesn't mean tries are the fastest data structure in absolute wall-clock terms.

**2. Why search misses are cheap in tries.**
Restate why a trie can usually rule out a key almost immediately. Name the assumption about the key distribution this depends on. Identify the ground truth (a fact about geometric/exponential shrinkage) underlying Proposition H. Rebuild the explanation. Find a realistic data distribution where this "search miss is cheap" property breaks down badly.

**3. The trie/TST space-time tradeoff.**
Restate the core tradeoff between tries and TSTs without using the word "links." Name the assumption about alphabet size that determines which structure wins. Identify the ground truth (a general space-vs-overhead-per-access principle, not specific to tries) this tradeoff is an instance of. Rebuild the argument. Find the boundary condition (in terms of R, N, and key length) at which the choice between a trie and TST should flip.
