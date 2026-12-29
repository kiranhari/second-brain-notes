---
title: "Chapter 6.3 — Suffix Arrays"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 6.3
tags: [book-notes, algorithms, context, strings]
status: done
---

# Chapter 6.3 — Suffix Arrays

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 6 "Context," "Suffix arrays," pp. 875–885. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Sorting all of a string's suffixes turns two seemingly hard problems — finding the longest repeated substring, and indexing a text for arbitrary substring search — into simple linear scans and binary searches over the sorted suffix array, because every substring of a string is, by definition, a prefix of one of its suffixes.

## Why this matters
This is the book's payoff section for everything learned about strings (Chapter 5) and binary search (Chapter 1, 3): it shows how a clever reframing of a problem ("sort the suffixes") turns an apparently quadratic-or-worse task into something close to linear, and how the resulting data structure underlies real systems from search engines to genomics to the Burrows-Wheeler transform used in compression.

## Direct quotes from the source
> [!quote] On the central problem
> "What is the longest substring that appears at least twice in a given string? For example, the longest repeated substring in the string 'to be or not to be' is the string 'to be'."

> [!quote] On why brute force fails
> "Using this solution for a genomic sequence with millions of characters would require trillions of lcp() calls, which is infeasible."

> [!quote] On the key insight behind the suffix-sort solution
> "The key to the algorithm is that every substring appears somewhere as a prefix of one of the suffixes in the array. After sorting, the longest repeated substrings will appear in adjacent positions in the array."

> [!quote] On why the implementation is efficient despite looking quadratic
> "This point is a bit counterintuitive because the total number of characters in the suffixes is ~N²/2, a quadratic function of the size of the string... when we exchange two strings, we are exchanging only references, not the whole string."

## The chapter in full (so you never need to go back to the source)

### 1. The problem: longest repeated substring (LRS)
Given a string, find the longest substring that appears at least twice. Applications: data compression, cryptography, music analysis, code refactoring (finding duplicated code blocks), and computational biology (finding repeated genomic fragments). **Brute force**: for every pair of starting positions `i, j`, compute their longest common prefix (`lcp(s, t)`, itself an `O(min(|s|,|t|))` scan). Since there are `~N²/2` pairs, this is infeasible for long strings (millions of characters → trillions of `lcp()` calls).

### 2. The suffix-sort insight
Build an array of all `N` suffixes of the string (`suffixes[i]` = the substring starting at position `i` running to the end), then **sort** this array. The crucial fact: every substring of the original string is a prefix of *some* suffix — so after sorting, any two substrings that are repeats of each other will have their suffixes land **adjacent** in the sorted order (since sorting groups strings with shared prefixes together). A single linear pass through the sorted suffixes, computing the longest common prefix between each adjacent pair, finds the overall longest repeated substring — turning an `O(N²)` all-pairs comparison into (effectively) an `O(N)` comparison, modulo the cost of the sort itself.

### 3. Indexing a string for substring search
A second, related application: given a text, support fast queries of the form "find all occurrences of this substring." The naive ideal — an index entry for every possible substring — is infeasible (`N(N-1)/2` substrings for an N-character text). The suffix-array approach instead treats each of the N suffixes as a "key," sorts them, and **binary searches** for the query string as a prefix among the sorted suffixes — directly analogous to Chapter 1/3's binary search, just with "is `key` a prefix of `suffixes[mid]`" as the comparison. Every occurrence of the query string in the text corresponds to a suffix that *starts with* the query string, and because of sorting, all such suffixes land in one contiguous block of the sorted array (found via `rank()`).

### 4. The SuffixArray API
```
SuffixArray(String text)      build suffix array for text
int length()                  length of text
String select(int i)          the suffix of rank i (i between 0 and N-1)
int index(int i)               starting index in the original text of select(i)
int lcp(int i)                 length of longest common prefix of select(i) and select(i-1)
int rank(String key)           number of suffixes strictly less than key
```
`select(rank(key))` gives the first suffix (in sorted order) that could have `key` as a prefix; any further occurrences follow immediately after it in the sorted array.

### 5. Two client programs
- **`LRS`** (longest repeated substring): reads all of standard input, builds a `SuffixArray`, then scans `i` from 1 to N-1 tracking the maximum `lcp(i)`, printing the corresponding substring. On the book's `tinyTale.txt` (five lines of *A Tale of Two Cities*-style text), this correctly finds `"st of times it was the"`.
- **`KWIC`** (Keyword-In-Context — a term dating to the 1960s): builds a `SuffixArray` for a named text file, then for each query word on standard input, uses `rank(q)` to find the first suffix starting with `q`, and walks forward while `select(i).startsWith(q)`, printing each match with surrounding context characters.

### 6. The elementary implementation (Algorithm 6.13)
```java
public SuffixArray(String s) {
    N = s.length();
    suffixes = new String[N];
    for (int i = 0; i < N; i++) suffixes[i] = s.substring(i);
    Quick3way.sort(suffixes);
}
public String select(int i) { return suffixes[i]; }
public int index(int i) { return N - suffixes[i].length(); }  // length uniquely determines start position
public int lcp(int i) { return lcp(suffixes[i], suffixes[i-1]); }
public int rank(String key) { /* binary search over suffixes */ }
```
The `index()` trick is elegant: since `suffixes[i]` always runs to the end of the original string, its length alone determines where it started (`N - length`), with no need to separately track starting positions.

### 7. Why this is efficient despite looking quadratic
The total character count across all N suffixes is `~N²/2` — seemingly quadratic. The reason the implementation is still efficient: **Java strings are immutable**, so `s.substring(i)` is a constant-space object (a pointer + offset + length into the original backing array, not a copy) — building the suffix array itself costs only `O(N)` space and time. Sorting cost depends on how many characters actually get *compared*: with **3-way string quicksort** (Section 5.1/5.2's `Quick3way`), most comparisons in typical text involve only a few characters, giving the book's **Proposition C**: for a random string of length N, building a suffix array this way costs `~2N ln N` character compares on average — linearithmic, not quadratic, in the typical case.

### 8. Worst case and improved algorithms
The elementary sort-based implementation degrades to quadratic time on strings with long runs of identical/near-identical characters (common in genomic data, rare in typical English text) — because comparing two near-identical suffixes requires scanning deep into both before finding a difference. **Proposition D** states that both suffix sorting and the LRS problem can be solved in **guaranteed linear time** using more sophisticated algorithms: Weiner's 1973 suffix-tree-based approach (a trie over all suffixes, but memory-hungry due to multiple pointers per character), and the Manber-Myers (1990s) direct linearithmic suffix-array construction with constant-time `lcp()` after preprocessing. The book doesn't implement these (calling them "just beyond our scope"), citing them as available on the booksite.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| LRS problem | Longest substring appearing ≥2 times in a string |
| Brute force | `O(N²)` pairwise `lcp()` calls — infeasible for long strings |
| Key insight | Every substring is a prefix of some suffix; sorting suffixes groups repeats adjacently |
| LRS via suffix sort | Sort suffixes, scan adjacent pairs for max `lcp()` |
| Substring indexing | Binary search for a query as a prefix among sorted suffixes, via `rank()` |
| `index(i)` trick | `N - suffixes[i].length()` — suffix length alone determines its start position |
| Why not quadratic in practice | Java substrings are O(1)-space references; 3-way quicksort compares few characters on typical text |
| Proposition C | `~2N ln N` character compares on average for a random string |
| Worst case | Quadratic on strings with long identical runs (e.g. some genomic data) |
| Proposition D | Guaranteed linear-time suffix sorting and LRS exist (Weiner 1973; Manber-Myers 1990s) — not implemented in the book's text |

## Explain it simply (the Feynman test)
Imagine cutting a long sentence into pieces, where piece 1 is the whole sentence, piece 2 is the sentence with the first word chopped off, piece 3 has the first two words chopped off, and so on, all the way down to the last single word. Now alphabetize all these pieces. Here's the trick: if two different starting points in the sentence begin with the exact same phrase, their pieces will land right next to each other after alphabetizing — because alphabetizing naturally groups things that start the same way. So to find the longest repeated phrase in the whole sentence, you don't need to compare every pair of starting points against every other — you just walk down the alphabetized list once, checking how much each neighboring pair of pieces has in common at the start, and the biggest overlap you find anywhere in that single walk IS your answer.

## First-principles breakdown
**Claim: suffix sorting solves longest-repeated-substring far more efficiently than brute force.**
1. *Plain statement*: instead of comparing every pair of positions directly (slow), rearrange all positions so that ones with matching prefixes are guaranteed to be next to each other, then just scan once for neighbors with the biggest overlap.
2. *Fundamentals it depends on*: a repeated substring, by definition, appears starting at (at least) two different positions — and the suffix starting at each of those positions necessarily begins with that exact repeated substring as a prefix. Sorting is a total-order operation that groups elements sharing a common prefix together (this is just how lexicographic ordering works) — so any two suffixes sharing a long common prefix will be close together (though not necessarily immediately adjacent to every other match — but the single *longest* match is guaranteed to show up as SOME adjacent pair, since it's the tightest possible prefix match in the whole sorted order).
3. *Ground truth*: comparing all `N` adjacent pairs in a sorted list is an `O(N)`-count operation (ignoring the cost of the sort itself), versus `O(N²)` for all-pairs comparison — this is the standard "sort first, then do a single pass" pattern that recurs throughout the book (e.g., finding duplicates by sorting rather than all-pairs comparison in Chapter 2.5).
4. *Rebuild*: the entire speedup comes from paying a one-time sorting cost (`O(N log N)`-ish, with the specific `~2N ln N` character-compare bound under 3-way quicksort) to convert an inherently pairwise problem into an inherently sequential (single-pass) one.
5. *Boundary*: this specific implementation's efficiency depends on Java's immutable, O(1)-space substring representation — in a language or representation where creating a substring actually copies the characters, the `~N²/2` total suffix-character count would translate directly into `O(N²)` real memory and time cost, erasing the advantage entirely. It also depends on typical text having few long repeated runs — genomic sequences with long near-identical stretches push this specific (elementary) implementation back toward quadratic behavior, which is exactly why Proposition D's more sophisticated linear-time algorithms exist for that regime.

## Visual representation

```mermaid
flowchart TD
    Text["Input string, length N"] --> Suffixes["Build N suffixes:\nsuffixes[i] = s.substring(i)"]
    Suffixes --> Sort["Sort suffixes\n(3-way string quicksort)"]
    Sort --> Scan["Scan adjacent pairs,\ncompute lcp(i)"]
    Scan --> LRS["Longest repeated substring =\nthe pair with max lcp"]
```

```mermaid
flowchart LR
    Query["Query string q"] --> Rank["rank(q): binary search\nfor first suffix >= q"]
    Rank --> Walk["Walk forward while\nselect(i).startsWith(q)"]
    Walk --> Occurrences["Each matching suffix's index()\ngives one occurrence location in the text"]
```

## Worked example — built directly in your vault
Built the book's elementary `SuffixArray` (`Examples/SuffixArray.java`, using Java's built-in `Arrays.sort` in place of a hand-rolled 3-way string quicksort, since that algorithm is already implemented and verified in this vault's [Chapter 5.1 - String Sorts](<Chapter 5.1 - String Sorts.md>) examples) plus `LRS.java` (longest repeated substring client) and `KWIC.java` (keyword-in-context client), verified against the book's own `tinyTale.txt` example — `LRS` now correctly outputs `"st of times it was the"` (with one trailing invisible space — both occurrences happen to be followed by a space before the next word, so the true longest repeat is 24 characters, only 23 of them visible), matching the book's documented result exactly, and `KWIC` correctly finds and prints every occurrence of a test query with surrounding context.

**A real gotcha found while verifying this**: the first version of `tinyTale.txt` in this vault had the book's five displayed lines as five separate newline-terminated lines, which seems like the obvious transcription. That produced a *different*, shorter LRS (`"it was the season of "`, 21 characters) than the book's answer. The book's "five lines" are just the terminal's own word-wrap of one long unbroken line — the real data file has no embedded newlines at all. With a stray newline sitting between "...it was the worst of times" and "it was the age...", the repeated phrase "st of times it was the" can no longer occur a second time (it would have to cross a newline instead of a space), so the LCP-based scan finds a shorter repeat elsewhere instead. Lesson: for any text-processing example, transcribe the actual byte stream, not the printed line breaks.

## Real-world implementation guide
Suffix arrays (and their relatives, suffix trees and the FM-index built atop the Burrows-Wheeler transform) are foundational in bioinformatics (genome assembly and alignment tools like BWA and Bowtie use suffix-array-derived structures) and in full-text search engines. Practical steps:
1. For a one-off "find the longest repeated substring" or "find all occurrences of X in this text" task over a moderately-sized text (up to a few million characters), the book's elementary `SuffixArray` approach is genuinely usable as-is.
2. For genomic-scale data (millions to billions of characters) or performance-critical production use, reach for a library implementing a linear-time suffix-array construction (e.g., the SA-IS algorithm) rather than the elementary sort-based approach, since worst-case behavior on repetitive biological sequences can be severe.
3. If you need substring search *and* compression together, look at the Burrows-Wheeler transform (directly built from a suffix array — see Exercise 6.31) as the bridge between the two.

Checklist:
- [ ] If you have a "find duplicated text/code" task, try the suffix-sort approach (sort all suffixes, scan for max adjacent `lcp`) before reaching for a more complex algorithm.
- [ ] If working with genomic or otherwise highly repetitive data, confirm whether your suffix-array library uses a worst-case-linear construction rather than a comparison-sort-based one.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern bioinformatics has largely moved to the FM-index** (built from the Burrows-Wheeler transform of a suffix array, as in Exercise 6.31) for genome alignment, because it supports compressed, memory-efficient substring search directly over the BWT without needing the full suffix array resident in memory — tools like BWA (Burrows-Wheeler Aligner) are named directly after this technique.
- **The SA-IS algorithm (2009, Nong, Zhang, Chen)**, not mentioned in this edition of the book, is widely considered the modern standard for linear-time, linear-space suffix array construction, superseding earlier Manber-Myers-style approaches in most production bioinformatics and text-indexing software.
- **A practical caveat not mentioned in the book**: naive suffix array construction using a language's built-in sort on substring objects (as this section's elementary implementation does) can still be memory-heavy in languages without Java's specific immutable-substring-as-view optimization — porting this exact "elementary" approach to, say, Python or C with copying substrings would reintroduce the `O(N²)` space cost the book explicitly warns is avoided only because of Java's particular string representation.

## Deeper commentary — how this applies to your setup specifically
If you've ever used a text editor's "find all occurrences" or worked with genomic alignment tools, you've relied on a descendant of this exact idea. The "sort first, then scan" pattern here is also a genuinely reusable instinct for a wide class of problems beyond strings — anytime a brute-force all-pairs comparison feels too slow, ask whether sorting first could convert it into a single linear pass, the same move this section makes explicit.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Recognize "sort first, then scan adjacent pairs" as a general pattern for converting all-pairs problems into linear-pass problems.
- [ ] Remember that every substring of a string is a prefix of exactly one of its suffixes — the single fact that makes suffix sorting work for both LRS and substring indexing.
- [ ] Know that this elementary implementation's efficiency specifically depends on O(1)-space substring creation (true in Java, not universally true in every language).
- [ ] Recognize the Burrows-Wheeler transform / FM-index as the natural next step once you understand suffix arrays, for compression and memory-efficient genomic search.

## Questions / things to decide for your own vault
- Do you want a dedicated note on the Burrows-Wheeler transform (Exercise 6.31), given its importance in both compression (bzip2) and genomics (BWA), bridging this section and [[Chapter 5.5 - Data Compression]]?

## Practice
- Exercises: [[Chapter 6.3 - Exercises]] · Answers: [[Chapter 6.3 - Exercises - Answers]]
- Quiz: [[Chapter 6.3 - Quiz]] · Answers: [[Chapter 6.3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6.3 - First-Principles Assignments]] · Answers: [[Chapter 6.3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch6-3` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
- General, widely known facts about FM-index/BWA usage in bioinformatics and the SA-IS algorithm are referenced above as background context rather than from a single specific citation.

## Footnotes
No numbered endnotes in the book's own back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- The core insight — "every substring is a prefix of some suffix, so sorting suffixes groups repeats together" — is one of the most elegant ideas in the whole book, worth remembering independent of any specific implementation detail.
- The "why this isn't actually quadratic" explanation (immutable Java strings as O(1)-space views) is a subtle but important lesson in how a language's specific representation choices can make or break an algorithm's real-world efficiency, beyond what Big-O analysis alone reveals.

## Related
- Previous: [[Chapter 6.2 - B-Trees]]
- Next: [[Chapter 6.4 - Network-Flow Algorithms]]
- MOC: [[Algorithms, 4th Edition - MOC]]
