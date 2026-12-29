---
title: "Chapter 4.1 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 4.1 — First-Principles Assignments
Unit note: [[Chapter 4.1 - Undirected Graphs]] · Answers: [[Chapter 4.1 - First-Principles Assignments - Answers]]

**1. DFS and BFS visit the same vertices but differ in path shape.**
Restate in one sentence why DFS and BFS can visit identical vertex/edge sets yet produce completely different-looking paths. Name the one assumption (about edge weights) both algorithms share that limits what "shortest" can even mean here. Identify the ground truth about FIFO vs. LIFO ordering that mechanically causes BFS's "wave" behavior. Rebuild the explanation from that ground truth. Find a realistic case where DFS's path would actually be *worse* in practice than BFS's, even though both are "correct."

**2. Adjacency lists as the "right" representation.**
Restate why adjacency lists beat an adjacency matrix for the book's applications, without using Big-O notation. Name the assumption about graph density this argument depends on. Identify the ground truth (a basic fact about memory/space) that explains why a V×V matrix becomes impractical at scale. Rebuild the tradeoff in your own words. Find the boundary — a realistic graph density where adjacency matrices would actually become the better choice again.

**3. Union-find "online" vs. DFS "needs it all upfront."**
Restate the practical difference between an online and an offline/batch algorithm, in this context, without technical jargon. Name the assumption about how queries and edge-insertions are interleaved that determines which approach wins. Identify the ground truth about what each algorithm's internal state actually represents (a set of disjoint trees vs. a fully-built adjacency structure) that explains this difference. Rebuild the argument for when to prefer each. Find a boundary case where DFS-based `CC` would actually be forced to effectively "restart" work that union-find would have preserved.
