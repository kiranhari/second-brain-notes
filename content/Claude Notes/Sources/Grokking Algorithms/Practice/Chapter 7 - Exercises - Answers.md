---
title: "Chapter 7 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 7 — Exercises — Answers

Full worked answers for [[Chapter 7 - Exercises]].

### 1. Root, leaf, parent, child — and the one-parent rule
**Root**: the one node with no parent, the single entry point into the whole tree. **Leaf**: a node with no children. **Parent**: a node that has at least one child hanging off it. **Child**: a node reached directly from a parent. The rule that makes a tree different from a general graph: **every node has at most one parent** (the root has zero, every other node has exactly one). A general graph places no such restriction — a node can have many "incoming" connections from many different nodes, which is exactly what makes cycles possible in a graph but structurally impossible in a tree.

### 2. Why the cycle-guard is safe to drop for a tree, unsafe for a general graph
In the chapter 6 mango-seller graph, a person could be reachable through multiple different paths (friend-of-friend relationships can loop back), so without tracking `searched`, the same person could be re-added to the queue multiple times, potentially causing infinite reprocessing if a cycle exists. In a tree, by definition, **each node has exactly one parent and there are no cycles** — there is exactly one path from the root to any given node, so a traversal can never reach the same node twice no matter which path it explores. Dropping the guard is safe specifically because the structure itself guarantees the problem the guard was protecting against (revisiting/looping) cannot occur.

### 3. BFS vs. DFS trace on the `docs/` directory
Directory listing alphabetically sorted at each level: `docs/` contains `2024/`, `notes.txt`, `report.txt` (alphabetical: `2024` < `notes.txt` < `report.txt` as strings); `2024/` contains `feb.txt`, `jan.txt`.

- **BFS order**: process `docs/` first — `2024/` is a folder, so queue it (don't enter yet); `notes.txt` is a file, print it; `report.txt` is a file, print it. Then dequeue `2024/` and process it: `feb.txt` printed, `jan.txt` printed.
  Print order: `notes.txt`, `report.txt`, `feb.txt`, `jan.txt`.
- **DFS order**: process `docs/` — `2024/` is a folder, descend immediately: inside, `feb.txt` printed, `jan.txt` printed, then return. Continue `docs/`: `notes.txt` printed, `report.txt` printed.
  Print order: `feb.txt`, `jan.txt`, `notes.txt`, `report.txt`.

This mirrors the book's own `pics/` example exactly: BFS finishes the current level before descending; DFS descends the moment it hits a folder.

### 4. A symbolic link creating a cycle in BFS-based `printnames`
Per the chapter's own sidebar, if a symbolic link creates a cycle (e.g., a folder that links back to one of its own ancestors), running the unmodified BFS-based `printnames` on it would risk an infinite loop, since the code has no cycle-guard (it was deliberately dropped because trees don't need one — but a symlinked directory is no longer truly a tree). In practice, Python itself detects this specific failure mode when the filesystem call chain gets too deep and raises `OSError: [Errno 62] Too many levels of symbolic links` rather than hanging forever — the chapter notes this explicitly and deliberately ignores symbolic links for the rest of the chapter's examples to keep things simple.

### 5. Real-world BFS-appropriate and DFS-appropriate examples
**BFS-appropriate**: finding the nearest available customer-support agent in a company's reporting hierarchy who has the skill you need — you want the *closest* match (shortest path), exactly the guarantee the chapter says only BFS provides; DFS could easily return someone several levels deep on the first branch explored while a much closer match sits one level down an unexplored branch.
**DFS-appropriate**: validating that every file inside a deeply nested project directory parses correctly (e.g., linting every `.py` file in a repo) — there's no "closest" requirement at all, you just need to visit every node exactly once, and DFS's simpler recursive implementation (no explicit queue needed) is a perfectly good, often more memory-efficient, fit.

### 6. Decoding `0001` against the "paranoid android" tree
Starting at the root: digit `0` → go left; digit `0` → go left again; digit `0` → go left again; digit `1` → go right. Per the chapter's stated code for P (`0001`), this exact 4-digit sequence lands on the leaf labeled **P**. You know you've reached a *complete* code (not an early stop) because **letters only ever live at leaf nodes** in a Huffman tree — the moment the walk lands on a leaf, there are no further children to descend into, so the walk necessarily stops there, and that stopping point is unambiguous by construction.

### 7. Why `a=0, c=00` is ambiguous, and which tree property fixes it
Given the binary string `001`: reading `0` could either be a complete code for `a`, or the beginning of `c`'s code (`00`). This ambiguity exists specifically because `a`'s code is a **prefix** of `c`'s code — in tree terms, the node for `a` sits on the path from the root to the node for `c`, meaning `a` is *not* a leaf, it's an internal node you pass through on the way to `c`. Huffman coding structurally rules this out by guaranteeing **every symbol lives only at a leaf node, never at an internal node** — combined with the tree fact that there's a unique root-to-leaf path for every leaf, this guarantees no valid code can ever be a prefix of another, which is exactly the property (called "prefix-free") that makes one-bit-at-a-time decoding unambiguous.

### 8. DFS as a family of orderings, reasoned from BFS-vs-DFS alone
The chapter's BFS-vs-DFS contrast already shows that "depth-first search" means "descend into whatever you find immediately, rather than queueing it" — but it doesn't specify *when*, relative to a node's own value, you print/process that node versus its children. On a binary tree specifically, once a node can have a distinguishable **left** and **right** child, you get to choose: process the node first and then descend (book's own DFS code does roughly this — print the file itself inline as it's listed, then descend into subfolders after), process the node strictly after both children are fully explored, or process it in between visiting the left and right subtrees. Each of these choices is still "depth-first" by the chapter's definition (you always descend into a child immediately rather than queuing it) — the *only* thing that changes between them is exactly when, relative to the recursive descent, you do the node's own "visit" work. That's precisely why depth-first search isn't one fixed order but a family of orders that share the same core strategy.
