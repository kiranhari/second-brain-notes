---
title: "Chapter 7 - Quiz"
tags: [book-notes, algorithms, practice]
---

# Chapter 7 — Quiz

Multiple choice, tiered by difficulty, for [[Chapter 7 - Trees]]. No answers here — see [[Chapter 7 - Quiz - Answers]].

## Medium

**M1.** According to the chapter, what structural property distinguishes a tree from a general graph?
A. A tree must have exactly one leaf node
B. A tree cannot have cycles, and every node has at most one parent
C. A tree must always contain at least two children per node
D. A tree's edges must all point in the same direction

**M2.** In the chapter's file-directory BFS traversal, what happens the first time the algorithm encounters a folder?
A. It is entered immediately and searched before anything else
B. It is added to a queue to be searched later, and traversal continues with the current level
C. It is skipped entirely because folders cannot be traversed
D. It is deleted from the search since trees don't allow folders

**M3.** Why did the file-directory traversal code not need the `if person not in searched:` guard that the chapter 6 mango-seller code used?
A. Because folders never have duplicate names
B. Because trees have no cycles, so the same node can never be reached more than once
C. Because the queue data structure automatically removes duplicates
D. Because depth-first search doesn't use a queue

**M4.** What is the maximum number of children a node in a binary tree can have?
A. One
B. Two
C. Three
D. Unlimited, as long as they are all leaves

**M5.** In the book's Huffman coding example for the word "tilt," why can three distinct letters be encoded using only 2 bits instead of the usual 8?
A. Because 2 bits provide 4 possible combinations, which is enough to distinguish 3 symbols
B. Because ISO-8859-1 always uses 2 bits for short words
C. Because Huffman coding compresses every character to exactly 2 bits regardless of how many distinct symbols exist
D. Because the word "tilt" only has 2 letters that matter

## Hard

**H1.** Why can depth-first search not be relied upon to find the shortest path in a graph, per the chapter's social-network example?
A. DFS does not use recursion, so it cannot track distances
B. DFS descends fully into one branch before exploring others, so it may reach a farther match before ever checking a closer one on a different branch
C. DFS only works on binary trees, not general graphs
D. DFS and BFS always produce identical traversal orders, so the distinction doesn't matter

**H2.** In the "paranoid android" Huffman tree, P gets a 4-digit code and D gets a 2-digit code. What does this directly reflect?
A. P is alphabetically after D
B. D appears more frequently in the phrase than P, so it was merged into the tree later (closer to the root) in the bottom-up build, ending up with a shorter code
C. The tree was built randomly and the code lengths have no meaning
D. 4-digit codes are always assigned to letters appearing earlier in the alphabet

**H3.** Given the broken code `a = 0`, `b = 1`, `c = 00`, why is the binary string `001` ambiguous?
A. Because `0` is not a valid binary digit
B. Because `a`'s code is a prefix of `c`'s code, so you can't tell if you've finished reading `a` or are partway through `c`
C. Because `b`'s code is also present somewhere in the string
D. Because binary strings longer than 2 digits are always invalid in Huffman coding

**H4.** What property of trees guarantees that a valid Huffman tree can never produce the kind of ambiguity seen in H3?
A. Trees always have an even number of nodes
B. Letters live only at leaf nodes, and there is a unique root-to-leaf path for each leaf, so no code can ever be a prefix of another
C. Trees are always perfectly balanced
D. Binary trees never have more than 8 leaves

**H5.** Which statement correctly distinguishes ISO-8859-1 from UTF-8, per the chapter's sidebar?
A. ISO-8859-1 is variable-length (1-4 bytes); UTF-8 is always exactly 1 byte
B. ISO-8859-1 is a fixed 8-bit encoding (256 characters); UTF-8 is a variable-length (1-4 byte) encoding used to implement the broader Unicode standard
C. Both encodings are functionally identical and differ only in name
D. UTF-8 was created before ASCII and ISO-8859-1

## Very Hard

**V1.** Suppose a decoder is reading a Huffman-encoded bitstream one digit at a time, as the chapter describes. What guarantees that this process will always eventually land on a valid letter rather than looping forever?
A. The decoder has a maximum retry count built in
B. Trees have no cycles, so walking from the root by following bits is guaranteed to terminate at a leaf (a letter) rather than risk an infinite loop
C. ISO-8859-1 encoding prevents infinite loops automatically
D. Huffman trees are always exactly balanced, which prevents loops

**V2.** The chapter states a rooted tree is specifically necessary for Huffman decoding (not just "a tree" with no designated root). Why?
A. Rooted trees always have fewer nodes than unrooted ones
B. The decoder needs an unambiguous, known starting point to begin walking from for each new symbol; a general graph or unrooted tree does not guarantee one
C. Only rooted trees can have leaf nodes
D. Rooted trees are required so that symbolic links can be ignored

**V3.** Why does the chapter specifically use a *binary* tree for Huffman coding rather than, say, a tree where nodes can have three children?
A. Binary trees are faster to traverse in all cases
B. Binary digits (0 and 1) map naturally to exactly two branch choices per node; a third child would leave the corresponding digit undefined
C. Three-child trees cannot have leaf nodes
D. It is an arbitrary historical convention with no technical reason

**V4.** You trace both BFS and DFS traversals over the exact same `pics/` directory from the chapter and get two different file-print orders, yet both are described as correct. What does this demonstrate?
A. One of the two algorithms must have a bug, since correct algorithms always produce identical output
B. Both algorithms correctly visit every node exactly once, but "correct" here only guarantees completeness, not a specific visiting order — the two strategies make different choices about when to descend into a newly found folder
C. BFS and DFS are actually the same algorithm with different names
D. The output order is random and unrelated to which algorithm is used

**V5.** The chapter notes DFS "can be used to find the topological sort." Based on the chapter's own description of how DFS explores a tree (descending into a branch fully before backtracking), which property makes DFS well-suited to this, as opposed to BFS?
A. DFS visits nodes in alphabetical order, which is required for topological sort
B. DFS's natural recursive backtracking means a node is only fully "finished" after all its descendants have been explored, which lines up with the dependency-ordering requirement topological sort needs
C. DFS uses a queue just like BFS, so they are interchangeable for this purpose
D. Topological sort only works on binary trees, which is why DFS (used in this chapter for binary trees) applies
