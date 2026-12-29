---
title: "Chapter 6.2 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 6.2 — Quiz
Unit note: [[Chapter 6.2 - B-Trees]] · Answers: [[Chapter 6.2 - Quiz - Answers]]

## Medium

**M1.** In the B-tree cost model, what does a "probe" count?
A. Every comparison performed during a search
B. The first access to a page
C. The number of keys in a node
D. The number of times the tree is rebalanced

**M2.** In a B-tree of order M, what is the maximum number of key-link pairs an internal node (other than the root) can hold?
A. M
B. M - 1
C. M / 2
D. 2M

**M3.** What is stored in a B-tree's external nodes, versus its internal nodes?
A. External nodes hold routing copies; internal nodes hold the real data
B. External nodes hold the real client data; internal nodes hold routing copies of keys paired with links
C. Both hold identical copies of all data, for redundancy
D. External nodes are always empty; all data lives in internal nodes

## Hard

**H1.** What triggers a page split during B-tree insertion?
A. The tree reaching a fixed maximum height
B. A page temporarily growing to M key-link pairs (one more than its maximum of M-1) after an insertion
C. Every insertion into an external page
D. The root being accessed too many times

**H2.** Per Proposition B, roughly how many probes does searching a B-tree of order 1,000 need for N up to 62.5 billion items?
A. About log₂(62.5 billion) ≈ 36 probes
B. Fewer than 4 probes
C. Exactly 1,000 probes
D. A number that grows linearly with N

**H3.** Why does a B-tree root split create a genuinely new root with only 2 children, while splits elsewhere create nodes with more structure?
A. Because the root is a special case hardcoded to always have exactly 2 children forever
B. Because splitting any M-node produces exactly two (M/2)-nodes, and when the root itself is the one splitting, those two halves become the two children of a brand-new root — this is simply what a split of the (now former) root looks like
C. Because the root cannot hold more than 2 keys under any circumstances
D. Because the book's implementation has a hardcoded special case unrelated to splitting

## Very Hard

**V1.** Why is it specifically important that index 0 of an internal node's routing keys is never numerically compared against during search, in a correct B-tree implementation?
A. It isn't important; all indices are treated identically in a correct implementation
B. Because the leftmost child's recorded "minimum" can become stale after later insertions into its subtree place even smaller keys there, so treating it as a trustworthy numeric lower bound (rather than a catch-all default) risks misrouting searches — exactly the bug found and fixed in this unit's worked example
C. Because index 0 is reserved for the sentinel key and must never be read
D. Because Java array indexing starts at 0, which has no bearing on B-tree correctness

**V2.** A system with fast, uniformly-latency storage (e.g., modern NVMe SSDs, or data fully resident in RAM) largely erases the specific cost asymmetry (page-access cost ≫ within-page scan cost) that originally motivated B-trees. Given this, which statement best reflects why B-trees (or B+-trees) remain standard in databases anyway?
A. They no longer provide any benefit and are being universally replaced by hash tables
B. They still minimize total I/O volume and, crucially, support efficient ordered range scans and iteration — properties a pure hash-based structure cannot provide, independent of the original probe-cost motivation
C. They are kept only for backward compatibility with legacy file formats
D. Modern storage hardware has made the probe-cost model from this section completely irrelevant to all practical database design decisions
