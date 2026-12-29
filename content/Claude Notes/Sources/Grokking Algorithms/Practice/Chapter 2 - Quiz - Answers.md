---
title: "Chapter 2 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 2 — Quiz — Answers

Answer key and explanations for [[Chapter 2 - Quiz]].

## Medium

**M1. B — Arrays store elements contiguously; linked lists scatter elements, each storing the next one's address.**
This is the chapter's foundational distinction, illustrated with the "chest of drawers" vs. "treasure hunt" analogies. A is false — arrays and linked lists are type-agnostic containers. C is false — either structure can hold sorted or unsorted data. D is false — both concepts exist across essentially every general-purpose language.

**M2. C — O(1).**
Arrays provide random access: knowing the start address and an index lets you compute any element's location directly, with no need to walk through other elements first. A and D don't match any structure in this chapter. B is binary search's running time (a different operation entirely), not array indexing.

**M3. A — O(1).**
The chapter states this explicitly, with the caveat built into the question's own phrasing ("where you already hold a reference to that node") — inserting just means changing what the previous element points to. B is the array's insertion cost, a common mix-up. C and D don't match this operation.

**M4. D — O(n²).**
Directly stated and derived step-by-step in the chapter: an O(n) scan, performed n times. A, B, and C are the running times of other algorithms covered elsewhere in the book (simple search, binary search/paper-folding, quicksort), not selection sort.

**M5. B — Big O notation ignores constant factors.**
The chapter walks through exactly this: the true average cost is O(n × 1/2 × n), but the 1/2 is a constant multiplier, which Big O conventionally discards, collapsing the expression to O(n × n) = O(n²). A misstates how Big O classification works (there's no "rounding up" mechanism). C is false — the shrinking scan is real and is exactly what produces the 1/2 factor the chapter discusses. D is false — selection sort scans only the *remaining* (not-yet-sorted) portion each pass.

## Hard

**H1. B.**
The chapter's "Which is used more" section explicitly credits caching: because array elements are contiguous, the computer can read ahead efficiently (prefetch), which linked lists cannot benefit from since each next address is only discovered by reading the current node. A is an unsupported generalization. C is backwards — the chapter notes linked lists typically use *more* memory per item (the pointer overhead), not less. D is a fabricated, unrelated claim.

**H2. B.**
The chapter states this precisely: "insertions and deletions are O(1) time only if you can instantly access the element to be deleted," which is why real implementations commonly track a list's first and last nodes directly. A, C, and D are fabricated conditions not present in the chapter.

**H3. B.**
`find_smallest` always iterates over every element of the current remaining sublist with no early exit or order-detection logic — this is explicit in the function's code listing (a plain `for` loop with no `break`). So selection sort performs the identical number of comparisons on sorted and shuffled input of the same size; it is non-adaptive. A, C, and D misattribute order-sensitive ("adaptive") behavior that the chapter's code doesn't exhibit — that behavior belongs to insertion sort, not selection sort.

**H4. B — A hash table.**
The hybrid structure (26 buckets, one per letter, each holding a linked list) is a simplified hash table with the first letter acting as a trivial hash function, bucketing collisions into a linked list per bucket — exactly the structure chapter 5 (hash tables) formalizes. A, C, and D name real structures from later chapters, but none match this bucketing/chaining pattern.

**H5. C — Array reading → O(1); Linked list insertion → O(1).**
This matches the chapter's table exactly: array reading is O(1), linked list insertion is O(1) (given direct node access). A is backwards for both halves (array reading is O(1), not O(n); array insertion is O(n), not O(1)). B is backwards for both halves. D is backwards for the array half (array insertion is O(n), not O(1)) and correct only for the linked list half, making it an inconsistent pairing.

## Very Hard

**V1. B.**
This workload is almost entirely dominated by frequent random-access reads via binary search, with the costly insert/re-sort operation happening rarely and batched — exactly the profile where an array's O(1) read advantage is exploited constantly while its O(n) insert weakness is paid only occasionally. A misapplies "linked list as safe default," ignoring that a sorted-order, random-access-heavy workload is precisely what arrays are built for. C is false — binary search absolutely requires a sorted structure with random access, which an array provides. D ignores the chapter's entire point about the read/insert asymmetry.

**V2. B.**
This is the precise mechanism the chapter gestures at and defers to chapter 4: Big O notation is defined to describe the *growth rate* as n increases, and constant multiplicative factors (like 1/2) don't change which growth-rate family an expression belongs to — O(n²/2) and O(n²) both describe quadratic growth, so the convention is to write the simplest form, O(n²). A is false — they're the same growth class, just written with/without the constant. C is a fabricated claim; there's no edition discrepancy here. D is a fabricated, irrelevant technicality.

**V3. A.**
Caching's benefit specifically comes from fitting *multiple* elements into one cache-line fetch; if a single element is already as large as (or larger than) a full cache line, there's no "room" left in that line for neighboring elements, so prefetching adjacent elements stops providing a meaningful speedup — eroding the array's practical caching advantage even though it still has guaranteed O(1) random access. B, C, and D describe superficial or irrelevant properties (small fixed size, sortedness, numeric type) that don't affect the underlying cache-line mechanics the chapter's caching point depends on.

**V4. B.**
Big O classification is about the dominant growth-rate term, and tracking one extra piece of bookkeeping information per pass (the second-smallest value) doesn't change the fundamental "scan all n remaining elements, n times" structure — it's a constant-factor tweak (saving at most one comparison in some later pass), not a change to the algorithm's shape. A, C, and D invent implausible relationships between "tracking more values" and asymptotic class that don't follow from how Big O analysis actually works.

**V5. B.**
This is the same nuance Chapter 1 establishes for Big O generally and this chapter makes concrete for selection sort specifically: the real formula for total comparisons is n(n−1)/2, which for n=10 gives 10×9/2 = 45 — not 100. O(n²) is the asymptotic growth classification of that formula (it drops the lower-order term and the leading constant of 1/2), not a literal promise of exactly n² operations for any given n. A applies O(n²) as if it were a literal formula, which is exactly the Big-O-as-worst-case-vs-growth-rate confusion this note and Chapter 1's note both flag. C repeats that same misconception. D is false — the comparison count for selection sort is fully deterministic and known in advance, independent of the specific values in the list (only their *order* would ever matter, and for selection sort, as H3 establishes, not even that).
