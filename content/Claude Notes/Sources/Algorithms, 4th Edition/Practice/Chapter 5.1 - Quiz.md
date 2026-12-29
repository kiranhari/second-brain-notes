---
title: "Chapter 5.1 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 5.1 — Quiz
Unit note: [[Chapter 5.1 - String Sorts]] · Answers: [[Chapter 5.1 - Quiz - Answers]]

## Medium

**M1.** Key-indexed counting is best suited for keys that are:
A. Arbitrary-length strings
B. Small integers in a known bounded range `[0, R)`
C. Floating-point numbers
D. Objects with a custom `compareTo()`

**M2.** LSD string sort requires that the input strings:
A. Come from a small alphabet
B. Be sorted already on at least one character
C. All have the same length
D. Contain no duplicate characters

**M3.** In MSD string sort's `charAt()` convention, what does a return value of `0` (after the +1 shift) signify?
A. The character `'0'`
B. The string has ended at this position
C. An error occurred
D. The character is the first in the alphabet

**M4.** How many subarrays does 3-way string quicksort create at each partitioning step, regardless of alphabet size?
A. R
B. 2
C. 3
D. log R

## Hard

**H1.** Why does key-indexed counting achieve linear time despite the `N log N` lower bound proven in Chapter 2 for sorting?
A. It uses a faster comparison function
B. The lower bound applies only to algorithms that access data solely through comparisons; key-indexed counting uses keys as direct array indices instead
C. It only works on already-nearly-sorted data
D. The lower bound was later proven incorrect

**H2.** What specifically makes MSD string sort dangerous when switching from an ASCII alphabet (R=256) to Unicode (R=65536), per the book's own account?
A. Unicode strings cannot be compared with `compareTo()`
B. Each recursive call (especially for the many size-1 subarrays typical with distinct keys) must allocate and zero a `count[]` array proportional to R, so cost scales with R per subarray, not just with N
C. Unicode characters cannot be used as array indices
D. MSD string sort cannot handle more than 256 distinct characters at all

**H3.** Why does the book recommend 3-way string quicksort over MSD string sort as the general-purpose choice?
A. 3-way string quicksort is stable while MSD is not
B. 3-way string quicksort has no dependency on alphabet size R and uses no extra count/aux arrays, degrading gracefully on equal keys and shared prefixes
C. MSD string sort cannot handle variable-length strings at all
D. 3-way string quicksort always examines fewer total characters than MSD in every case

**H4.** In 3-way string quicksort, after partitioning on character `d`, which subarrays recurse at depth `d+1` versus depth `d`?
A. All three subarrays recurse at d+1
B. Only the "equal" subarray recurses at d+1; "less than" and "greater than" subarrays recurse at the same depth d
C. Only the "less than" subarray recurses at d+1
D. All three subarrays recurse at the same depth d

## Very Hard

**V1.** A dataset consists of a million strings, 900,000 of which are the exact same 50-character string, with the rest unique random strings. Which algorithm's performance degrades most severely due to this skew, and why?
A. 3-way string quicksort, because it cannot handle duplicate keys at all
B. LSD string sort, because it requires fixed-length keys
C. MSD string sort, because the 900,000 equal keys force deep recursion (up to 50 levels) with full-cost count[] allocation at every level, while 3-way string quicksort handles the same skew with just 3-way partitions and no R-dependent allocation
D. All three algorithms degrade identically since they have the same asymptotic complexity

**V2.** Why does the book claim 3-way string quicksort's `~2N ln N` character-compare bound is close to optimal "under very general assumptions," despite plain MSD string sort having a seemingly better `N logᵣN` bound (Proposition C)?
A. The `N logᵣN` bound hides an R-dependent constant/allocation cost per subarray that doesn't appear in a simple compare-count metric; the two bounds are measuring different things (character accesses including bookkeeping vs. pure character compares) and aren't directly comparable once you account for R's role
B. The two bounds are actually identical when simplified
C. 3-way string quicksort examines more characters in total but each comparison is cheaper
D. MSD's bound is simply wrong

**V3.** Given the relation `~2N ln N ≈ (N logᵣN) × (2 ln R)` noted in the book's proof sketch for Proposition E, what does this imply about how 3-way string quicksort's performance relative to MSD changes as R grows very large (e.g., R=65536 for Unicode)?
A. 3-way string quicksort becomes relatively more advantageous as R grows, since its cost has no R-dependence while MSD's effective per-character cost (via the `2 ln R` factor hidden in this relation, plus its actual allocation overhead) grows with R
B. The two methods remain equally efficient for all values of R
C. MSD string sort becomes faster as R grows
D. The relation implies 3-way string quicksort becomes unstable for large R
