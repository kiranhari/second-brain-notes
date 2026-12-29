---
title: "Chapter 5.2 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 5.2 — Quiz
Unit note: [[Chapter 5.2 - Tries]] · Answers: [[Chapter 5.2 - Quiz - Answers]]

## Medium

**M1.** In a trie, what does a node's null value signify?
A. A runtime error occurred
B. No key in the table has its last character at this node
C. The node has no children
D. The key is a duplicate

**M2.** What is the maximum number of array accesses needed to search for or insert a key of length L in a trie (Proposition G)?
A. L
B. L + 1
C. R
D. log L

**M3.** How many links does each node have in a ternary search trie (TST)?
A. R
B. log R
C. 3
D. 1

**M4.** What makes a trie's shape unique for a given set of keys (Proposition F)?
A. The alphabet size R
B. It is independent of insertion order
C. The specific hash function used
D. The order keys were deleted

## Hard

**H1.** Why is the average cost of a search miss in a trie (Proposition H, ~logᵣN) considered a remarkable property?
A. It means tries never have search misses
B. It is independent of the length of the keys involved — a search miss costs about the same whether keys are 7 characters or 20
C. It only applies to sorted tries
D. It means all search misses take constant time regardless of N

**H2.** Why does a TST use only 3N to 3Nw links while an R-way trie might need RN to RNw?
A. TSTs use a hash function to compress the alphabet
B. Each TST node replaces an R-way array with just 3 links (left/right at the same depth, mid at the next), effectively turning each potential R-way branch into a compact BST
C. TSTs only support alphabets of size 3
D. TSTs don't store values, only keys

**H3.** What is the key structural difference between following a TST's "mid" link versus its "left" or "right" link?
A. Mid always leads to a leaf; left/right always lead to internal nodes
B. Mid only exists for the root node
C. Mid advances to the next character position in the search key; left/right stay at the same character position, comparing against a different node's character
D. There is no difference; all three links behave identically

**H4.** Per the book's comparison table, when is an R-way trie preferable to a TST?
A. Always — tries are strictly better
B. When space is available and keys are short with a small alphabet, since tries offer essentially constant-time search
C. Only when keys contain only digits
D. Never — TSTs dominate in every case

## Very Hard

**V1.** A TST is built by inserting keys in sorted order versus a trie built from the same keys in sorted order. Which statement is correct?
A. Both structures are identical regardless of insertion order
B. The TST's shape depends on insertion order (like any BST) and sorted-order insertion risks an unbalanced, linked-list-like TST, while the trie's shape is unaffected by insertion order per Proposition F
C. Neither structure is affected by insertion order
D. Only the trie is affected by insertion order; the TST is always balanced

**V2.** Combining Propositions H and K: for N=1,000,000 random keys over alphabet size R=256, roughly how does a trie's average search-miss cost compare to a TST's, and why?
A. They are roughly equal, because TSTs are just a different representation of the same trie with no asymptotic time penalty
B. The trie examines about logᵣN ≈ 2.5 nodes; the TST examines about ln N ≈ 13.8 character compares — the TST pays roughly a factor of ln R ≈ 5.5 more compares, in exchange for using R/3 times less space
C. The TST is always faster than the trie regardless of R
D. The trie's cost grows with key length while the TST's does not
