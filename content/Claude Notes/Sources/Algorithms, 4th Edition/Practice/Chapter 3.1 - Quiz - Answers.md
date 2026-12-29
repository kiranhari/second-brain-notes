---
title: "Chapter 3.1 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 3.1 — Quiz — Answers
Questions: [[Chapter 3.1 - Quiz]]

**M1. B.** `rank()` returns the count of keys strictly less than the given key — whether or not the key itself is present — which is exactly what makes it useful for both lookup (compare `keys[rank(key)]`) and insertion (that index is where the key belongs). (A) describes a different method (`get`-like lookup); (C)/(D) don't match the book's definition.

**M2. B.** The default implementation of `delete()` across the chapter's basic API is `put(key, null)` — lazy deletion. (A) describes *eager* deletion, which specific implementations may override the default with, but it is not the universal default. (C)/(D) are not the book's convention.

**M3. B.** The associative-array convention means only one value is stored per key; a later `put()` with an existing key replaces the previous value, exactly like reassigning `array[index] = newValue`. (A), (C), (D) all contradict the explicitly stated "no duplicate keys" rule.

**H1. B.** Binary search's efficiency depends on jumping directly to an arbitrary index (the "middle") in `O(1)`, which arrays support via pointer arithmetic but singly linked lists do not — reaching any specific position in a linked list requires walking that many links from the head, which is `O(N)`, erasing any benefit of halving the search range. (A) and (C) are false claims about linked lists; (D) is an invented, irrelevant constraint.

**H2. B.** Proposition B and its extension specifically establish `O(log N)` for `get()`, `contains()` (which calls `get()`), `floor()`/`ceiling()` (each a single `rank()` call), and the two-argument `size()` (two `rank()` calls) — but explicitly *not* for `put()` or `delete()`, which require `O(N)` array shifting. (A) undersells the guarantee's scope; (C) and (D) incorrectly include the shifting-dependent operations.

**H3. B.** This is a direct quote from the Q&A: declaring `Key` to be an `Object` so that `equals()`/`compareTo()` can be invoked on it means a `null` key would immediately throw a `NullPointerException` on first use — ruling it out by convention avoids every implementation needing defensive null-checks. (A), (C), (D) are fabricated or irrelevant justifications not given by the book.

**V1. B.** Even though `get()` is fast (`O(log N)`), each of the `10⁶` `put()` operations can require shifting up to `O(N)` array elements (up to ~10⁶ shifts each, worst case, as the table grows), so the *insertion* cost alone can reach `O(N²)` ≈ 10¹² array accesses total — this dominates overwhelmingly regardless of how cheap the `10⁶` lookups are, which is exactly the motivating failure case the book uses `FrequencyCounter`/Leipzig to demonstrate. (A) and (C) wrongly extend `get()`'s guarantee to `put()`; (D) is false, since `BinarySearchST`'s search is still much faster than sequential search even though its insert cost is comparably bad.

**V2. B.** By the book's explicit convention, `get()` returning `null` is indistinguishable from "key absent," and `contains()` is literally defined as `get(key) != null` — so after a lazy delete via `put(key, null)`, `get(key)` returns `null` and `contains(key)` correctly reports `false`, even though some lazy-deletion implementations might still have an internal node or slot lingering until actual cleanup happens later. (A) describes exactly the internal state that the convention is designed to hide from the client; (C) and (D) are inconsistent with the stated null-value convention.
