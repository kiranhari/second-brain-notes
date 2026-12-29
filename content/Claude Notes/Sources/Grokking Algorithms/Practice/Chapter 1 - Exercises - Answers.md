---
title: "Chapter 1 - Exercises - Answers"
tags: [book-notes, algorithms, practice, trial-unit]
---

# Chapter 1 — Exercises — Answers

Full worked answers for [[Chapter 1 - Exercises]].

### 1. Binary search vs. hash set for repeated exact-ID lookups
This is exactly the membership-query case the chapter's "real-world implementation guide" flags: you need a **pure membership check** ("does this exact ID exist?"), not an order-based query (you're not asking for a range or a rank). A Python `set`/`dict` gives O(1) average-case lookups and is both simpler to write and typically faster than a hand-rolled binary search for this specific need. Binary search (O(log n)) would still work correctly and isn't *wrong*, but it's the wrong tool here — it earns its keep specifically when you need ordering information a hash structure throws away (e.g., "give me the 50 IDs just below this one," or "how many IDs are less than X"). What would change the answer: if the real requirement turned out to be range queries ("all IDs between X and Y") or rank queries, binary search (or a sorted structure with `bisect`) would become the right choice instead.

### 2. Trace of `binary_search([2, 4, 6, 8, 10, 12, 14], 10)`
List (0-indexed): `[2, 4, 6, 8, 10, 12, 14]`, length 7.
- Iteration 1: `low=0, high=6` → `mid = (0+6)//2 = 3` → `guess = arr[3] = 8`. `8 < 10` → too low → `low = mid+1 = 4`.
- Iteration 2: `low=4, high=6` → `mid = (4+6)//2 = 5` → `guess = arr[5] = 12`. `12 > 10` → too high → `high = mid-1 = 4`.
- Iteration 3: `low=4, high=4` → `mid = (4+4)//2 = 4` → `guess = arr[4] = 10`. `10 == 10` → **return 4**.

Result: `4` (the correct index of value `10`), reached in 3 iterations — consistent with log₂(7) ≈ 2.8, rounded up to 3.

### 3. Is the colleague's O(n) conclusion sound?
Not reliably — this is the exact trap the Bob/NASA story warns against: a **single pair of data points** (1,000 rows → 2ms, 10,000 rows → 4ms, i.e., 10× the data for only 2× the time) is actually much slower growth than O(n) would predict (O(n) would predict roughly 10× the time, i.e., ~20 ms, not 4 ms) — this ratio looks closer to O(log n) than O(n)! Before agreeing with *any* Big O claim from two benchmark points, you'd want to: (a) test at least 3–4 widely spaced sizes (e.g., 1K, 10K, 100K, 1M) to see the actual growth curve, not just two points which can't distinguish between many different growth classes; (b) check whether the underlying data structure/algorithm is actually sorted + binary-searched, hash-indexed, or linearly scanned, since that tells you what class to *expect* rather than reverse-engineering it from noisy timings; (c) make sure other variables (caching, JIT warmup, disk I/O) aren't contaminating the measurement.

### 4. A different problem using the same halving idea
Example: **guessing which of a sorted set of weighted boxes is defective (too light/heavy) using a balance scale**, where you split the remaining candidates into two groups, weigh them against each other, and discard the half that balances correctly (you know the defective one is in the unbalanced half). Just like binary search, each weighing eliminates half the remaining candidates, giving O(log n) weighings to find one defective item among n. (Any "repeatedly halve the remaining candidate set based on one bit of comparison information" process qualifies — this is the general template the chapter's first-principles breakdown describes.)

### 5. Sort-then-binary-search vs. one linear scan, for exactly one search
For a single one-off search of an unsorted 1-million-item list: sorting first costs O(n log n) (roughly 1,000,000 × 20 ≈ 20,000,000 "operations" using log₂(1,000,000) ≈ 20), then binary search costs O(log n) (~20 operations) — total ≈ 20,000,020 operations. A single linear scan costs O(n) in the worst case — up to 1,000,000 operations. **The linear scan wins decisively** for a one-off search; sorting's O(n log n) up-front cost dominates and is never recouped since there's no second lookup to amortize it across. This is exactly the boundary condition flagged in the note's first-principles breakdown: binary search's advantage only materializes when the sorted structure is reused across **many** lookups.

### 6. An O(n²) approach to drawing the same 16-box grid
Example: for each of the 16 boxes, re-draw (or re-trace) *every previously drawn box* before adding the new one — e.g., imagine redrawing the entire grid-so-far from scratch each time you add one more box, rather than just adding the new box once. Drawing box *k* costs *k* operations (redrawing all prior boxes plus the new one), so total operations are 1 + 2 + 3 + ... + 16 = 16×17/2 = 136, which is O(n²) in the number of boxes n — far more wasteful than either the O(n) (draw once, 16 operations) or O(log n) (paper-folding, 4 operations) approaches, illustrating concretely how a "naive but technically correct" approach can land in a much worse Big O class purely by repeating work unnecessarily.
