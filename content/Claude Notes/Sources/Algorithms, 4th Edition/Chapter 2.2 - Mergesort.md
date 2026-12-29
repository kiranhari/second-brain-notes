---
title: "Chapter 2.2 — Mergesort"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 2.2
tags: [book-notes, algorithms, java, sorting]
status: done
---

# Chapter 2.2 — Mergesort

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 2 "Sorting," Section 2.2 "Mergesort," pp. 270–286.

> [!summary] One-line takeaway
> Mergesort recursively sorts the two halves of an array and merges the results, guaranteeing N log N time (at the cost of N extra space) — and the proof that no compare-based sort can do fundamentally better makes mergesort the book's proof that this problem's difficulty has a hard, provable floor.

## Why this matters
Mergesort is the book's first "divide and conquer" algorithm and the vehicle for a genuinely profound result: a mathematical lower bound on sorting itself (Proposition I), proving mergesort asymptotically optimal among compare-based sorts (Proposition J). It also reappears later as the real-world basis for sorting linked lists and for external (disk-based) sorting.

## Direct quotes from the source
> [!quote] On the core idea
> "To sort an array, divide it into two halves, sort the two halves (recursively), and then merge the results."

> [!quote] On the central tradeoff
> "One of mergesort's most attractive properties is that it guarantees to sort any array of N items in time proportional to N log N. Its prime disadvantage is that it uses extra space proportional to N."

> [!quote] On the lower-bound result
> "No compare-based sorting algorithm can guarantee to sort N items with fewer than lg(N!) ~ N lg N compares."

> [!quote] On what optimality actually buys you
> "Good upper bounds allow software engineers to provide performance guarantees... good lower bounds spare us the effort of searching for performance improvements that are not attainable."

## The chapter in full (so you never need to go back to the source)

### 1. Merging: the core primitive
**Merging** combines two already-sorted arrays into one larger sorted array. The abstract in-place `merge(a, lo, mid, hi)` method merges `a[lo..mid]` with `a[mid+1..hi]` back into `a[lo..hi]`: it first copies `a[lo..hi]` into an auxiliary array `aux[]`, then walks two pointers `i` (into the left half) and `j` (into the right half) through `aux[]`, at each step choosing the smaller of `aux[i]`/`aux[j]` (with explicit checks for either half being exhausted) to write back into `a[]`.

### 2. Top-down mergesort (Algorithm 2.4)
Classic recursive divide-and-conquer: `sort(a, lo, hi)` returns immediately if `hi <= lo`; otherwise splits at `mid = lo + (hi-lo)/2`, recursively sorts `a[lo..mid]` and `a[mid+1..hi]`, then merges them. The `aux[]` array is allocated **once** in the outer public `sort()` method (not per-merge) to avoid the cost of repeated allocation.

**Proposition F**: top-down mergesort uses **between ½N lg N and N lg N compares** to sort any array of length N. *Proof*: the recurrence `C(N) = C(⌊N/2⌋) + C(⌈N/2⌉) + N` (compares to sort each half, plus up to N for the merge) solves exactly to `N lg N` when N is a power of 2 (derived by repeated substitution: `C(2ⁿ)/2ⁿ = C(2ⁿ⁻¹)/2ⁿ⁻¹ + 1`, telescoping to `C(2ⁿ)/2ⁿ = n`, so `C(N) = N lg N`); the lower bound follows because each merge needs at least `⌊N/2⌋` compares. An equivalent visualization: the **subarray dependence tree** has exactly `lg N` levels, each level doing a total of `N` compares across all its merges, for `N lg N` total — this proof holds **regardless of input values or order** (unlike selection/insertion sort, mergesort's compare count is essentially input-independent).

**Proposition G**: top-down mergesort uses **at most 6N lg N array accesses** — each merge costs at most `6N` accesses (`2N` to copy into `aux[]`, `2N` to copy back, up to `2N` for compares), applied across `lg N` levels.

These two propositions put mergesort in a different performance class from Section 2.1's elementary sorts: `N log N` instead of `N²` means you can sort *huge* arrays (millions+ of items) in time proportional to barely more than it takes to just look at every entry once — something selection/insertion sort simply cannot do at scale. The cost is **O(N) extra space** for the auxiliary array (mergesort is *not* in-place).

### 3. Three practical improvements
1. **Use insertion sort for small subarrays** — since recursion guarantees the base-case logic runs very often, optimizing it (cutoff length ~15) yields a book-cited 10–15% speedup overall.
2. **Test whether the array is already in order** — skip the `merge()` call entirely when `a[mid] <= a[mid+1]`; this makes sorting an already-sorted array run in linear time (recursive calls still happen, but merges are skipped).
3. **Eliminate the copy to the auxiliary array** — via a "recursive trickery" where two mutually recursive sort methods swap the roles of the input array and aux array at each recursion level, avoiding ever copying data just to merge it.

The book frames these explicitly as *optional*, not mandatory best practice: "our discussion of such improvements is not necessarily a recommendation to always implement them... your best bet is to use the simplest implementation... and then refine it if it becomes a bottleneck" — test any such optimization experimentally before trusting it.

### 4. Bottom-up mergesort (Algorithm MergeBU)
An alternative organization needing **less code** than the recursive version: instead of thinking top-down (split big problems into small ones), build sorted subarrays bottom-up — merge all adjacent pairs of size-1 "subarrays" into size-2 sorted subarrays (one pass), then merge adjacent size-2 subarrays into size-4 (another pass), doubling subarray size each pass, until one pass merges the whole array. Implementation: for `sz` doubling from 1 while `sz < N`, for each `lo` stepping by `2·sz`, merge `a[lo..lo+sz-1]` with `a[lo+sz..min(lo+2sz-1, N-1)]`.

**Proposition H**: bottom-up mergesort uses **between ½N lg N and N lg N compares and at most 6N lg N array accesses** — exactly the same bounds as top-down. *Proof*: the number of passes is exactly `⌊lg N⌋`, each pass does exactly `6N` array accesses and between `N/2` and `N` compares. When N is a power of 2, top-down and bottom-up perform the **exact same** compares/accesses, merely in a different order.

Bottom-up mergesort is specifically **the method of choice for sorting linked lists** — it can rearrange links in place (size-1, then size-2, then size-4 sorted sublists) without allocating any new list nodes, something arrays-based approaches can't match.

The book's general lesson: whenever you encounter a divide-and-conquer algorithm, it's worth considering both the top-down (recursive) *and* bottom-up (iterative, build-small-solutions-up) framing — both are valid lenses on the same underlying idea.

### 5. The complexity of sorting — a hard lower bound
To study the *intrinsic* difficulty of sorting, the book restricts to **compare-based algorithms**: those that learn about items *only* by comparing keys pairwise (an arbitrary amount of other computation is allowed between compares, but no other way to inspect a key's value). All of this chapter's sorts fall in this class (via the `Comparable` restriction).

**Proposition I**: no compare-based sorting algorithm can guarantee to sort N items with fewer than **lg(N!) ~ N lg N compares**. *Proof sketch*: model any compare-based algorithm as a binary **compare tree** — each internal node is a compare `i:j` (left subtree = outcome `a[i]<a[j]`, right = `a[i]>a[j]`), each leaf is a discovered permutation of the input. The tree must have **at least N! leaves** (one per possible permutation — missing even one means the algorithm fails on that input ordering). A binary tree of height h has **at most 2^h leaves** (a complete tree maximizes leaves for a given height). Combining: `N! ≤ 2^h`, so `h ≥ lg(N!) ~ N lg N` (via Stirling's approximation) — and `h` is exactly the worst-case compare count, since it's the longest root-to-leaf path. This proof applies to **any conceivable** compare-based algorithm, not just the ones in this book.

**Proposition J**: mergesort is an **asymptotically optimal compare-based sorting algorithm** — Proposition H gives mergesort's worst case as `~N lg N` (an upper bound on the *problem's* difficulty: a better algorithm would need to beat this), and Proposition I proves `~N lg N` is also a **lower bound** (no algorithm can do better) — together these pin the problem's intrinsic difficulty down to exactly `~N lg N`, with mergesort achieving it.

**Why this matters practically, and its limits**: good upper bounds let engineers *guarantee* performance (the book notes real documented cases of poor performance traced to using a quadratic sort where a linearithmic one belonged); good lower bounds save you from chasing improvements that provably cannot exist. But optimality here is narrowly scoped — mergesort is **not** optimal in *space* usage, the proven worst case may not reflect typical practical inputs, non-compare costs (like array accesses) can matter, and some data can be sorted without compares at all (foreshadowing Chapter 5's string-sorting methods, and radix-style sorts) — which is exactly why the book goes on to cover quicksort, heapsort, and more.

### 6. Q&A highlights
- Mergesort vs. shellsort in practice: close, typically mergesort ~1.2× faster with a well-tuned shellsort increment sequence — no one has proven shellsort is linearithmic for random data (only a proven gap exists for worst case), so there's a theoretical asterisk even though it rarely matters practically.
- `aux[]` is a static field (not local to `merge()`) specifically to avoid repeated array-allocation overhead across the huge number of tiny merges — a cleaner alternative (passing `aux[]` explicitly through the recursive calls) is deferred to an exercise to keep the text's code uncluttered.
- Duplicate values: an array of all-identical values sorts in linear time (thanks to the sorted-check optimization), but an array alternating between just *two* distinct values (e.g., one value in all odd positions, another in all even positions) still costs the full linearithmic time, because that input still satisfies the same underlying recurrence as fully-distinct keys.

## Core concepts (quick-scan version)

| Fact | Value |
|---|---|
| Top-down mergesort compares | between ½N lg N and N lg N (Proposition F) |
| Top-down mergesort array accesses | at most 6N lg N (Proposition G) |
| Bottom-up mergesort compares/accesses | identical bounds to top-down (Proposition H) |
| Extra space | O(N) — mergesort's prime disadvantage |
| Lower bound for ANY compare-based sort | ~N lg N compares (Proposition I) |
| Mergesort's optimality | asymptotically optimal among compare-based sorts (Proposition J) |
| Best practical use of bottom-up variant | sorting linked lists in place, no extra node allocation |

## Explain it simply (the Feynman test)
Mergesort is like sorting a huge pile of papers by splitting it in half, handing each half to a friend to sort (who splits *their* half again, and so on, down to piles of one sheet — trivially "sorted"), and then you combine two sorted piles back together by repeatedly taking whichever pile's top sheet comes first — like merging two already-sorted stacks of index cards by always grabbing the smaller top card.

The "lower bound" proof is like proving a maze has no shortcut shorter than a certain number of steps by showing it must branch enough times to reach every possible exit — if there are a million possible exits and each step in the maze only lets you choose one of two directions, you need at least `log₂(1,000,000)` steps no matter how cleverly you navigate, because fewer steps simply can't reach enough distinct places.

## First-principles breakdown
**Claim: mergesort is asymptotically optimal among compare-based sorts.**
1. *Plain statement*: no algorithm that only learns about data by comparing two items at a time can sort faster, in the worst case, than mergesort already does.
2. *Fundamentals*: sorting N distinct items means picking out which one of `N!` possible orderings is the actual one; each compare only yields one bit of information (which of two items is bigger); any information-gathering process using 1-bit questions needs at least `log₂(number of possibilities)` questions in the worst case to distinguish between all possibilities.
3. *Proven, not observed*: this is a **Proposition**, derived from a counting argument about binary trees (leaves ≤ 2^height) applied to the fact that there must be at least N! distinguishable outcomes — not something discovered by timing experiments.
4. *Rebuild*: `N!` possible orderings require `≥ log₂(N!) ≈ N log₂N` yes/no questions in the worst case (Stirling's approximation); mergesort actually achieves `~N log₂N` compares; therefore nothing fundamentally beats mergesort's *compare count*, full stop — this isn't a statement about *this book's* algorithms, it covers every possible compare-based algorithm anyone could ever invent.
5. *Hidden boundary*: this bound is strictly about compare-based algorithms and strictly about compare *count*, not wall-clock time, not space usage, and not algorithms that exploit non-comparison information about the data (e.g., if keys are known to be small integers, radix sort in Chapter 5 sorts without ever comparing two keys directly, and can beat `N log N`) — "optimal" here is optimal *within a specific, narrow model of computation*, a distinction the book is explicit and careful about.

## Visual representation

```mermaid
flowchart TD
    A["a[0..15]"] --> B["a[0..7]"]
    A --> C["a[8..15]"]
    B --> D["a[0..3]"]
    B --> E["a[4..7]"]
    C --> F["a[8..11]"]
    C --> G["a[12..15]"]
    D --> D1["a[0..1]"] & D2["a[2..3]"]
    E --> E1["a[4..5]"] & E2["a[6..7]"]
```
Top-down mergesort's recursive split — exactly `lg N` levels deep, merges happen bottom-up as the recursion unwinds.

```mermaid
flowchart LR
    S1["sz=1: merge adjacent singles"] --> S2["sz=2: merge adjacent pairs"] --> S3["sz=4: merge adjacent quads"] --> S4["sz=8: merge the two halves"] --> Done(["sorted"])
```
Bottom-up mergesort's pass structure — same total work as top-down, organized iteratively instead of recursively.

## Worked example — built directly in your vault
Implemented, compiled, and verified in `Examples/`:
- `Merge.java` — top-down mergesort (Algorithm 2.4), with `aux[]` allocated once in the public `sort()`.
- `MergeBU.java` — bottom-up mergesort, sharing the same `merge()` logic.
- `MergeDemo.java` — generates a random array, sorts a copy with each implementation, asserts `isSorted()`, and confirms both produce identical sorted output (verifying Proposition H's claim that both algorithms are equivalent for power-of-2-length inputs, and correct regardless of length).

```bash
javac Merge.java MergeBU.java MergeDemo.java StdOut.java StdRandom.java
java MergeDemo
```
Verified: both implementations produced correctly sorted, matching output.

## Real-world implementation guide
1. If you're sorting a linked list (no random access, so quicksort's in-place partitioning doesn't translate cleanly), bottom-up natural mergesort is the standard, correct real-world choice — this is literally what the book recommends and is close to what many language runtimes use for linked structures.
2. If you need a **stable** sort (preserve relative order of equal keys) — relevant for multi-key sorts, e.g. sort by last name, then by first name as a tiebreaker — mergesort as written here is naturally stable (merging always takes from the left half on ties), unlike the in-place quicksort covered next. Confirm this matters for your use case before picking a sort.
3. If memory is tight (e.g., embedded/large-data contexts where O(N) extra space is unaffordable), mergesort's "prime disadvantage" directly rules it out — this is exactly when Section 2.3's in-place quicksort becomes the better default.

Checklist:
- [ ] Identify whether any sort you rely on needs to be stable; if so, confirm your language's default sort actually guarantees that (Java's `Collections.sort()`/`Arrays.sort(Object[])` does; `Arrays.sort(int[])` does not, since primitives have no distinguishable "identity" to preserve).
- [ ] If sorting a linked structure, consider bottom-up natural mergesort instead of converting to an array first.
- [ ] Run `Examples/MergeDemo.java` and compare its behavior to `Examples/SortDemo.java` from 2.1 on a large random array size (e.g. 10,000) to directly observe N log N vs. N² in practice (time it with `Stopwatch` from Section 1.4's examples).

## What the source doesn't tell you — community perspective (2024–2025)
- **Timsort** (Python's default, and Java's `Collections.sort()`/`Arrays.sort(Object[])`) is a hybrid of exactly this section's two ideas plus Section 2.1's insight: it detects naturally-occurring sorted "runs" (like natural mergesort, Exercise 2.2.16) and merges them using an insertion-sort cutoff for small runs — making it, in practice, often faster than naive mergesort on real-world (partially ordered) data, while retaining mergesort's stability and `O(N log N)` worst case.
- **The N!-leaves lower-bound proof** (Proposition I) is a specific instance of a more general technique called an **information-theoretic** or **decision-tree lower bound**, widely used elsewhere in complexity theory (e.g., for proving lower bounds on comparison-based selection, or in cryptographic hardness arguments) — worth knowing the proof technique generalizes well beyond sorting.
- **External sorting** (sorting data too large to fit in memory, e.g., huge log files) in real systems is literally a generalization of bottom-up mergesort: sort chunks that fit in memory, write each as a sorted "run" to disk, then repeatedly merge runs — this is the standard real-world technique behind large-scale ETL/database sort operations, directly descended from this section's ideas.

## Deeper commentary — how this applies to your setup specifically
The stability property is the most immediately actionable idea here for everyday Java/backend work: any time you sort by one key and then need a secondary tiebreak key to survive a second sort pass, you need a stable sort — Java's object sort gives you this for free (it's mergesort/Timsort under the hood), which is a direct, practical payoff of understanding this section rather than just trusting "sort() works."

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] Recognize mergesort's defining tradeoff: guaranteed N log N time, at the cost of O(N) extra space.
- [ ] Remember mergesort is naturally stable — relevant whenever multi-key sort order matters.
- [ ] Use bottom-up mergesort (or its "natural" variant) as the standard approach for sorting linked lists.
- [ ] Internalize the general lesson that a proven lower bound (like Proposition I) tells you when to stop looking for a faster algorithm within a given model of computation.

## Questions / things to decide for your own vault
- Do you want a dedicated note collecting the book's complexity-theory results (Props I, J, and later string-sorting lower bounds) as they accumulate across chapters?

## Practice
- Exercises: [[Chapter 2.2 - Exercises]] · Answers: [[Chapter 2.2 - Exercises - Answers]]
- Quiz: [[Chapter 2.2 - Quiz]] · Answers: [[Chapter 2.2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2.2 - First-Principles Assignments]] · Answers: [[Chapter 2.2 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch2-2` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external sources were required beyond the book's own text and verified runnable code.

## Footnotes
No numbered endnotes in the book's back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- Proposition I (the N log N lower bound) is one of the most important ideas in the entire book — it's a rare case of *proving* a problem's floor, not just measuring one algorithm's ceiling.
- The top-down/bottom-up duality is a generally reusable lens: for any recursive divide-and-conquer algorithm, ask whether an iterative "build up from the smallest pieces" version exists and what it buys you (often: easier adaptation to non-array data structures like linked lists).
- Mergesort's stability (not heavily emphasized in the book's own text here, but implied by its mechanics) is the single most practically relevant property for real-world multi-key sorting.

## Related
- Previous: [[Chapter 2.1 - Elementary Sorts]]
- Next: [[Chapter 2.3 - Quicksort]]
- MOC: [[Algorithms, 4th Edition - MOC]]
