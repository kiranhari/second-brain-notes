---
title: "Chapter 3.3 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 3.3 — First-Principles Assignments
Unit note: [[Chapter 3.3 - Balanced Search Trees]] · Answers: [[Chapter 3.3 - First-Principles Assignments - Answers]]

1. **The encoding trick itself.** Restate why a 1-1 correspondence between two structures lets you "borrow" one structure's proven properties for the other, without naming trees specifically. Name the assumption this borrowing depends on. Identify the ground truth about what a mathematical correspondence actually guarantees. Rebuild why red-black BSTs inherit 2-3 trees' balance guarantee. Find a case where a correspondence could subtly fail to be preserved, breaking the inherited guarantee.

2. **Why the root is always re-blackened.** Restate why a red root would be structurally meaningless, without using the word "parent." Name the assumption about what color encodes. Identify the ground truth about what "black height" is actually measuring. Rebuild why forcing the root black costs nothing. Find a case (if any) where this re-blackening step could matter for correctness, not just convention.
