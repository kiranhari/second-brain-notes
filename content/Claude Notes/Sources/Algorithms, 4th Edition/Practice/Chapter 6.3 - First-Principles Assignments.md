---
title: "Chapter 6.3 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 6.3 — First-Principles Assignments
Unit note: [[Chapter 6.3 - Suffix Arrays]] · Answers: [[Chapter 6.3 - First-Principles Assignments - Answers]]

**1. "Sort suffixes to find repeats" — why does this actually work?**
Restate, in one plain-English sentence, the claim that sorting a string's suffixes lets you find its longest repeated substring with a single linear scan. Name the assumption this rests on about the relationship between substrings and suffixes. Identify the ground truth (a fact true independent of any specific algorithm) that makes this assumption true for every possible string, not just lucky cases. Rebuild the argument for why that ground truth guarantees adjacent-only comparison is sufficient — i.e., why you never need to compare two suffixes that end up far apart in sorted order. Find the boundary: is there any string, or any definition of "substring," for which this approach would fail to find the true longest repeat?

**2. The newline discrepancy as a lesson about test data.**
Restate, in your own words, what actually went wrong when this unit's `tinyTale.txt` was first transcribed with literal newlines. Name the assumption that transcription implicitly made about the relationship between "how text is displayed in a book" and "what bytes are actually in the data file." Identify the ground truth about `LRS`/`lcp`-based longest-repeat detection that makes it sensitive to every single character, including ones that are easy to overlook as "just formatting" (like a line break). Rebuild, from that ground truth, a general rule for transcribing any example text from a printed or rendered source into a real test file. Find a case where a similarly "invisible" formatting choice (trailing whitespace, tabs vs. spaces, Windows vs. Unix line endings) could just as easily corrupt a different algorithm's test — name one specific algorithm from earlier in this book where that could matter.
