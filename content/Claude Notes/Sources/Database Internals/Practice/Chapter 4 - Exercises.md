---
title: "Chapter 4 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 4 — Exercises

No answers here — see [[Chapter 4 - Exercises - Answers]].

1. A node's rightmost child splits. Explain exactly what has to happen to the node's rightmost pointer and the newly promoted key, step by step.

2. Compare a B-Tree using the "implicit +∞" convention for the last pointer against one using explicit high keys (Blink-Tree style). What is gained, and what is the cost, of adding an explicit high key to every node?

3. A key-value pair is too large to fit in a single page even with `max_payload_size` applied. Walk through what happens on insert, step by step, including what's stored in the primary page's header.

4. Explain why parent pointers don't strictly need to be persisted to disk, while sibling pointers generally do.

5. A page has 10 cells, all of them reachable from the root. A delete operation runs, removing 3 of them. Explain exactly what changes on the page immediately after the delete, and what does NOT change until a later vacuum/compaction pass.

6. Explain why bulk loading presorted data can skip splits and merges entirely, while normal incremental inserts cannot.
