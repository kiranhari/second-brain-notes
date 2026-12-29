---
title: "Chapter 7 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 7 — Quiz — Answers

Answer key and explanations for [[Chapter 7 - Quiz]].

## Medium

**M1. B — A tree cannot have cycles, and every node has at most one parent.**
This is the chapter's formal definition: "a tree is a connected, acyclic graph," plus the one-parent rule stated earlier in the chapter. A, C, and D describe properties that have nothing to do with what actually makes something a tree rather than a general graph.

**M2. B — It is added to a queue to be searched later, and traversal continues with the current level.**
This is exactly the BFS-based `printnames` logic: when a folder is found, it's appended to `search_queue` rather than entered immediately — the current folder's remaining files/folders are processed first. A describes DFS behavior, not BFS. C and D are not supported by the chapter.

**M3. B — Because trees have no cycles, so the same node can never be reached more than once.**
The chapter states this directly: "There's no way we would accidentally search the same folder more than once or end up in an infinite loop... There simply isn't a way to revisit a folder." A is false (duplicate folder names aren't the relevant property). C and D misattribute the guarantee to the wrong mechanism.

**M4. B — Two.**
The chapter's definition: "A binary tree is a special type of tree where nodes can have at most two children (hence the name binary, meaning two)." A undercounts; C and D contradict the explicit "at most two" rule.

**M5. A — Because 2 bits provide 4 possible combinations, which is enough to distinguish 3 symbols.**
The chapter's own reasoning: for the word "tilt," only 3 distinct letters need to be told apart, and "we don't need 8 bits; we only need 2" since 2 bits (00, 01, 10, 11) give 4 possible codes — more than enough for 3 symbols. B and C misstate how the encoding works (ISO-8859-1 is always 8 bits, and Huffman codes are not fixed-length at all). D misreads the example.

## Hard

**H1. B.**
The chapter's social-network illustration shows DFS reaching a mango seller three degrees away on the leftmost branch "because the depth-first search went deep on the left node, it failed to realize that the right node is a mango seller that is much closer." This is precisely why the chapter states "Depth-first search cannot be used for finding the shortest path!" A, C, and D are not supported by the text — DFS does typically use recursion (which isn't the issue), works on any graph/tree (not just binary trees), and does not produce the same order as BFS (that's the whole point of the comparison).

**H2. B.**
Huffman's bottom-up build always merges the two lowest-frequency nodes first; more frequent symbols get merged later and end up structurally closer to the root, which means fewer branch choices (digits) are needed to reach them — shorter codes. The chapter states this directly: "the letters that show up more often have shorter codes" and specifically notes "D appears three times, so its code is just two digits versus I, which appears twice, and P, which appears only once." A, C, and D are not how Huffman trees are built — alphabetical order and randomness play no role.

**H3. B.**
Reading `0` from `001`, you cannot tell whether that's a complete code for `a` or the first digit of `c`'s longer code (`00`) — this is exactly the ambiguity the chapter demonstrates with this broken example, caused by `a`'s code being a prefix of `c`'s code. A misstates binary digit validity; C and D are not relevant to the actual source of the ambiguity.

**H4. B.**
The chapter states this guarantee explicitly: "letters only show up at leaf nodes. And there's a unique path from the root to each leaf node—that's one of the properties of trees. So we can guarantee overlap is not a problem." A, C, and D describe properties that are not required for (and not guaranteed by) a valid Huffman tree.

**H5. B.**
The chapter's sidebar is explicit: ISO-8859-1 is a fixed 8-bit encoding supporting 256 characters, while UTF-8 is "variable-length character encoding, which means characters can be anywhere from 1 to 4 bytes (8–32 bits)" and is the most common encoding implementing the broader Unicode standard. A reverses the two encodings' properties. C is false — they differ substantially. D is historically backwards (ASCII predates both ISO-8859-1 and UTF-8, as the chapter's sidebar timeline states).

## Very Hard

**V1. B.**
The chapter's own first-principles property: since trees have no cycles, a decoder walking bit by bit from the root is guaranteed to eventually reach a leaf (a letter) — there is no possibility of an infinite loop the way there could be with a cyclic graph. A, C, and D describe mechanisms the chapter never relies on for this guarantee.

**V2. B.**
The chapter states this directly: "We are using a rooted tree. Rooted trees have a root node, which is important because we need to know where to start! Graphs do not necessarily have a root node." Without a known, unambiguous starting point, "walk from the root one bit at a time" has no well-defined beginning. A, C, and D are unsupported distractors.

**V3. B.**
The chapter's closing reasoning: "the type of tree used here is called a binary tree. Binary trees can have at most two children—the left child and the right child. This makes sense because binary only has two digits. If there was a third child, it would be unclear what digit it is supposed to represent." A, C, and D are not the chapter's stated reasoning (and C is factually wrong — trees of any branching factor can have leaves).

**V4. B.**
Both algorithms visit every node in the tree exactly once (both correctly list every file), but "correct" for a traversal algorithm means completeness and (for BFS) a shortest-path guarantee where relevant — not a single canonical visiting order. The chapter explicitly shows both orders side by side as a "can you figure out which solution prints which order and why?" exercise, confirming both are valid, differently-ordered outputs of the same underlying tree. A, C, and D misunderstand what "correctness" means for a traversal.

**V5. B.**
Topological sort requires that every node's dependencies be fully resolved before the node itself is considered "done" — DFS's recursive structure naturally finishes exploring an entire subtree (all of a node's descendants) before backtracking past that node, which lines up with exactly this ordering requirement. BFS's level-by-level approach does not naturally produce this "finish all descendants first" guarantee. A, C, and D are not supported by the chapter's reasoning or by how topological sort actually works.
