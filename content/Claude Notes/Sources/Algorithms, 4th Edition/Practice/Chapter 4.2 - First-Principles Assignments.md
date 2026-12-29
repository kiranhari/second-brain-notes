---
title: "Chapter 4.2 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 4.2 — First-Principles Assignments
Unit note: [[Chapter 4.2 - Directed Graphs]] · Answers: [[Chapter 4.2 - First-Principles Assignments - Answers]]

**1. Reverse postorder is a topological sort.**
Restate, in one sentence with no jargon, why reading a DFS's finishing order backward gives a valid dependency order. Name the one structural assumption (about cycles) this entire argument depends on. Identify the ground truth about recursion/call-stack behavior that makes "nested things finish before their parent" true regardless of the graph. Rebuild the proof in your own words from that ground truth. Find the exact point in the proof where a cycle would break the argument, and explain concretely why.

**2. Kosaraju's algorithm's strange two-pass structure.**
Restate why computing a visiting order from the *reverse* graph, then applying that order to the *original* graph, correctly isolates strong components — without naming any specific proposition number. Name the assumption about which specific ordering (not just any DFS order) is required for this to work. Identify the ground truth about mutual reachability (what "strongly connected" really requires logically) that explains why one direction of the proof is the easy half and the other is the hard half. Rebuild the argument for the easy half in your own words. Find a case (a simple digraph) where using a DIFFERENT (non-reverse-postorder) visiting order would produce an incorrect component count.

**3. Why all-pairs reachability resists a cheap general solution.**
Restate why undirected connectivity is "cheap" (one label per vertex) while general digraph reachability is not. Name the assumption about digraph structure under which reachability data could, in the worst case, actually require storing something close to the full transitive closure. Identify the ground truth about what distinguishes an equivalence relation from a general relation, and why that distinction is doing all the real work here. Rebuild, in your own words, why strong connectivity (unlike plain reachability) IS an equivalence relation and therefore IS cheap to query. Find the boundary: describe one class of digraphs where reachability actually could be queried cheaply despite the general problem being hard.
