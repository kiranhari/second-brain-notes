---
title: "Chapter 3.1 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 3.1 — Exercises — Answers
Questions: [[Chapter 3.1 - Exercises]]

1. **SequentialSearchST trace.** Each new distinct key requires a full miss-search through everything inserted so far (no shortcuts in an unordered list), then a prepend. Distinct keys in order of first occurrence: E,A,S,Y,Q,U,T,I,O,N (10 distinct; second E and S are repeats, cheap hits). Approximate compares: 1(E)+2(A)+3(S)+4(Y)+5(Q)+6(hit on E, 1 compare since E is now at front after... actually no, prepend doesn't move existing nodes, only new ones are added to front, so E's position depends on insertion order) — the key teaching point is simply that the total is on the order of N²/2 for N≈11 insertions, i.e., roughly 50-60 compares, matching Proposition A's ~N²/2 prediction for building a table from scratch.
2. **BinarySearchST trace.** Each insertion now costs only `O(log k)` compares for the current table size `k` (to find the sorted insertion point via `rank()`), though it still costs `O(k)` *array accesses* to shift elements. Total compares across 11 insertions sums roughly to Σ log(k) for k=1..11 ≈ 1+1+2+2+2+3+3+3+3+3+3 ≈ 26 compares — far fewer than sequential search's ~55-60, because binary search's `rank()` avoids ever scanning the whole table just to find where a key belongs.
3. **Proof sketch for `rank()`.** `lo` starts at 0 and `hi` at `N-1`. Loop invariant: all keys in `keys[0..lo-1]` are strictly less than the search key, and all keys in `keys[hi+1..N-1]` are greater than or equal to it (vacuously true at start). Each iteration either returns immediately (found exact match) or shrinks the range while preserving the invariant (`hi = mid-1` when `key < keys[mid]` keeps everything from `mid` onward as "not smaller"; `lo = mid+1` when `key > keys[mid]` keeps everything up to `mid` as "smaller"). `lo` never decreases, and the loop terminates once `lo > hi`, at which point the invariant guarantees `lo` equals exactly the count of keys strictly smaller than the search key.
4. **10³ puts, 10⁶ gets.** `BinarySearchST`. Searches dominate by 1000:1, and binary search gives `O(log N)` per search vs. sequential's `O(N)`; the relatively small number of inserts (and correspondingly cheaper total shifting cost, since `N` stays small at only 1000) makes the insert penalty easily worth paying for such a lopsided search-heavy workload.
5. **10⁶ puts, 10³ gets.** `SequentialSearchST`. Here, inserts dominate overwhelmingly. `BinarySearchST`'s `O(N)`-per-insert shifting cost at `N` up to 10⁶ would be catastrophic (~10¹² total array accesses); `SequentialSearchST`'s `O(1)` prepend-based insert avoids this entirely, and since only 10³ lookups are needed, even `O(N)` sequential search for each of those is comparatively cheap.
6. **Eager `delete()` for `BinarySearchST`:**
   ```java
   public void delete(Key key) {
       if (isEmpty()) return;
       int i = rank(key);
       if (i == N || keys[i].compareTo(key) != 0) return; // not found
       for (int j = i; j < N - 1; j++) {
           keys[j] = keys[j+1];
           vals[j] = vals[j+1];
       }
       N--;
       keys[N] = null; // avoid loitering
       vals[N] = null;
   }
   ```
   This finds the key's rank, shifts every later entry left by one to close the gap (the mirror image of `put()`'s right-shift), and decrements `N`, nulling out the now-unused last slot so the garbage collector can reclaim the old key/value objects.
