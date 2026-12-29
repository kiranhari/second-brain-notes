---
title: "Chapter 5.3 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 5.3 — Quiz — Answers
Questions: [[Chapter 5.3 - Quiz]]

## Medium
**M1. C.** Proposition M states the worst case is `~NM` compares, achieved by pathological repetitive inputs (e.g., all-A pattern and text). (A), (B), (D) all understate the true worst case the book proves.

**M2. B.** `dfa[c][j]` tells the automaton, when in pattern-position `j` and reading character `c`, exactly which pattern position to transition to next — this is the whole DFA abstraction the section builds. (A), (C), (D) all misdescribe the table's actual contents.

**M3. B.** `right[c]` records the rightmost occurrence index of character `c` in the pattern, or `-1` if `c` never appears — this is the basis of Boyer-Moore's skip computation. (A), (C), (D) all describe unrelated or fabricated quantities.

**M4. A.** The book explicitly relies on the property that taking remainders after each arithmetic step gives the same result as taking one remainder at the very end — this lets the rolling hash update use only small remainder values, never the actual huge numbers, in constant time per position. (B), (C), (D) are all false or irrelevant.

## Hard
**H1. B.** KMP's DFA construction figures out, purely from the pattern's own possible self-overlaps, exactly which position to resume scanning from after any mismatch — this precomputed knowledge means the text pointer `i` never needs to move backward, since the "backing up" the DFA would have needed to do is already baked into which state it moves to. (A), (C), (D) are all fabricated or irrelevant constraints.

**H2. B.** The book's reasoning: in a short, specific pattern, most of the full character alphabet typically doesn't occur in it at all; when the text's mismatching character is one of those absent characters, Boyer-Moore can safely skip the entire pattern length `M` at once, since no alignment within that span could ever match. This is why typical-case cost works out to `~N/M`. (A), (C), (D) describe mechanisms not present in the algorithm as the book presents it.

**H3. B.** This is Property P verbatim: Monte Carlo trades a tiny (controllable, via choice of a huge prime Q) risk of an incorrect "match" for a hard linear-time guarantee; Las Vegas always verifies (so it's always correct) but that verification step could, in a vanishingly rare worst case, cost as much as brute force. (A), (C), (D) all misstate or invert this relationship.

**H4. B.** Backing up in the text (as brute-force-with-explicit-backup and Boyer-Moore both require on certain mismatches) means needing to re-examine text positions already consumed — on an unbounded, unbuffered stream, this requires buffering arbitrarily much of the stream, which KMP's forward-only design entirely avoids by construction. (A), (C), (D) are all fabricated explanations not supported by the text.

## Very Hard
**V1. B.** Boyer-Moore's biggest skips come specifically from text characters absent from the pattern entirely; with only 2 possible characters in a binary alphabet, any reasonably long pattern almost certainly contains both '0' and '1' somewhere, so the "character not in pattern, skip the full pattern length" case essentially never triggers — eroding the heuristic's typical sublinear advantage toward something much closer to its (potentially quadratic) worst case, exactly matching the book's framing in Exercise 5.3.35 about binary strings needing a specialized grouped-bits approach. (A), (C), (D) all invent constraints not in the source — KMP's DFA works for any alphabet size including binary, modular hashing works for any R≥2, and binary strings compare character-by-character just fine.

**V2. B.** With M=100 and N=1,000,000, Boyer-Moore's typical-case `~N/M ≈ 10,000` character compares is roughly two orders of magnitude fewer than KMP's `~M+N ≈ 1,000,100` guaranteed-worst-case bound — this is exactly the tradeoff the book's summary table captures (Boyer-Moore's `N/M` typical-case column vs. the other algorithms' `~N`-scale guarantees), precisely because Boyer-Moore's right-to-left scan with an uncommon pattern alphabet is built to skip large chunks of text at once, a mechanism KMP's design doesn't exploit. (A), (C), (D) all misstate or invert the actual comparison the book's own table supports.
