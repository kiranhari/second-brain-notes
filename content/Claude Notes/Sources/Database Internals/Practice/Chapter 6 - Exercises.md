---
title: "Chapter 6 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 6 — Exercises

No answers here — see [[Claude Notes/Sources/Database Internals/Practice/Chapter 6 - Exercises - Answers]].

1. Explain why LMDB only ever needs to keep two versions of the root node, never more, even under heavy concurrent read load.

2. A Bw-Tree node has a base node and 15 delta nodes chained on top of it. Describe what a read against this node has to do, and what happens when the delta chain crosses the consolidation threshold.

3. Two threads simultaneously attempt to prepend a delta node to the same Bw-Tree logical node. Walk through what happens using compare-and-swap, including what the losing thread does.

4. Explain why FD-Trees need tombstones (filter entries) for deletes, given that updates never happen in place.

5. A cache-oblivious B-Tree is deployed unmodified on two machines with very different cache-line sizes. Explain why its asymptotic performance guarantee holds on both, using the van Emde Boas layout's structural property.

6. Explain why WiredTiger performs structural changes (splits and merges) on a background thread rather than during the foreground read/write path, and what this buys in practice.
