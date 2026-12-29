---
title: "Chapter 8 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 8 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 8 - First-Principles Assignments - Answers]].

### Assignment 1 — A BST's O(log n) guarantee is conditional, not automatic
1. Restate, in one jargon-free sentence, the claim that a BST's ordering property alone does not guarantee O(log n) performance.
2. Name the one assumption (beyond the ordering rule itself) that must also hold for a BST to actually deliver O(log n) search.
3. Argue what happens to a BST's performance if that assumption is quietly violated, using the sorted-insertion scenario as your concrete case.
4. Identify the ground truths (the more basic facts about what a BST structurally is, separate from how it was built) that must hold for "balanced ⇒ O(log n)" to be true at all.
5. Find one realistic situation, beyond fully-sorted input, where real-world data could still produce a badly unbalanced BST without anyone sorting it on purpose.

### Assignment 2 — AVL trees enforce balance through a strictly local rule
1. Restate, without using the word "rotation," the claim that an AVL tree stays balanced through small, local corrections rather than periodically rebuilding itself.
2. Name the assumption behind why checking only the *inserted node's ancestors* (not the whole tree) is sufficient to restore balance after an insert.
3. What ground truth about how a single insertion affects subtree heights (how far the height change can propagate) makes that assumption true?
4. Rebuild, from those ground truths, the argument for why at most one rebalancing operation per insert is ever needed — don't just cite the book's claim, derive it.
5. Find the boundary: describe a scenario (not literally AVL deletion, which the book skips) where restoring balance might plausibly need *more* than one local fix, and explain what property would have to be different from insertion for that to happen.

### Assignment 3 — Splay trees trade a worst-case guarantee for an amortized one
1. Restate the claim "splay trees are OK with not being balanced at every moment" in one plain sentence, without using the word "amortized."
2. Name the assumption about real-world access patterns that makes this trade worthwhile in practice.
3. What ground truth about how total cost is measured (over a sequence of operations, not any single one) explains why a splay tree's amortized bound can still be meaningful even though individual operations aren't bounded?
4. Rebuild, from first principles, why moving the accessed node to the root is specifically what creates the "temporal locality" benefit — connect the mechanism (rotation to root) to the outcome (faster repeat lookups).
5. Find the boundary: describe the kind of access pattern where a splay tree's amortized guarantee would provide essentially no benefit over a plain, unbalanced BST — and explain why, mechanically, the splay operation stops helping in that case.

### Assignment 4 — B-trees optimize for a cost that doesn't appear in a comparison-count Big O analysis
1. Restate the claim "B-trees are a physical optimization, not a comparison-count optimization" in one sentence, without using the word "seek."
2. Name the assumption about the underlying storage medium that makes this optimization worthwhile at all.
3. What ground truth about the relative cost of "reaching" data versus "reading" data (once you've reached it) explains why packing more keys into one node is a net win?
4. Rebuild, from those ground truths, why a B-tree's branching factor (how many children per node) being much larger than 2 is the direct lever that reduces the number of seeks for a given number of total records.
5. Find the boundary: describe a realistic scenario where this exact B-tree optimization would provide little or no benefit, because the assumption from step 2 doesn't hold there.
