---
title: "Chapter 2 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 2 — Quiz

No answers here — see [[Chapter 2 - Quiz - Answers]].

## Medium

1. What are the two child pointers of a binary search tree node used for?
   - A) Pointing to the previous and next value in insertion order
   - B) Splitting the key space into a left subtree (smaller keys) and right subtree (larger keys)
   - C) Pointing to the root and the current node's parent
   - D) Caching the two most recently accessed keys

2. What is the main reason binary search trees are impractical as on-disk structures?
   - A) They cannot store string keys
   - B) Low fanout causes frequent, expensive rebalancing and poor locality
   - C) They require more total storage space than B-Trees
   - D) They cannot support range queries

3. What is the smallest unit of data that can be erased on an SSD?
   - A) A cell
   - B) A page
   - C) A block
   - D) A die

4. What does "fanout" mean in the context of a B-Tree node?
   - A) The number of disk seeks required for a lookup
   - B) The maximum number of children/keys a node can hold
   - C) The number of sibling pointers a leaf has
   - D) The percentage of a node that is occupied

5. In a B+-Tree, where are values (as opposed to separator keys) stored?
   - A) Only in the root node
   - B) In root, internal, and leaf nodes equally
   - C) Only in leaf nodes
   - D) In a separate index file, never inside the tree

## Hard

6. A B-Tree lookup is described as O(log N) from two different perspectives in the chapter. What are they, and why does the distinction matter practically?
   - A) Best case and worst case; it matters for correctness
   - B) Number of block transfers (log base N) and number of comparisons (log base 2); it matters because seeks are vastly more expensive than in-node comparisons
   - C) Insert complexity and delete complexity; it matters for write throughput
   - D) Memory complexity and disk complexity; it matters for RAM sizing

7. A B-Tree leaf node overflows during an insert. What are the correct four steps to resolve this?
   - A) Delete the oldest key, insert the new one, done
   - B) Allocate a new node, move half the elements to it, insert the new element into the correct node, promote a separator key + pointer to the parent
   - C) Rebuild the entire tree from scratch with the new key included
   - D) Move the new key to an overflow page linked from the original node

8. Why does the book say B-Trees are built "bottom-up" rather than "top-down" like binary search trees?
   - A) The root node is always created last, by convention
   - B) Growth starts at the leaf level (via splits), which only then propagates upward to grow internal levels and, eventually, height
   - C) B-Trees are constructed by a separate offline build process, never incrementally
   - D) Leaf nodes are always deleted before internal nodes during teardown

9. What is the functional purpose of sibling pointers at the leaf level of a B-Tree?
   - A) To allow deletes without touching the parent node
   - B) To let a range scan move to the next leaf without climbing back up to the parent
   - C) To store a backup copy of each leaf's keys
   - D) To reduce the total number of leaf nodes needed

10. Why can a B-Tree's storage utilization (occupancy) be as low as ~50% without hurting performance?
    - A) Because unused space is compressed automatically
    - B) Because nodes intentionally reserve space for future insertions/updates, and this reserved space doesn't change lookup/traversal cost
    - C) Because 50% occupancy is the point at which merges are disabled
    - D) Because B-Trees automatically delete the least-used half of each node

## Very Hard

11. Two storage engines both claim "B-Tree index," but one performs far more disk seeks per range scan than the other, despite both having similar fanout. What is the most likely structural explanation?
    - A) One engine uses hash-organized files instead
    - B) One engine lacks leaf-level sibling pointers, forcing repeated parent traversal during the scan
    - C) One engine has a taller tree due to lower occupancy
    - D) One engine uses copy-on-write and the other does not

12. On an HDD-backed system, a B-Tree's fanout is tuned high specifically to reduce the number of seeks. If the same index were deployed unchanged on an NVMe SSD where random and sequential access costs are much closer together, what would be the most accurate expectation?
    - A) The B-Tree would stop working correctly
    - B) The high-fanout design remains correct and beneficial, but the specific cost advantage it provides over alternatives (e.g., relative to LSM-Trees) narrows, since the HDD-specific seek penalty it was compensating for is smaller on SSD
    - C) Fanout would need to be reduced to 2 to match SSD characteristics
    - D) The tree would need to switch to row-oriented storage

13. During a node split, the split-point key is "promoted" to the parent. During a nonleaf merge, a separator key is "demoted" from the parent. What invariant do both operations preserve?
    - A) That every node remains exactly 50% full
    - B) That the parent's separator keys continue to correctly bound the key ranges of all of its current children, after the number of children changes
    - C) That the tree height never changes during normal operation
    - D) That leaf nodes always outnumber internal nodes by a fixed ratio

14. A B-Tree implementation allows values to be stored in internal nodes as well as leaves (a "true" B-Tree, not a B+-Tree). What is the most direct practical cost of this design choice during a range scan, compared to a B+-Tree?
    - A) It requires more disk space overall, with no effect on scan logic
    - B) The scan cannot use binary search within nodes anymore
    - C) The scan must check for and collect values at internal nodes in addition to following leaf-level sibling pointers, since values are no longer confined to one structural location
    - D) It prevents the tree from supporting point queries

15. Given the chapter's complexity analysis, why is it conventionally acceptable to say a B-Tree lookup is "O(log N)" without specifying the logarithm's base, even though the practical seek cost depends heavily on fanout (the base)?
    - A) Because fanout never actually varies between implementations
    - B) Because changing the logarithm's base only changes the result by a constant multiplicative factor, which asymptotic (big-O) notation discards by definition, even though that constant factor is exactly what matters for real-world performance
    - C) Because seeks and comparisons are always equal in cost
    - D) Because O(log N) only applies to balanced trees, and all B-Trees are automatically balanced regardless of fanout
