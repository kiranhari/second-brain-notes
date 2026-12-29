---
title: "Chapter 8 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 8 — Quiz — Answers

Answer key and explanations for [[Chapter 8 - Quiz]].

## Medium

**M1. B — The value of a node's left child (and everything in its subtree) is smaller, and the right child's subtree is bigger.**
The chapter's definition: "the value of the left child is always smaller than the node, and the value of the right child is always greater... Not only that, all the numbers in the left child subtree are smaller than the node!" A, C, and D describe properties the chapter never states.

**M2. B — Each new value is bigger than everything already inserted, so it always becomes the rightmost node's right child, producing a long line.**
This is the chapter's own walkthrough: "we keep having to add these nodes to the right since they are all bigger than the other nodes." A and D contradict how a plain (unbalanced) BST actually inserts; C is unsupported.

**M3. C — Height.**
The chapter states this directly after comparing two 7-node trees with different heights: "To do that, we need to look at the height of the tree." A (balance factor) is related but is AVL-specific bookkeeping, not the general performance metric; B and D are not the chapter's stated answer.

**M4. B — The left and right subtrees are exactly the same height.**
The chapter's definition: "Zero means the tree is balanced." A describes a leaf node specifically (which does have balance factor 0, but for a different reason — no children at all, not "equal height subtrees"); C and D are incorrect.

**M5. B — −1, 0, or 1.**
Stated directly: "The balance factor can be −1, 0, or 1... A −1 or 1 is OK, too... But if the balance factor drops below −1 or moves above 1, it's time to rebalance." A, C, and D misstate the actual acceptable range.

## Hard

**H1. B — Exactly one.**
The chapter's explicit claim: "AVL trees require, at most, one rebalancing." A understates it (rebalancing can be needed after any insert, not just the first build); C and D overstate the cost.

**H2. B — Rotations don't always move the just-inserted node — which specific node moves depends on the tree's shape at that moment, not simply "whatever was added last."**
The chapter flags this explicitly: "Notice in that last example, the node '30' got rotated instead of the node '20'. There's an example coming up that explains why." A misreads this as an error rather than an intentional teaching point; C and D are not supported by the text.

**H3. B — Every time a node is accessed, it is rotated up to become the new root.**
Directly stated: "When you look up a node in a splay tree, it will make that node the new root." A, C, and D describe behaviors the chapter never attributes to splay trees.

**H4. B — An amortized guarantee across a sequence of operations — a single search can still take O(n) time.**
The chapter is explicit: "if you do n searches, the total time is O(n log n) guaranteed—that is, O(log n) per search... even though a single search may take longer than O(log n) time." A contradicts the chapter's own stated tradeoff ("some searches may take as long as linear time"); C and D are unsupported.

**H5. C — This is part of what generalizes the structure beyond a strictly binary tree, letting each node (and thus each disk read) hold more information.**
The chapter states: "not only can nodes in B-trees have more than two children, they can have more than one key! This is why I said B-trees are a generalized form of BSTs," directly tied to the seek-time benefit of reading more per node. A misattributes the benefit (it's about seeks, not in-memory comparisons); B and D are not the book's stated reasoning.

## Very Hard

**V1. B — −2, left-heavy, outside the acceptable range, must rebalance.**
Using the book's balance-factor definition (a derived value reflecting "which child is taller and by how much," computed as right-subtree height minus left-subtree height): 2 − 4 = −2. Since this falls below −1, the node is left-heavy and needs rebalancing. A reverses the sign/direction; C and D miscompute the value entirely.

**V2. B — Seek time — the physical cost of retrieving data from disk — which databases incur heavily since they spend substantial time reading from disk.**
The chapter states this directly: "Seek time can be a big factor in how fast or slow your algorithm is... B-trees are a popular data structure for databases, which is no surprise as databases spend a lot of time retrieving data from disk." A, C, and D name costs the chapter's analogy doesn't address.

**V3. B — 4 children; third child holds values between 15 and 25.**
Per the book's rule ("the number of children is one greater than the number of keys"), 3 keys → 4 children. Reading the ranges in order: child 1 (<5), child 2 (5–15), child 3 (15–25), child 4 (>25). A undercounts the children; C misplaces the range; D overcounts the children.

**V4. B — Because this is precisely the "best of both worlds" the chapter set out to find at the start — the search speed of a sorted array combined with the insertion speed of a linked list.**
The chapter's own framing, stated at both the opening and closing of the AVL section: "So we really want the search speed of a sorted array with a faster insertion speed," resolved by: "We have found our magic data structure: it's a balanced BST!" with both search and insertion confirmed O(log n). A, C, and D misstate how AVL insertion or balance factors actually work.

**V5. B — A splay tree's guarantee is amortized, not per-operation — a single individual search can still take as long as O(n), which could violate a hard deadline even if most searches are fast.**
This follows directly from the chapter's own stated tradeoff: splay trees guarantee good *total*/average performance across many operations, not a bound on any single operation — exactly the distinction a hard real-time deadline cannot tolerate. A, C, and D misstate or reverse the chapter's actual claims about splay tree guarantees.
