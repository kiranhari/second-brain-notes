---
title: "Chapter 2 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 2 — First-Principles Assignments — Answers

Model answers for [[Chapter 2 - First-Principles Assignments]].

### Assignment 1 — High fanout, low height
1. **Restate:** a search tree stored on disk should be shaped so that each trip to disk resolves as much of the search as possible.
2. **Assumption:** that a disk seek (fetching a block) costs vastly more than comparing a handful of keys once that block is already in memory — i.e., seeks, not comparisons, are the bottleneck.
3. **Ground truths:** I/O happens at block granularity (fetching one byte costs the same as fetching the whole block); historically (HDD), random access additionally required physical head movement, making seeks orders of magnitude slower than an in-memory operation; binary search within an already-fetched node is cheap regardless of node size, within reason.
4. **Rebuild:** since you pay a large, roughly fixed cost just to fetch a block, you want each fetched block to eliminate as much of the remaining search space as possible (high fanout) and you want as few total fetches as possible to reach a leaf (low height) — and because fanout and height are inversely related for a fixed dataset size, maximizing one directly minimizes the other.
5. **Boundary:** when the storage medium's random-access penalty shrinks (SSD, and more so persistent memory or pure RAM), the "each seek is very expensive" assumption weakens, and other considerations (cache-friendliness, CPU cost of searching within a very large node, write amplification from larger node rewrites) start to matter more relative to raw seek count — this is precisely the dynamic behind the modern B-Tree vs. LSM-Tree re-evaluation on NVMe hardware.

### Assignment 2 — B+-Trees vs. "true" B-Trees
1. **Restate:** confining all values to the leaf level makes range scans and overall tree logic simpler, at the cost of using internal nodes purely for routing rather than also storing data.
2. **Assumption:** that range scans (and the structural logic needed to support them) are common and important enough that uniformity is worth more than any potential savings from storing values at internal nodes.
3. **Ground truths:** a range scan has to visit values in key order; if values can live at any level, the scan logic must track and merge values found at internal nodes with values found at leaves, which is strictly more bookkeeping than "just read all the leaves left to right via sibling pointers."
4. **Rebuild:** restricting where data can possibly live (only leaves) removes a whole category of cases the scan algorithm would otherwise need to handle, in exchange for internal nodes holding only routing information — a tradeoff of "slightly more total nodes/keys stored overall" for "much simpler and more uniform traversal code."
5. **Boundary:** for a workload that is *exclusively* point queries, with no range scans ever, storing some values at internal/higher levels could in principle let a lookup terminate early (found the value one or two levels before reaching a leaf), avoiding descending all the way to the bottom — a narrow, workload-specific advantage. In practice this almost never outweighs B+-Trees' simplicity and uniformity benefits, which is exactly why B+-Trees, not "true" B-Trees, became the de facto standard the book itself notes ("we refer to them as B-Trees, similar to other literature on the subject").
