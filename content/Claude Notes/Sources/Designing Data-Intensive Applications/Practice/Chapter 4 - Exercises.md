---
title: "Chapter 4 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 4
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 4 - Exercises

Work through these before checking [[Chapter 4 - Exercises - Answers]]. Chapter note: [[Chapter 4 - Storage and Retrieval]].

1. A logging service accepts millions of small writes per second and rarely needs to read old entries back quickly. Would an LSM-tree or a B-tree storage engine better suit this workload, and why, using the chapter's own sequential-vs-random-write reasoning?

2. Explain why an on-disk hash map (like the first improvement over the naive bash database) is a poor fit for range queries, while an SSTable handles them reasonably well.

3. A key is deleted from an LSM-tree-based database, but the chapter says it might still exist on disk for a while afterward. Explain why, using the concepts of tombstones and compaction.

4. A table has 120 columns, and 95% of analytical queries against it only ever touch 4 of them. Explain, in terms of actual disk I/O, why column-oriented storage helps this specific workload, and why the same technique would not help a query that needed all 120 columns for every matching row.

5. Explain the difference between an IVF vector index and an HNSW vector index, and why both are described as "approximate" rather than exact.

6. A B-tree page split happens while inserting key 334 into a full page covering keys 333-345. Walk through, in your own words, what happens to the page, its parent, and (if applicable) the root.
