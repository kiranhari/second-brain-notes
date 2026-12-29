---
title: "Chapter 2.5 — Exercises — Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 2.5 — Exercises — Answers

1. Consider two items with equal keys, A (originally at index 0) and A' (originally at index 4), in an array where selection sort repeatedly finds the minimum and swaps it into place. If A' happens to be found as "the minimum" on some pass before A is reached (e.g., because the scan finds the leftmost occurrence of the minimum value, but a prior swap moved A out of its original relative position), the swap-based relocation can place A' before A in the final array even though A appeared first originally — selection sort's unconditional swap of the found minimum into the current position, rather than a shift, is what breaks relative order between equal keys.
2. ```java
   public static String[] dedup(String[] a) {
       String[] b = a.clone();
       Quick.sort(b);
       int n = 0;
       for (int i = 0; i < b.length; i++) {
           if (i == 0 || !b[i].equals(b[i-1])) b[n++] = b[i];
       }
       return java.util.Arrays.copyOf(b, n);
   }
   ```
3. `Comparable` defines exactly one fixed "natural order" for a type, via its own `compareTo()` method — the type itself decides how it compares to others of its kind. `Comparator` is a separate object with a `compare(v, w)` method, decoupled from the type being compared, letting client code define as many alternate orderings as needed (e.g., sort `Transaction` objects by name, by date, or by amount) without modifying the `Transaction` class itself, or even for types with no natural order at all.
4. Proposition U's formula `~2N + 2k ln(N/k) + 2(N−k) ln(N/(N−k))` with `k = 0` (finding the smallest item) reduces (taking the limit as k→0, where the `k ln(N/k)` term vanishes) to approximately `~2N` compares on average — essentially the same order as a single linear scan, since finding an extreme value doesn't require the more expensive "balanced partition" work needed for a middle value like the median.
5. All three algorithms produce the identity permutation `0 1 2 3 4 5 6` when every key is equal, in the specific sense that no algorithm has any reason to move an item whose key compares equal to its neighbor — EXCEPT insertion sort, which also never swaps equal keys (its inner loop condition is a strict `<`, so it stops immediately on equal keys), confirming it is stable; selection sort, however, can still produce non-identity permutations even on equal keys, because it unconditionally swaps the position of "the minimum" (ambiguous among ties) into the current index regardless of whether an actual value change occurred, confirming instability even when all keys are literally equal. Heapsort likewise is not guaranteed to preserve original order among equal keys, since its sink/swim operations are driven purely by `<`/`>` comparisons without any tie-breaking by original position.
6. Per the summary table, quicksort needs only `O(lg N)` extra space and is empirically the fastest (Property T) — ideal for primitive types where there's no stability concern at all (raw numbers have no "identity" beyond their value, so there's nothing for instability to visibly scramble) and memory efficiency matters most. Mergesort needs `O(N)` extra space but is stable — appropriate for reference types, where sorted objects often carry other meaningful state, and client code may depend on equal-key objects retaining their relative order (e.g., the timestamp/location example in this chapter).
