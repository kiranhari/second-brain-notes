---
title: "Chapter 3.3 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 3.3 — Quiz
Unit note: [[Chapter 3.3 - Balanced Search Trees]] · Answers: [[Chapter 3.3 - Quiz - Answers]]

## Medium
**M1.** What does a 3-node in a 2-3 tree hold?
A. Three keys and four links
B. Two keys and three links
C. One key and three links
D. Three keys and three links

**M2.** How does a red-black BST represent a 2-3 tree's 3-node?
A. As a single node with two key fields
B. As two ordinary 2-nodes connected by a single left-leaning red link
C. As three separate 2-nodes
D. As a node with a special "triple" flag set

**M3.** What does `flipColors(h)` correspond to in the 2-3 tree view?
A. Rotating the tree to the left
B. Deleting a key
C. Splitting a temporary 4-node and passing the middle key up to the parent
D. Converting the root to a 2-node

## Hard
**H1.** Per Proposition F, what is the guaranteed height range for a 2-3 tree with N keys?
A. Always exactly lg N
B. Between ⌊log₃N⌋ and ⌊lg N⌋
C. Between 0 and N
D. Always N/2

**H2.** Per Proposition G, what is the worst-case height bound for a red-black BST with N nodes, and what tree shape achieves it?
A. lg N, achieved by a tree of all 2-nodes
B. 2 lg N, achieved by a 2-3 tree that is all 2-nodes except a single leftmost path of all 3-nodes
C. N, achieved by any unbalanced insertion order
D. log₃N, achieved by a tree of all 3-nodes

**H3.** Why does inserting a new key into a red-black BST always attach it as a RED node, never black?
A. Red nodes are faster to search
B. Attaching as red means the new node doesn't change the tree's black height by itself — only if rebalancing merges it into an existing node's color scheme does black height ever change
C. Black nodes cannot have children
D. It is an arbitrary convention with no structural reason

## Very Hard
**V1.** Why is "move the flipColors() call to before the recursive calls" enough to convert this section's bottom-up 2-3 tree insertion into top-down 2-3-4 tree insertion?
A. It isn't enough; a complete rewrite is needed
B. Doing the color flip before recursing splits any 4-node encountered on the way down (preemptively keeping the current node from ever being a 4-node), rather than discovering and splitting 4-nodes only after reaching the bottom and walking back up
C. It only works for trees with fewer than 100 nodes
D. It changes the algorithm from O(log N) to O(N)

**V2.** A red-black BST built from a given key set has average path length very close to 1.00 lg N, while its worst-case bound is 2 lg N. Why isn't the worst case actually encountered in most random insertion sequences?
A. The worst case (all 2-nodes except one all-3-node leftmost path) requires a very specific, non-generic pattern of relative key ordering that's unlikely to arise from typical/random insertions, even though it's a structurally valid red-black tree
B. The worst case never actually occurs under any circumstances; Proposition G is overly conservative with no basis
C. Red-black trees automatically detect and fix the worst-case shape
D. The worst case only occurs when N is odd
