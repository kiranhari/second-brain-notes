---
title: "Chapter 3 — Quiz"
tags: [book-notes, algorithm-design-manual, quiz]
---

# Chapter 3 — Quiz
Unit note: [[Chapter 3 - Data Structures]] · Answers: [[Chapter 3 - Quiz - Answers]]

## Medium

**M1.** According to the chapter, what is the fundamental distinction between "contiguous" and "linked" data structures?
A. Contiguous structures are always faster
B. Contiguous structures are based on arrays (single slabs of memory); linked structures are based on pointers connecting distinct memory chunks
C. Linked structures can only store numbers, not strings
D. There is no real distinction — both terms describe the same underlying hardware behavior

**M2.** Why does deleting an item from an unsorted array take only O(1) time, despite deletion "leaving a hole" in the array?
A. Because unsorted arrays never actually need deletion
B. Because you overwrite the deleted slot with the last element in the array and decrement the count, instead of shifting everything over
C. Because deletion in an unsorted array is actually O(n), not O(1)
D. Because unsorted arrays use linked pointers internally

**M3.** What makes deletion from a singly-linked list slower (O(n)) than deletion from a doubly-linked list (O(1))?
A. Singly-linked lists don't support deletion at all
B. A singly-linked list has no way to reach the predecessor of the node being deleted without walking from the head; a doubly-linked list can retrieve it directly
C. Doubly-linked lists use arrays internally for deletion
D. Singly-linked lists require re-sorting after every deletion

**M4.** In a binary search tree, what does deleting a node with two children require?
A. Deleting both children first, then the node
B. Relabeling the node with the key of its in-order successor (the leftmost node of its right subtree), then deleting that successor node instead
C. It's impossible — nodes with two children can never be deleted
D. Converting the whole tree to an array first

**M5.** What is the key trick that makes `Find-Minimum` run in O(1) time for an unsorted array, a sorted array, and a balanced tree alike?
A. Sorting the structure before every query
B. Caching a pointer/index to the current minimum, updated in O(1) on insert and refreshed (folded into the cost of) each delete-minimum
C. Using a hash table instead of any of the three structures
D. It's actually impossible to achieve O(1) on an unsorted array

## Hard

**H1.** Why does inserting keys in already-sorted order into a binary search tree (built via the book's naive insertion algorithm) produce a bad result?
A. It produces a degenerate, linear-height tree (effectively a linked list), making all operations O(n) instead of O(log n)
B. It causes the tree to automatically rebalance itself
C. Sorted-order insertion is actually the best case for BSTs
D. It only matters if there are fewer than 10 nodes

**H2.** In the "Stripping Triangulations" war story, what combination of data structures let the greedy strip-peeling heuristic run fast (O(n·k)) instead of the naive O(n²)?
A. A hash table alone
B. A bounded-height priority queue (to find the longest remaining strip) combined with a dictionary (to quickly locate and update each triangle's entry in that queue)
C. A doubly-linked list alone
D. A binary search tree alone, with no auxiliary structure

**H3.** Why did the "String 'em Up" team's hash-table dictionary implementation still prove too slow, even after it was ~10x faster than their binary search tree version?
A. Hash tables cannot be used for string keys
B. Each of the roughly k straddling checks per concatenation still cost O(k) independently, even though consecutive queries differed by only one character — a structural inefficiency a plain hash table can't exploit
C. The hash table ran out of memory immediately
D. The team made an implementation error unrelated to the data structure choice

**H4.** What specifically allows the Rabin-Karp rolling hash to update in constant time when the search window shifts one position to the right?
A. It recomputes the entire hash from scratch each time, which happens to be fast
B. The update formula only needs to subtract off the outgoing character's weighted contribution, multiply by the base α, and add in the incoming character — all O(1) arithmetic operations
C. It only works for patterns of length 1
D. It requires re-sorting the text first

**H5.** Why does the chapter say a naive suffix tree, despite being fast, ran out of memory in the "String 'em Up" war story past ~2,000 characters?
A. Suffix trees cannot represent DNA sequences
B. A naive suffix tree builds a path of length k for every suffix of length k, leading to Θ(n²) total nodes — compressed suffix trees fix this by referencing back into the original string for O(n) space
C. Suffix trees are always slower than hash tables
D. The team used the wrong programming language

## Very Hard

**V1.** Both war stories in this chapter (triangle-strip peeling and DNA dictionary lookup) follow the same underlying problem-solving pattern. What is it?
A. Always start with the most sophisticated data structure available, to avoid having to upgrade later
B. Profile to find the single operation dominating runtime, understand precisely why the current structure's assumptions break down for that specific access pattern, then upgrade to a structure whose strengths actually match it — repeating as needed
C. Rewrite the entire program in a lower-level language whenever performance is inadequate
D. Avoid data structures entirely and rely only on raw loops for maximum control

**V2.** The chapter shows that a dynamic array achieves amortized O(1) insertion despite any single insertion sometimes costing O(m) (a full doubling-copy). Which of the following best explains *why* the total cost across n insertions is still O(n), not O(n²)?
A. Doublings never actually happen in practice
B. The doublings happen at geometrically increasing intervals, so summing each element's expected number of recopies forms a convergent geometric-style series bounded by roughly 2n total movements, not n per-element movements
C. Because arrays are contiguous, all insertions are automatically O(1) with no exceptions
D. Because the array is reallocated to exactly size n every time, with no wasted space

**V3.** Why does the chapter emphasize that hashing's *worst-case* bounds remain poor (e.g., O(n) search under chaining) even though its *expected*-case behavior is excellent?
A. Because hashing is fundamentally broken and should be avoided
B. Because a hash function's quality depends on the actual key distribution; an adversarial or pathological input distribution can force all keys into the same bucket, degrading every operation to linear time even though this is statistically unlikely for "ordinary" data
C. Because worst-case and expected-case are always identical for hash tables
D. Because the chapter only discusses hashing in a purely theoretical context with no practical relevance

**V4.** How does the relationship between contiguous arrays and linked lists as "recursive objects" (splitting an array into two smaller arrays; chopping the first element off a list to get a smaller list) connect to the chapter's broader data-structure design philosophy?
A. It doesn't connect — recursion is unrelated to data structure selection
B. It shows that the same recursive-decomposition thinking from Chapter 1 (permutations, subsets, trees, etc. as recursive objects) applies directly to the concrete structures built in this chapter, which is precisely what enables divide-and-conquer algorithms like quicksort and binary search to operate on them efficiently
C. It means arrays and linked lists are actually the same data structure
D. It only matters for structures larger than one million elements
