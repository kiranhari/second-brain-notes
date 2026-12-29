---
title: "Chapter 8 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 8 — Exercises — Answers

Full worked answers for [[Chapter 8 - Exercises]].

### 1. Why arrays, linked lists, and balanced BSTs each behave the way they do
A **sorted array** searches in O(log n) because binary search can jump to the middle and discard half the remaining range each step — but inserting means physically shifting every element after the insertion point to make room, which costs O(n) in the worst case. A **linked list** inserts in roughly O(1) (just rewire a couple of pointers) because nothing else in memory needs to move, but it can't support binary search at all — there's no way to jump to "the middle" without walking node by node from the start, so search is O(n). A **BST**, when balanced, avoids both weaknesses because its ordering property (left smaller, right bigger, recursively) lets search behave like binary search (follow one root-to-leaf path, eliminating roughly half the remaining nodes each step) — *and* inserting a new node is just a pointer rewire at the bottom of that same search path, exactly like a linked list insert, with no shifting of existing elements required. The "when it's balanced" qualifier matters because both of these benefits depend on the search path staying short (O(log n)) — if the tree degenerates, the search-path benefit disappears and you're back to O(n), the worst of both worlds.

### 2. Inserting 5, 3, 8, 1, 4
- Insert 5 → root.
- Insert 3 → 3 < 5, goes left of 5.
- Insert 8 → 8 > 5, goes right of 5.
- Insert 1 → 1 < 5 (left), 1 < 3 (left of 3).
- Insert 4 → 4 < 5 (left), 4 > 3 (right of 3).

Resulting tree:
```
        5
       / \
      3   8
     / \
    1   4
```
Height: 2 (root → 3 → 1, or root → 3 → 4, is the longest path — two edges from root to the deepest leaves).

### 3. Inserting 1, 2, 3, 4, 5 (sorted order)
Every value is bigger than everything already in the tree, so each new node becomes the right child of the previous one:
```
1
 \
  2
   \
    3
     \
      4
       \
        5
```
Height: 4 (n − 1, for n = 5). This is exactly the chapter's worst case: "we keep having to add these nodes to the right since they are all bigger than the other nodes" — the tree degenerates into what is structurally a linked list, with height O(n) instead of the best-possible O(log n).

### 4. Balance factor for left height 3, right height 1
Using the book's definition (height(right subtree) − height(left subtree)): **1 − 3 = −2**. Since −2 falls outside the acceptable {−1, 0, 1} range, this node **does require rebalancing**. A negative balance factor beyond −1 means the node is **left-heavy** (the left subtree is too tall relative to the right), so the fix is a rotation that shortens the left side — a right rotation (possibly preceded by a left rotation on the left child first, if that child's own balance factor indicates a left-right case).

### 5. Why AVL trees need at most one rebalancing per insert
A new value is inserted as a leaf, which starts with balance factor 0 (no children to be unbalanced relative to). Walking back up the tree toward the root, each ancestor's height and balance factor is recomputed, since adding a node below it may have changed that ancestor's subtree height by exactly one level. The key fact: a single insertion can only increase the height of the path it was inserted on by **at most one level** per ancestor, so the first ancestor whose balance factor drifts outside {−1, 0, 1} is fixed immediately by one rotation (or one double-rotation, which is still a single rebalancing *operation*) — and that rotation restores the subtree's height to exactly what it was *before* the insertion. Because the height above that point is therefore unchanged from before the insert, no ancestor further up the tree can have had its balance factor affected at all, so there's nothing left to fix. This is why one rebalancing operation is always sufficient, never more, per insert.

### 6. Why repeated splay-tree lookups get faster
The book's zip-code example: the first time you look up a zip code, the search walks the normal root-to-node path, exactly like any BST. But a splay tree's defining behavior is that **the specific node just accessed is rotated all the way up to become the new root** of the tree. The next time that same zip code is looked up, there's no path to walk at all — the node is already sitting at the root, so the "lookup" is essentially instant. The structural change happening on every access is this **splay operation**: a sequence of rotations that moves the accessed node to the root while preserving the BST ordering property for every other node along the way.

### 7. Amortized vs. per-operation guarantees
An AVL tree's O(log n) guarantee is a **per-operation** guarantee: every single search, insert, or delete is individually bounded by O(log n) time, no exceptions. A splay tree's O(log n) guarantee is **amortized**: across a sequence of n operations, the *total* time is bounded by O(n log n) (i.e., O(log n) per operation *on average*), but any single operation within that sequence could individually take as long as O(n) — the guarantee only holds once you average over the whole sequence. This difference matters concretely in a **real-time or latency-SLA system** — e.g., a flight-control system or a trading system with a hard per-request deadline — where a single slow operation (even a rare one) could violate the deadline and cause real harm, regardless of how good the structure's average behavior is. An AVL tree (or any worst-case-bounded structure) is the safe choice there; a splay tree is only safe when you genuinely care about aggregate throughput over many operations and can tolerate occasional slow individual ones.

### 8. A B-tree node holding keys [10, 20, 30]
Per the book's rule ("the number of children is one greater than the number of keys"), 3 keys means **4 children**. Each child subtree is responsible for a specific range, exactly mirroring the BST ordering property generalized across multiple keys: child 1 holds all values **less than 10**; child 2 holds all values **between 10 and 20**; child 3 holds all values **between 20 and 30**; child 4 holds all values **greater than 30**.

### 9. The grocery-store analogy and what "seek time" actually means
In the book's analogy, driving to and from the grocery store repeatedly — once for milk, again for bread, again for coffee — wastes most of your time on travel, even though picking up each individual item once you're there is fast. The fix is to buy everything you need in a single trip. **Seek time** is the real-world equivalent for a storage device: the physical time it takes to move the read head (on a spinning disk) or otherwise locate and retrieve a block of data, as distinct from the comparison/processing time once that data is actually in memory. A purely in-memory Big O analysis counts *comparisons* (how many times you check "is this value bigger or smaller?"), which says nothing about how many separate physical trips to disk those comparisons require — two algorithms with identical comparison counts can have wildly different real-world speed if one requires dramatically more disk seeks than the other. B-trees are specifically designed to minimize the number of seeks (tree levels) by maximizing how much useful data (keys + children) is retrieved in each single seek (each node read).

### 10. A structure that's the wrong choice for a given pattern
**A splay tree inside a hard-real-time embedded control loop** is a clear mismatch: even though its amortized behavior is excellent, a single O(n) worst-case lookup (which can genuinely happen, as the book itself says "some searches may take as long as linear time") could blow through a hard timing deadline. An AVL tree's strict O(log n) **per-operation** guarantee is the right fit there instead, precisely because the system cannot tolerate even one slow outlier, no matter how rare, and has no interest in trading that safety for better typical-case throughput. (Equally valid answers: a B-tree for a small, purely in-memory lookup table with no disk involved at all — the extra per-node key-scanning overhead buys nothing without seek time to amortize against; or an AVL tree for a write-heavy workload with uniformly random access and no temporal locality — the extra rotation overhead from AVL's strict balancing buys little over a looser-balanced structure, and there's no locality for a splay tree to exploit either.)
