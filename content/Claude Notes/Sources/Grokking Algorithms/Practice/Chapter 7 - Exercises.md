---
title: "Chapter 7 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 7 — Exercises

Applied practice questions for [[Chapter 7 - Trees]]. No answers here — see [[Chapter 7 - Exercises - Answers]].

1. Define, in your own words, the four terms the chapter says you need to understand before reading on: root, leaf, parent, child. Then state the one rule about parents that makes a tree different from a general graph.

2. The chapter's BFS file-listing code drops the `if person not in searched:` cycle-guard that the chapter 6 mango-seller code needed. Explain precisely why this is safe for a tree but would not be safe for an arbitrary graph.

3. Trace both the BFS-based and the DFS-based `printnames` code (as described in the chapter) over this directory, and write out the exact print order for each:
   ```
   docs/
     report.txt
     2024/
       jan.txt
       feb.txt
     notes.txt
   ```

4. A colleague adds a symbolic link inside a file directory your traversal code walks, creating a cycle. Using the chapter's own framing, explain what happens if you run the BFS-based `printnames` code on it unmodified, and what Python itself does about it.

5. Give a concrete real-world example (not from the chapter) where you would need BFS's shortest-path guarantee rather than DFS, and a second example where DFS's "go deep immediately" behavior is actually the better fit. Justify each using the chapter's own BFS-vs-DFS distinction.

6. Using the chapter's own rule ("left branch appends 0, right branch appends 1, stop at a leaf"), hand-decode the binary string `0001` against the "paranoid android" Huffman tree described in the chapter (P=0001, D=10). What letter(s) does `0001` spell, and how do you know you've reached a complete code rather than stopping early?

7. Explain, using the chapter's own broken `a=0, b=1, c=00` example, why a code where some codes are prefixes of others cannot be decoded unambiguously — then explain which specific tree property Huffman coding relies on to guarantee this never happens.

8. The chapter never explicitly uses the terms "pre-order," "in-order," or "post-order." Using only the BFS-vs-DFS contrast the chapter does give you, explain in your own words why "depth-first search" is really a *family* of orderings rather than one single fixed order, once you add the extra rule of visiting left-child vs. right-child vs. the node itself in different sequences.
