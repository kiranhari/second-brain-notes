---
title: "Chapter 6.3 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 6.3 — Quiz
Unit note: [[Chapter 6.3 - Suffix Arrays]] · Answers: [[Chapter 6.3 - Quiz - Answers]]

## Medium

**M1.** What does a suffix array fundamentally store, for a string of length N?
A. All N² substrings of the string
B. The starting index of each of the string's N suffixes, in sorted order
C. A hash of every substring
D. A binary search tree over the string's characters

**M2.** What does `lcp(i)` return in the book's `SuffixArray` API?
A. The index of the i-th suffix in the original string
B. The length of the longest common prefix shared by suffixes at sorted positions i and i-1
C. The total number of suffixes
D. The lexicographic rank of a given string

**M3.** Why does sorting all suffixes of a string group its repeated substrings together?
A. It doesn't; grouping happens only after a separate hashing pass
B. Any repeated substring is a shared prefix of two or more suffixes, and sorting places suffixes sharing a prefix adjacent to each other
C. Sorting randomizes suffix order, which is unrelated to repetition
D. Repeated substrings are always suffixes themselves, never internal substrings

## Hard

**H1.** In the worked example, why did using literal newlines between the book's five displayed lines of `tinyTale.txt` produce a different (shorter) longest repeated substring than the book's documented answer?
A. Newlines are stripped automatically by `StdIn.readAll()`, so this should have made no difference, and the difference indicates a bug in `SuffixArray.java`
B. The book's "five lines" are just terminal word-wrap of one continuous line with no embedded newlines; inserting a newline where the real file has a space makes two previously-identical-looking occurrences diverge one character earlier
C. The book's own example is simply wrong and was never actually tested by its authors
D. `LRS.java` only searches within a single line and ignores characters after the first newline

**H2.** What is `rank(key)` used for in the book's `SuffixArray` API?
A. Returning the number of suffixes equal to `key`
B. Returning the number of suffixes strictly less than `key` (i.e., where `key` would be inserted in sorted order) via binary search
C. Sorting the suffix array from scratch
D. Computing the longest common prefix between two arbitrary suffixes

**H3.** Why is the elementary `SuffixArray`'s approach to constructing suffixes (taking a `substring()` from a fixed starting index to the end) considered acceptable in Java but potentially costly in other languages?
A. Java doesn't actually support `substring()`, making the question moot
B. Java's specific string representation makes a suffix substring an O(1)-space operation (a view, not a copy); languages that copy on substring would turn total space from O(N) to O(N²)
C. All languages handle substrings identically, so there is no real difference
D. Because Java arrays are sorted automatically on creation

## Very Hard

**V1.** `KWIC`'s query-lookup step uses `rank(query)` and then checks `startsWith` against subsequent suffixes rather than a single direct comparison. Why is a single direct comparison not sufficient?
A. A direct comparison would always be false since `query` isn't itself a suffix
B. `rank(query)` only finds the *insertion point* for an exact match on `query` as a whole suffix; because the query is typically shorter than any actual suffix, there may be a contiguous *range* of suffixes beginning with it, not just one, and the range must be scanned forward (checking `startsWith`) until it ends
C. `startsWith` is only needed for case-insensitive matching
D. Binary search cannot be used for substring queries under any circumstances

**V2.** Why does the vault's elementary `SuffixArray` implementation use `Arrays.sort()` on an array of actual `String` substring objects rather than, say, sorting an array of integer starting indices with a custom comparator?
A. Sorting substring objects directly is always asymptotically faster
B. Because `Arrays.sort()` cannot accept a custom comparator in Java
C. It is a deliberate simplification matching the book's own elementary (non-performance-tuned) presentation — relying on Java's substring-as-view property to make this reasonably efficient, at the cost of being less memory-disciplined than an index-based approach that never materializes full substring objects
D. Integer indices cannot be compared lexicographically in Java under any circumstances
