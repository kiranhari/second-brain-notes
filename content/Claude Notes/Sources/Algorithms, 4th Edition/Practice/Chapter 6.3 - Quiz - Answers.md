---
title: "Chapter 6.3 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 6.3 — Quiz — Answers
Questions: [[Chapter 6.3 - Quiz]]

## Medium
**M1. B.** A suffix array is simply the sequence `0, 1, ..., N-1` reordered so that the suffix starting at each index comes out in sorted (lexicographic) order. (A) wildly overcounts (there are O(N²) substrings, not N); (C)/(D) describe unrelated structures.

**M2. B.** `lcp(i)` measures how long a shared prefix is between adjacent sorted suffixes — the direct tool for finding repeats, since any repeat shows up as a long `lcp` somewhere in the sorted order. (A) describes `index(i)`. (C)/(D) are unrelated.

**M3. B.** Every repeated substring is, by definition, a shared prefix of (at least) two suffixes; sorting always places suffixes with a shared prefix next to each other. (A) is false — this is exactly what the sort accomplishes directly, no separate hashing pass needed. (C)/(D) misstate the mechanism.

## Hard
**H1. B.** The book's displayed "five lines" of `tinyTale.txt` are an artifact of the terminal wrapping one continuous line of text for display — the real file contains no newline characters there. Treating them as five real newline-separated lines inserts an extra character exactly where two otherwise-matching occurrences would continue identically, making them diverge sooner and shortening the measured longest repeat. (A) is wrong — `StdIn.readAll()` does not strip newlines, and the difference was a data-transcription issue, not a code bug. (C) is wrong — the book's answer is correct for the real file. (D) misdescribes how `LRS.java` works (it operates over the whole input).

**H2. B.** `rank(key)` performs binary search over the sorted suffix array and returns the count of suffixes strictly less than `key` — equivalently, the index where `key` would be inserted to keep the order sorted. (A) describes something closer to counting exact duplicates, which isn't what `rank` does here. (C)/(D) describe unrelated operations.

**H3. B.** Java's `substring()` on an immutable `String` can share the underlying character array as an O(1)-space view rather than copying, which is exactly why this "elementary" approach avoids the O(N²) space blow-up the book warns about. Porting the same literal approach to a language that copies on substring would reintroduce that blow-up. (A) is false. (C)/(D) are nonsensical distractors.

## Very Hard
**V1. B.** `rank(query)` locates where `query`, treated as a would-be suffix, would sort — but the query is normally shorter than the actual suffixes around it, so there can be a whole contiguous block of real suffixes that all begin with `query` as a prefix without being equal to it. `KWIC` has to walk forward from that insertion point, checking `startsWith` on each subsequent suffix, until it finds one that no longer starts with the query, to capture that entire block. (A) is wrong — many suffixes legitimately start with a shorter query. (C)/(D) misstate the actual reason.

**V2. C.** This is explicitly flagged in this unit's note as a deliberate simplification consistent with how the book itself presents this "elementary" implementation — it leans on Java's substring-as-view property for acceptable efficiency, while a more memory-disciplined version would sort integer starting indices with a comparator that compares characters lazily, never materializing a full substring object. (A) is false in general (an index-based approach is typically more memory-efficient, not less). (B) is false — Java's `Arrays.sort` fully supports custom comparators (e.g., via `Comparator<Integer>`). (D) is false — integers representing indices can be used with any comparator logic, including one that performs lexicographic comparison of the strings they point into.
