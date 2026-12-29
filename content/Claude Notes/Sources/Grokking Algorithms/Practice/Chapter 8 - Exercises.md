---
title: "Chapter 8 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 8 — Exercises

Applied practice questions for [[Chapter 8 - Balanced Trees]]. No answers here — see [[Chapter 8 - Exercises - Answers]].

1. The chapter opens by naming a gap: sorted arrays search in O(log n) but insert in O(n); linked lists insert fast but search in O(n). Explain, in your own words, exactly *why* each structure has the weakness it does, then explain why a BST's ordering property is what lets it avoid both weaknesses at once — when it's balanced.

2. Insert the values `5, 3, 8, 1, 4` (in that exact order) into an empty BST using the book's left-smaller/right-bigger rule. Draw (or describe in words) the resulting tree, then state its height.

3. Now insert `1, 2, 3, 4, 5` (in that exact order, already sorted) into an empty BST. Describe the resulting shape and explain, using the chapter's own framing, why this specific input order is the worst case.

4. A node in an AVL tree has a left subtree of height 3 and a right subtree of height 1. Compute its balance factor using the book's definition, and state whether this node requires rebalancing — and if so, in which general direction (left-heavy or right-heavy).

5. The book states AVL trees require "at most one rebalancing" per insert. Explain why this is true by walking through what happens as you update balance factors from a newly inserted leaf back up to the root.

6. Using the book's zip-code lookup example, explain in your own words why a splay tree's `lookup` for a repeated query gets faster over time, and name the specific structural change that happens each time a node is accessed.

7. The book says splay trees give "O(n log n) total... that is, O(log n) per search" across n searches, even though any single search can be O(n). Explain the difference between this *amortized* guarantee and the *per-operation* guarantee AVL trees give, and describe one real scenario where that difference would actually matter.

8. A B-tree node holds the keys `[10, 20, 30]`. Using the book's own rule ("the number of children is one greater than the number of keys"), state exactly how many children this node has, and describe what range of values each child subtree is responsible for.

9. Explain the book's grocery-store analogy for B-trees in your own words, then explain precisely what "seek time" means and why it's a cost that a purely in-memory Big O analysis of comparisons would miss entirely.

10. Pick one of the three structures covered in this chapter (AVL tree, splay tree, B-tree) and describe a realistic access pattern or system constraint where it would clearly be the *wrong* choice compared to one of the other two — justify your answer using the chapter's own tradeoffs, not just "it's slower."
