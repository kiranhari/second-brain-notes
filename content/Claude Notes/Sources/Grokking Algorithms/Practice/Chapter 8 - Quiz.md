---
title: "Chapter 8 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 8 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 8 - Balanced Trees]]. No answers here — see [[Chapter 8 - Quiz - Answers]].

## Medium

**M1.** According to the chapter, what special property distinguishes a binary search tree (BST) from a plain binary tree?
A. Every node in a BST must have exactly two children
B. The value of a node's left child (and everything in its subtree) is smaller, and the right child's subtree is bigger
C. A BST can never have more than seven nodes
D. BSTs do not allow duplicate values anywhere in the tree

**M2.** Why does inserting already-sorted values into a plain BST (with no rebalancing) produce the worst-case shape?
A. Sorted values always land exactly in the middle of the tree
B. Each new value is bigger than everything already inserted, so it always becomes the rightmost node's right child, producing a long line
C. Sorted input causes the BST to reject the insert
D. BSTs automatically sort themselves regardless of insertion order

**M3.** What is the chapter's name for the single number that determines a tree's search/insert performance?
A. Balance factor
B. Node count
C. Height
D. Seek time

**M4.** What does an AVL tree's balance factor of 0 mean?
A. The node has no children at all
B. The left and right subtrees are exactly the same height
C. The tree needs to rotate immediately
D. The node is the root

**M5.** Per the chapter, what is the acceptable range for a balance factor before an AVL tree must rebalance?
A. Any value from 0 to the tree's total height
B. −1, 0, or 1
C. Exactly 0, with no tolerance
D. Any negative number, but never positive

## Hard

**H1.** The chapter states AVL trees require, at most, how many rebalancing operations per insert?
A. Zero — AVL trees never need to rebalance after the first build
B. Exactly one
C. One per level of the tree
D. As many as there are nodes in the tree

**H2.** In the book's own worked AVL example, inserting a new node ("30") triggers a rotation that moves a *different*, already-existing node ("20") rather than the newly inserted one. What does this illustrate?
A. The book made an error in its own example
B. Rotations don't always move the just-inserted node — which specific node moves depends on the tree's shape at that moment, not simply "whatever was added last"
C. AVL trees always rotate the newest node, and this was a special exception
D. Only leaf nodes can ever be rotated

**H3.** What is the defining behavior of a splay tree, per the book's zip-code lookup example?
A. It deletes a node after it has been looked up once
B. Every time a node is accessed, it is rotated up to become the new root
C. It stores a copy of every lookup in a separate cache structure
D. It rebuilds the entire tree from scratch after every search

**H4.** The book says splay trees offer "O(n log n) total" time for n searches. What kind of guarantee is this?
A. A worst-case guarantee for every individual search
B. An amortized guarantee across a sequence of operations — a single search can still take O(n) time
C. A best-case guarantee only
D. A guarantee that applies only to the very first search

**H5.** Why do B-trees allow more than one key per node, according to the chapter?
A. To reduce the number of comparisons needed in memory
B. Because binary trees are considered obsolete
C. This is part of what generalizes the structure beyond a strictly binary tree, letting each node (and thus each disk read) hold more information
D. To make the tree shorter regardless of how many nodes it has

## Very Hard

**V1.** A node in an AVL tree has a left subtree of height 4 and a right subtree of height 2. Using the book's balance-factor definition, what is this node's balance factor, and what does it indicate?
A. +2, right-heavy, no action needed
B. −2, left-heavy, outside the acceptable range, must rebalance
C. 0, perfectly balanced
D. +6, needs to be deleted

**V2.** The chapter compares B-trees to a grocery-shopping analogy. What specific real-world cost does this analogy map onto, and why does it matter for databases?
A. CPU cache misses, which don't apply to databases
B. Seek time — the physical cost of retrieving data from disk — which databases incur heavily since they spend substantial time reading from disk
C. Network latency between a client and a web server
D. The cost of sorting data before it's inserted

**V3.** Given a B-tree node holding the keys `[5, 15, 25]`, how many children does this node have, and what range of values does the third child subtree hold, per the book's rule?
A. 3 children; third child holds everything greater than 25
B. 4 children; third child holds values between 15 and 25
C. 4 children; third child holds values between 5 and 15
D. 5 children; third child holds everything less than 5

**V4.** Why does the chapter emphasize that AVL trees give both O(log n) search *and* O(log n) insertion, tying this directly back to the chapter's opening problem?
A. Because insertion in an AVL tree requires no searching at all
B. Because this is precisely the "best of both worlds" the chapter set out to find at the start — the search speed of a sorted array combined with the insertion speed of a linked list
C. Because AVL trees eliminate the need for balance factors once built
D. Because O(log n) insertion was never actually a goal of the chapter

**V5.** Suppose a system has a hard per-request latency deadline that must never be missed, even once. Based on the chapter's own description of the splay tree's guarantee, why would a splay tree be a risky choice for this system even though its typical performance is excellent?
A. Splay trees cannot be implemented in a way that supports deadlines at all
B. A splay tree's guarantee is amortized, not per-operation — a single individual search can still take as long as O(n), which could violate a hard deadline even if most searches are fast
C. Splay trees only work correctly on sorted input
D. This isn't actually a risk; splay trees guarantee O(log n) on every single operation just like AVL trees
