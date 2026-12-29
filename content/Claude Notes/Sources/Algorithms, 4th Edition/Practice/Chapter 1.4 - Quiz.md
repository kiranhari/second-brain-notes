---
tags: ["algorithms", "practice", "quiz"]
---

# Chapter 1.4 — Quiz

## Medium

**M1.** A formal tilde approximation `f(N) ~ g(N)` means:
- A. `f(N) = g(N)` for all N
- B. `lim(N→∞) f(N)/g(N) = 1`
- C. `f(N) ≤ g(N)` for all N greater than some N₀
- D. `f(N)` and `g(N)` have the same value at N = 1

**M2.** In a doubling experiment, if the ratio of consecutive running times converges to 2 as N doubles, the order of growth is most likely:
- A. Constant
- B. Logarithmic
- C. Linear
- D. Quadratic

**M3.** Which of these is a "property" rather than a "proposition" in the book's terminology?
- A. Binary search uses at most 1 + lg N compares in a sorted array of size N
- B. A doubling experiment shows the ratio of running times converging to about 8
- C. Bag, Stack, and Queue operations take O(1) time in the worst case
- D. Any sequence of M operations on a ResizingArrayStack costs O(M) total

**M4.** An array of N `double` values in Java requires approximately how many bytes?
- A. `8N`
- B. `16 + 4N`
- C. `24 + 8N`
- D. `32 + 8N`

**M5.** Why does the book prefer stating "ThreeSum uses ~N³/6 array accesses" over "ThreeSum is O(N³)"?
- A. Big-O notation is mathematically incorrect for this algorithm
- B. The tilde statement is more informative, giving an exact leading-order estimate rather than just an upper bound
- C. Big-O cannot describe cubic algorithms
- D. The tilde statement is easier to verify experimentally with a single run

## Hard

**H1.** `TwoSumFast` improves on `TwoSum` by sorting first and then binary-searching for each element's complement. What is the order of growth of `TwoSumFast`, and which single step is responsible for that order of growth (i.e., which step would dominate if it were removed and replaced by something slower)?
- A. O(N), dominated by the search phase
- B. O(N log N), with the sort and the search phase both contributing O(N log N)
- C. O(N²), dominated by the sort
- D. O(log N), dominated by the search phase alone

**H2.** A `Node` in a singly linked list (non-static inner class, one `Item` reference, one `Node` reference) uses how many bytes under the book's 64-bit accounting rules, and why is it more than a comparable static nested class would use?
- A. 32 bytes; same as a static class, no difference
- B. 40 bytes; inner (non-static) classes pay an extra 8 bytes for the hidden reference to their enclosing instance
- C. 24 bytes; inner classes save memory by sharing the enclosing object's overhead
- D. 48 bytes; each reference costs 16 bytes for inner classes

**H3.** Which statement correctly distinguishes a worst-case performance guarantee from amortized analysis?
- A. They are two names for the same concept
- B. A worst-case guarantee bounds every individual operation; amortized analysis bounds the average cost per operation over any long sequence, even if individual operations can occasionally be expensive
- C. Amortized analysis only applies to randomized algorithms
- D. A worst-case guarantee is weaker than an amortized bound

**H4.** The book argues Big-O notation is "not useful for predicting performance or comparing algorithms" primarily because:
- A. Big-O bounds are never mathematically provable
- B. Big-O only describes an upper bound — actual performance can be much better, and two different functions can both legitimately satisfy the same O(g(N)) bound
- C. Big-O cannot be computed for cubic or higher-order algorithms
- D. Big-O requires running the program first

**H5.** Why does sorting-then-binary-search for 3SUM (`ThreeSumFast`) only reduce the order of growth to ~N² log N (dominated in practice by the N² pair enumeration) rather than all the way to N log N like the 2SUM case?
- A. Because binary search does not work for triples
- B. Because there are only N elements to check in 2SUM, but still O(N²) pairs that must be enumerated to find a matching third element in 3SUM — the "outer" work itself is quadratic, unlike 2SUM's linear outer loop
- C. Because sorting for three elements requires cubic time
- D. Because the array must be sorted three separate times

## Very Hard

**V1.** Suppose an algorithm's true running time is `T(N) = 0.001·N³ + 1000·N`. For which range of N would a doubling experiment most likely mislead you into concluding the algorithm is linear rather than cubic, and why?
- A. Never — doubling experiments always correctly identify the dominant term
- B. For small-to-moderate N where `1000N` still dominates `0.001N³` (i.e., where `0.001N³ < 1000N`, roughly N < ~31,600) — the doubling ratio would track the linear term until N grows large enough for the cubic term to dominate
- C. For large N only, because large N always obscures the cubic term
- D. The mixture of terms makes doubling experiments always converge to ratio 8 regardless of N

**V2.** A String of length N uses `64 + 2N` bytes total (40 for the object, 24 + 2N for the backing char array). Given this, is it more memory-efficient to store 1,000 ten-character substrings taken from one 10,000-character source string, or to store 1,000 independently-constructed ten-character String objects (e.g., read individually from a file)? Explain.
- A. Independently-constructed strings are always more efficient because they are smaller individually
- B. Substrings sharing one backing array are far more efficient: the 1,000 substrings only add 1,000 × 40 = 40,000 bytes of String-object overhead on top of the one already-paid-for 10,000-character array, versus 1,000 fully independent strings each needing their own ~(24+2×10) = 44-byte array plus 40 bytes of object overhead, for ~84,000 bytes total
- C. They are identical in memory because String is always immutable
- D. Substrings are less efficient because they require extra offset/count bookkeeping that outweighs the savings

**V3.** Proposition E establishes O(M) total cost for M operations on a `ResizingArrayStack` that doubles its capacity on overflow and (in a fuller implementation) halves it when usage drops to 1/4 capacity. Why is the "shrink at 1/4, not at 1/2" threshold specifically important for keeping the amortized bound at O(1) per operation, rather than some asymmetric threshold like shrinking at exactly 1/2?
- A. The threshold doesn't matter; any shrink rule gives the same amortized bound
- B. Shrinking at exactly 1/2 capacity would allow an adversarial alternating push/pop sequence right at that boundary to repeatedly trigger a resize on almost every operation, destroying the amortized O(1) guarantee; the 1/4 threshold creates a buffer zone that guarantees many cheap operations must occur between any two resizes
- C. Shrinking at 1/4 wastes more memory than 1/2, which is the only downside
- D. The 1/4 threshold is required by Java's garbage collector, not by the algorithm's analysis

**V4.** The book notes that `f(N)` being `O(N²)` and `f(N) ~ aN log N` can both be true simultaneously for the same function. Reconcile this apparent tension and explain what it implies about using Big-O alone to decide between two candidate algorithms with stated Big-O bounds of O(N²) and O(N log N) respectively.
- A. This is a contradiction; the book's claim is an error
- B. `O(N²)` is a valid (but loose) upper bound for any function that grows no faster than N², including one that actually grows like N log N — so an algorithm's own stated Big-O bound, especially if derived loosely, does not tell you its actual tight growth rate; comparing two algorithms by their Big-O labels alone can be misleading if one bound is tight and the other is loose
- C. It implies N² and N log N are mathematically equal for all N
- D. It implies Big-O notation should never be used for upper bounds, only lower bounds
