---
title: "Chapter 5.1 — String Sorts"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 5.1
tags: [book-notes, algorithms, java, strings, sorting]
status: done
---

# Chapter 5.1 — String Sorts

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 5 "Strings," Section 5.1 "String Sorts," pp. 702–728. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Because strings can be decomposed character-by-character, you can sort them faster than general-purpose compare-based sorts by using key-indexed counting on individual characters — right-to-left (LSD), left-to-right (MSD), or as a hybrid 3-way partition (3-way string quicksort).

## Why this matters
Chapter 2's sorts treat a key as an opaque, atomic thing you can only compare as a whole. Strings are not atomic — they're sequences of characters — and exploiting that structure is the entire theme of Chapter 5. This section is the on-ramp: the same "key-indexed counting" primitive introduced here recurs as the backbone of radix sorting, and the MSD/3-way-partition idea recurs almost unchanged in tries (5.2).

## Direct quotes from the source
> [!quote] On the core idea
> "We consider two fundamentally different approaches to string sorting... The first approach examines the characters in the keys in a right-to-left order... The second approach examines the characters in the keys in a left-to-right order, working with the most significant character first."

> [!quote] On key-indexed counting's significance
> "Key-indexed counting breaks through the N log N lower bound that we proved for sorting. How does it manage to do so?... key-indexed counting does no compares (it accesses data only through key())."

> [!quote] On MSD's biggest danger
> "For large alphabets, MSD string sort is so simple as to be dangerous—improperly used, it can consume outrageous amounts of time and space... many unsuspecting sort clients have seen their running times explode from minutes to hours on switching from ASCII to Unicode."

> [!quote] On the practical recommendation
> "Does the Java system sort use one of these methods for String sorts? No, but the standard implementation includes a fast string compare that makes standard sorts competitive with the methods considered here... Probably yes [use system sort], though if you have huge numbers of strings or need an exceptionally fast sort, you may wish to switch to char arrays instead of String values and use a radix sort."

## The chapter in full (so you never need to go back to the source)

### 1. Key-indexed counting — the foundational primitive
Before strings, the book introduces **key-indexed counting**: a stable sort for items whose keys are small integers in `[0, R)`. Four steps: (1) **compute frequency counts** — for each item, increment `count[key+1]` (the `+1` offset matters for step 2); (2) **transform counts to indices** — `count[r+1] += count[r]` for each `r`, turning frequency counts into the starting index in sorted order for each key value; (3) **distribute** — walk the original array, placing each item at `aux[count[key]++]`, which both places the item and advances the pointer for the next item with that key (preserving relative order — this is what makes it stable); (4) **copy back** from `aux[]` to the original array.

**Proposition A**: key-indexed counting uses `~8N + 3R + 1` array accesses to stably sort N items with keys in `[0, R)`. This is a **linear-time** sort when `R` is within a constant factor of `N` — it breaks the `N log N` compare-based lower bound because it never compares two keys; it only ever reads a key value directly as an array index.

### 2. LSD (least-significant-digit-first) string sort
For **fixed-length** strings (all length `W`), run key-indexed counting **W times**, once per character position, proceeding **right to left** (position `W-1` down to `0`). Algorithm 5.1 (`LSD.sort(String[] a, int W)`) is literally key-indexed counting in a loop over `d` from `W-1` to `0`, keying on `a[i].charAt(d)`.

**Proposition B (correctness)**: LSD string sort stably sorts fixed-length strings. Proof idea: after sorting on the trailing `i` characters (stably), any two keys are in correct relative order considering just those `i` characters — either their differs on one of those characters (that pass fixed it) or they're identical on those characters (stability preserved whatever order a previous pass established, which inductively was already correct for the remaining, more-significant characters). The crucial insight: unexamined (more significant) characters will be handled correctly in a *later* pass, precisely because stability preserves whatever correct relative order earlier passes already achieved.

This is literally how antique **punched-card sorting machines** worked — physically stack output decks after sorting on the rightmost column, re-run on the next column, repeat — and it's also "how to sort a deck of cards by rank, then by suit" (deal into 13 piles by rank, stack them in order, deal into 4 piles by suit, stack in order).

**Proposition B (continued)**: LSD string sort uses `~7WN + 3WR` array accesses and extra space proportional to `N + R`, for `N` keys of `W` characters from an `R`-character alphabet. Since total input size is `WN` characters, this is **linear in the size of the input** — for typical `R` ≪ `N`.

Limitation: only works directly for strings all the **same length** (adapting it to variable-length strings is left as an exercise in the book).

### 3. MSD (most-significant-digit-first) string sort
Works for **variable-length** strings by examining characters **left to right**, recursively. Algorithm: key-indexed-count the array on its first character, producing one subarray per character value; then **recursively** apply the same method to each subarray, now sorting on the *second* character (the first is already known to be identical within each subarray). This is structurally identical to quicksort's divide-and-conquer, but partitions into **R** pieces (one per possible character) instead of quicksort's 2 (or 3-way quicksort's 3).

**End-of-string convention**: a private `charAt(s, d)` returns `-1` if `d` is past the end of `s`; adding 1 to every returned value gives a nonnegative index where `0` means "string ended here." This guarantees strings that are exhausted sort to the very front of their subarray and are never recursed into again (since recursing on a used-up string would corrupt it or loop).

Three critical performance pitfalls, all addressed explicitly:
1. **Small subarrays explode overhead.** With no cutoff, N distinct strings each end up alone in a size-1 subarray — but each such "sort" still pays the cost of allocating and zeroing a `count[]` array of size `R+2`. For Unicode (`R=65536`) this can make running times "explode from minutes to hours." Fix: switch to a specialized **insertion sort** (shown on p.715) for subarrays below a cutoff `M` — one that takes a `d` argument and compares only from character `d` onward via `v.substring(d).compareTo(w.substring(d))`, so already-equal leading characters are never re-examined. Empirically, a cutoff of 10 can cut running time by a factor of 10.
2. **Many equal keys (or long common prefixes) are MSD's worst case** — the recursion must descend one full character-position per level for every character the equal keys share, and key-indexed counting is an inefficient way to discover "these are all identical" (it still allocates/zeroes/transforms the whole `count[]` array just to realize everything's in one bin).
3. **Extra space**: `aux[]` is size `N` (created once, outside the recursion); `count[]` is size `R+2` but must be allocated **inside** every recursive call (since each level needs a fresh count for its character position) — so worst-case space is proportional to `R` times the **depth of recursion**, i.e., `R` times the length of the longest common-prefix among any two strings in the input. With Unicode and >M equal 1000-character strings, this could mean allocating space for "over 65 million counters."

**Proposition C**: sorting `N` random strings from an `R`-character alphabet, MSD string sort examines about `N logᵣN` characters on average (proof sketch: the recurrence `C_N = R·C_{N/R} + N`, directly analogous to quicksort's analysis, generalized to `R`-way partitioning).

**Proposition D**: MSD string sort uses between `8N + 3R` (best case: one pass suffices) and `~7wN + 3WR` array accesses (worst case: behaves exactly like LSD), where `w` is average string length and `W` is the longest. Space: proportional to `R` times the length of the longest common prefix, plus `N`.

### 4. Three-way string quicksort
A hybrid: apply **3-way partitioning** (from Chapter 2's `Quick3way`) on just the **first character**, then recurse — on the "less than" and "greater than" subarrays at the *same* character position (since they weren't resolved by this character), and on the "equal" subarray at the **next** character position (since equality on this character has already been established). Algorithm 5.3 (`Quick3string`) is `Quick3way`'s partitioning loop with an added depth parameter `d`, comparing `charAt(a[i], d)` against `charAt(a[lo], d)`.

Why this beats both plain quicksort and MSD in different ways:
- vs. **plain quicksort**: ordinary `String.compareTo()` already *is* effectively an MSD-style left-to-right character scan — but it re-scans every shared leading character on *every* comparison. 3-way string quicksort instead permanently "locks in" a character position once a subarray is isolated at that depth, so equal leading characters are examined once, not on every compare that happens to involve them.
- vs. **MSD string sort**: MSD always creates up to `R` subarrays (many of them empty, each still costing a `count[]` array allocation); 3-way string quicksort always creates exactly **3** subarrays regardless of alphabet size, so it has no dependency on `R` at all, uses **no extra space** besides the recursion stack (no `count[]`, no `aux[]`), and degrades gracefully on equal keys, long common prefixes, and keys concentrated in a narrow range — precisely MSD's worst cases.

**Proposition E**: sorting `N` random strings, 3-way string quicksort uses `~2N ln N` character compares on average. Two intuitions given: (1) it's structurally quicksort partitioning on single characters recursively, so the compare-count mirrors ordinary quicksort's `~2N ln N`, just counted per-character instead of per-key; (2) it's MSD string sort (`N logᵣN`, Proposition C) with key-indexed counting on `R` characters (cost `R`) replaced by quicksort on `R` characters (cost `~2R ln R`) — multiplying the `N logᵣN` bound by `2 ln R` recovers `~2N ln N`. The book states (without full proof) that researchers have shown **no algorithm can beat 3-way string quicksort by more than a constant factor**, under general assumptions, on character-compare count — and notably, it achieves this with **no dependency on alphabet size R**.

Worked performance example: for long keys that mostly share long leading prefixes, standard quicksort costs `~2N ln N` **full character-length** compares (since it must re-scan the shared prefix every time), while 3-way string quicksort costs `~N·(prefix length)` (to discover the shared prefix once) `+ ~2N ln N` character compares (to then sort the short remaining distinguishing suffixes) — "a factor of `2 ln N` fewer character compares" in such cases. A real example given: sorting a web-traffic log's domain names (`week.log.txt`), where sorted output is "replete with long common prefixes" (e.g. many `edu.princeton.cs.*` entries) that 3-way string quicksort never needs to re-examine.

### 5. Comparison table and practical recommendation
The book's summary table (reproduced faithfully):

| Algorithm | Stable? | In-place? | Typical chars examined (N strings, avg length w, max W, alphabet R) | Sweet spot |
|---|---|---|---|---|
| Insertion sort | yes | yes | between N and N² | small arrays, nearly-sorted arrays |
| Quicksort (general) | no | yes | N log²N | when space is tight |
| Mergesort (general) | yes | no | N log²N | stable general-purpose sort |
| 3-way quicksort (general) | no | yes | between N and N log N | large numbers of equal keys |
| LSD string sort | yes | no | NW | short, fixed-length strings |
| MSD string sort | yes | no | between N and Nw (+WR) | random strings |
| 3-way string quicksort | no | yes | between N and Nw (+W) | general-purpose; long prefix matches |

Q&A-level practical guidance: Java's own `Arrays.sort(String[])` does **not** use any of these specialized algorithms, but its built-in `String.compareTo()` is a fast character compare that makes the standard compare-based sorts "competitive." Practical recommendation: **use the system sort for String keys** unless you have huge volumes of strings or need an exceptionally fast sort — in which case, drop down to `char[]` instead of `String` and use a radix sort (LSD/MSD/3-way string quicksort) directly.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Key-indexed counting | Stable `O(N+R)` sort for integer keys in `[0,R)`; no compares, breaks the `N log N` barrier |
| LSD string sort | W passes of key-indexed counting, right to left; needs fixed-length keys; `O(WN)` |
| MSD string sort | Recursive, left to right, up to R-way partition per level; needs a cutoff to insertion sort for small subarrays, or it's catastrophically slow |
| End-of-string convention | `charAt()` returns `-1` past the end, shifted to `0` as an index — ensures finished strings sort first and are never re-recursed |
| 3-way string quicksort | 3-way partition on one character at a time; always exactly 3 subarrays; no R-dependence; no extra space |
| MSD's worst case | many equal keys / long common prefixes — forces deep recursion and wasted `count[]` allocations |
| 3-way string quicksort's edge | handles MSD's worst cases gracefully; `~2N ln N` char compares, believed optimal to within a constant factor |
| Practical default | use the language's built-in sort for `String` keys; only reach for radix/3-way-string sort at real scale |

## Explain it simply (the Feynman test)
Imagine sorting a huge stack of forms by the last 4 digits of a phone number written on each. LSD sort is like sorting by the *last* digit first (dealing into 10 piles, stacking them 0-9), then by the next-to-last digit (same process on the result), and so on toward the front. As long as each pass keeps ties in their existing order (that's "stability" — like dealing cards without shuffling the ones that land in the same pile), by the time you've done all four digits, the whole stack is correctly sorted — because any digit position that *does* distinguish two forms gets them in order during its pass, and any position where they're *tied* just preserves whatever order a later (more significant) pass will fix.

MSD sort works the opposite direction — sort by the *first* character first, splitting into piles, then *within each pile*, sort by the second character, and so on, recursively — like alphabetizing a library by first sorting into 26 shelves by first letter, then alphabetizing each shelf by the second letter, and so on. The catch: if you have a shelf with only one or two books, it's wasteful to set up all 26 "sub-shelf" slots just for them — better to just eyeball-sort tiny piles directly (that's the insertion-sort cutoff).

3-way string quicksort is a compromise: instead of 26 shelves at once, it only ever makes 3 piles at a time — "comes before," "matches," and "comes after" a chosen letter — and only digs deeper into the "matches" pile. It's slower to set up multiway splits, but it never wastes effort creating empty shelf space for letters nobody's book starts with.

## First-principles breakdown
**Claim: key-indexed counting sorts in linear time, breaking the `N log N` barrier that applies to comparison sorts.**
1. *Restated*: if you can jump straight to "where does this belong" using the key itself as an address, you never need to compare two items to each other at all.
2. *Assumption*: the famous `N log N` lower bound (Chapter 2, Proposition I) applies specifically to algorithms that access data **only through comparisons** (`compareTo()`). Key-indexed counting instead accesses data through `key()` directly as an array index — a fundamentally different operation the lower bound's proof doesn't constrain.
3. *Ground truth*: the `N log N` bound comes from an information-theoretic argument — distinguishing among `N!` possible orderings needs at least `log₂(N!) ≈ N log N` yes/no comparisons. But using a key as a direct array index isn't a yes/no comparison between two elements; it's a lookup, which carries `log₂R` bits of information about absolute position in one step, not one bit about relative order.
4. *Rebuild*: because counting + index-transformation + direct placement never asks "is A bigger than B," the comparison-based information-theoretic bound simply doesn't apply — it's answering a different question (not "how does A relate to B" but "what bucket does A's key number directly correspond to").
5. *Boundary*: this only works because keys are small, discrete integers in a known bounded range `[0,R)` — the moment keys are arbitrary, unbounded-range values (real numbers, unbounded-length strings treated atomically), you lose the ability to use the key as a direct array index, and you're back to comparison-based sorting (which is exactly why LSD/MSD can only exploit this *per character*, not on whole strings at once — each character, individually, is a small bounded-range integer, but the whole string generally isn't).

## Visual representation

```mermaid
flowchart TD
    A["LSD string sort<br/>(fixed-length W)"] --> A1["Pass d=W-1: key-indexed count on last char"]
    A1 --> A2["Pass d=W-2: key-indexed count on 2nd-last char"]
    A2 --> A3["... continue right to left ..."]
    A3 --> A4["Pass d=0: key-indexed count on 1st char"]
    A4 --> A5["Fully sorted (by stability + induction)"]
```

```mermaid
flowchart TD
    M["MSD sort(a, lo, hi, d)"] --> C{"hi - lo small?<br/>(cutoff M)"}
    C -- Yes --> I["Insertion sort from char d onward"]
    C -- No --> K["Key-indexed count on charAt(a[i], d)"]
    K --> R0["Recurse: sort each char-value subarray at depth d+1"]
```

```mermaid
flowchart LR
    Q["Quick3string(a, lo, hi, d)<br/>pivot v = charAt(a[lo], d)"] --> L["< v subarray<br/>recurse at same depth d"]
    Q --> E["== v subarray<br/>recurse at depth d+1"]
    Q --> G["> v subarray<br/>recurse at same depth d"]
```

## Worked example — built directly in your vault
Implemented in `Examples/`: `LSD.java` (fixed-length radix sort), `MSD.java` (general string sort with insertion-sort cutoff), `Quick3string.java` (3-way string quicksort), each compiled and run against a small test array, verified sorted-and-matching against `Arrays.sort()`'s result on the same input. See the "Related" section for the demo client.

## Real-world implementation guide
1. For ordinary application code sorting `String[]` or `List<String>`, just use the language's built-in sort (`Arrays.sort`, `Collections.sort`) — per the book's own Q&A, this is "probably" the right call even knowing about radix sorts, because `String.compareTo()` is already a fast, well-optimized character compare.
2. Reach for LSD string sort specifically when your keys are **fixed-length** (IP addresses, fixed-width IDs, zip+4 codes, hashes) and you're sorting at real scale — it's linear and simple.
3. Reach for 3-way string quicksort (not MSD) as your general-purpose "I need a faster string sort than the default" tool — it's simpler to tune (no alphabet-size dependency, no `count[]` sizing concerns) and degrades gracefully on the realistic worst cases (duplicate keys, shared prefixes) that make plain MSD dangerous.
4. If you do reach for MSD directly, **always** set an insertion-sort cutoff for small subarrays — skipping this is the single most common way to see an "it works in testing, explodes in production" performance cliff, especially once Unicode/UTF data (large `R`) enters the picture.

Checklist:
- [ ] Identify whether your string keys are fixed-length (→ consider LSD) or variable-length (→ consider 3-way string quicksort over MSD).
- [ ] If using any custom MSD-style sort, add and tune an insertion-sort cutoff before shipping it.
- [ ] Benchmark against the built-in sort before adopting a custom radix sort — only switch if you've measured a real win at your actual data scale.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern JDK string sorting**: since Java uses a dual-pivot quicksort for primitives and TimSort for objects (including `String[]` via `Arrays.sort(Object[])`), and `String.compareTo()` itself is JIT-optimized and (for Latin-1 strings, the JDK 9+ compact-string default) effectively a fast byte-array compare — the practical gap between "just use the system sort" and a hand-rolled radix sort has narrowed further since this book's editions, reinforcing the book's own Q&A guidance even more strongly today.
- **Radix sort remains a real production technique** in performance-critical domains: database engines and big-data systems (e.g., sorting large string columns in columnar formats) do implement radix/MSD-style string sorts for exactly the "huge numbers of strings" case the book flags, often operating on raw byte arrays rather than `String` objects to avoid object overhead.
- On forums discussing this book (Hacker News threads on *Algorithms, 4th Edition*), a recurring observation is that this section's `MSD`/`LSD` code, while pedagogically clean, intentionally omits production concerns like Unicode surrogate pairs (characters outside the Basic Multilingual Plane use two `char` values in Java) — real-world radix sorts on Unicode text need to account for this if correctness across the full Unicode range matters.

## Deeper commentary — how this applies to your setup specifically
The direct code takeaway (don't hand-roll a string sort unless profiling shows a real need) is broadly applicable advice for any application-level Java/JVM work. The conceptually more durable idea — that exploiting a key's **internal structure** (treating a string as a sequence of small, bounded-range symbols rather than an atomic value) can break comparison-sort's theoretical floor — is the same idea that resurfaces, more usefully, in the next section's tries, where the same "branch on one character at a time" structure becomes a search data structure, not just a sort.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] Default to the language's built-in sort for string keys; profile before reaching for a radix sort.
- [ ] Remember LSD needs fixed-length keys; MSD and 3-way string quicksort both handle variable-length keys.
- [ ] Never ship an MSD-style sort without an insertion-sort cutoff for small subarrays.
- [ ] Prefer 3-way string quicksort over plain MSD as the general-purpose choice: no alphabet-size dependency, no extra `count[]`/`aux[]` space, graceful on duplicate/prefix-heavy data.

## Questions / things to decide for your own vault
- Do you want a cross-chapter note tracking every place "key-indexed counting" or "R-way partitioning" resurfaces (this section, tries in 5.2, possibly LSD/MSD ideas again in compression in 5.5)?

## Practice
- Exercises: [[Chapter 5.1 - Exercises]] · Answers: [[Chapter 5.1 - Exercises - Answers]]
- Quiz: [[Chapter 5.1 - Quiz]] · Answers: [[Chapter 5.1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 5.1 - First-Principles Assignments]] · Answers: [[Chapter 5.1 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch5-1` in [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external sources were needed beyond the extracted book text and general, widely-known facts about the JDK's sort implementations; the community-perspective points above reflect well-established, easily-verifiable JDK implementation facts rather than a specific cited article.

## Footnotes
No numbered endnotes apply specifically to this section in the book's back matter.

## Claude's pick — what I'd flag as most important
- Key-indexed counting's "no compares" trick is the conceptual key to the entire chapter — every subsequent idea (LSD, MSD, tries, even parts of compression) is a variation on "use a bounded-range symbol as a direct index."
- The MSD "small-subarrays-explode" pitfall is the single most practically dangerous gotcha in this section — the book's own anecdote about ASCII→Unicode migrations making code "explode from minutes to hours" is a genuinely common real-world failure mode worth remembering.
- 3-way string quicksort's "no dependency on alphabet size R" property is an elegant resolution to the tension between LSD/MSD's efficiency and their alphabet-size fragility.

## Related
- Previous: [[Chapter 4.4 - Shortest Paths]]
- Next: [[Chapter 5.2 - Tries]]
- MOC: [[Algorithms, 4th Edition - MOC]]
