---
title: "Chapter 7 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 7 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 7 - First-Principles Assignments - Answers]].

### Assignment 1 — Trees don't need cycle-tracking
1. Restate, in one jargon-free sentence, the claim that tree traversal code can skip the "have I already visited this node?" check that general graph traversal needs.
2. Name one assumption this claim depends on.
3. Argue what would happen to a tree-traversal algorithm's correctness if that assumption were quietly violated (e.g., by a symbolic link).
4. Identify the ground truths (more basic facts about what a tree structurally is) that must hold for the claim to be true at all.
5. Find one realistic situation, beyond symbolic links, where a structure that *looks* tree-shaped on the surface might secretly violate this assumption.

### Assignment 2 — DFS cannot guarantee shortest path
1. Restate this claim plainly, without using the words "breadth-first" or "queue."
2. Name an assumption implicit in why BFS, specifically, *can* guarantee a shortest path while DFS cannot.
3. What ground truth about how BFS explores a graph (level by level) makes that guarantee possible?
4. Rebuild the argument for why DFS's "go deep immediately" strategy specifically breaks that guarantee, from those ground truths.
5. Find the boundary: describe a realistic situation where DFS's lack of a shortest-path guarantee wouldn't actually matter in practice, because something else about the problem makes it irrelevant.

### Assignment 3 — Huffman codes are unambiguous because of tree structure
1. Restate the claim "Huffman coding guarantees unambiguous decoding" in one sentence, without using the word "prefix."
2. Name the assumption that makes "letters only live at leaf nodes" sufficient to guarantee no ambiguity.
3. What ground truths about trees (not about Huffman coding specifically) explain why "unique root-to-leaf path" and "no cycles" are both necessary for this guarantee?
4. Rebuild, from those ground truths, an argument for why a *non-binary* tree (say, allowing up to 4 children per node) could still support an unambiguous prefix-free code, just using a different digit alphabet.
5. Find a boundary case: a realistic scenario where even a technically correct prefix-free Huffman tree would fail to deliver a practical compression benefit.

### Assignment 4 — More-frequent symbols should get shorter codes
1. Restate the claim that Huffman coding's frequency-driven code-length assignment minimizes total message size, in one plain sentence.
2. Name the assumption behind "the two lowest-frequency nodes should always be merged first" as the right greedy rule.
3. What ground truth about how total message length is calculated (sum of each symbol's frequency × its code length) explains why minimizing the longest codes' *frequency* matters more than minimizing their raw length?
4. Rebuild, from first principles, why a symbol's code length is directly tied to how many merge steps happen *after* it joins the tree (i.e., how close to the root it ends up).
5. Find the boundary: under what distribution of symbol frequencies would Huffman coding provide close to zero compression benefit over a fixed-width encoding?
