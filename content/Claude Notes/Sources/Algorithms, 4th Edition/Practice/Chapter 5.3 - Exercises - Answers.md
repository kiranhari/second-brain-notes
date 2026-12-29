---
title: "Chapter 5.3 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 5.3 — Exercises — Answers
Questions: [[Chapter 5.3 - Exercises]]

1. **Brute-force worst case.** Pattern `AAAAB`, text `AAAAAAAAB` (per Proposition M's own worked example: all As followed by a B). At nearly every alignment position, the brute-force inner loop matches 4 characters of As before finally mismatching on the 5th, repeating this nearly-full comparison at every shifted position — giving close to `M×(N-M+1)` total compares instead of the typical ~N.

2. **KMP DFA.** For `AAAAAAB` (7 characters, all A except the last B): `dfa[A][j] = j+1` for every `j` (since matching more As always advances); `dfa[B][j] = 0` for every `j < 6` (a B anywhere before the last position is a total mismatch, restart at state 0), and `dfa[B][6] = 7` (completing the match). After reading `AAAA`, the DFA is in state 4 — it has matched the first four pattern characters (all As) and is ready to compare the 5th pattern character (another A) against the next text character.

3. **Boyer-Moore right[] table.** For `ABRACADABRA` (indices 0-10: A-B-R-A-C-A-D-A-B-R-A), `right[c]` = rightmost index of each character: `right['A'] = 10` (last character), `right['B'] = 8`, `right['R'] = 9`, `right['C'] = 4`, `right['D'] = 6`; every other character not in the pattern gets `-1`.

4. **Why no verification in Monte Carlo Rabin-Karp?** Verifying a hash match character-by-character would require re-examining the actual text characters at that position against the pattern — which is harmless for hash computation (which never backs up) but reintroduces exactly the kind of re-scanning Rabin-Karp's rolling-hash design was meant to avoid needing. Skipping verification trusts the hash match outright, trading a vanishingly small (by choice of a huge prime Q) chance of a false positive for never having to look back at already-passed text — this is precisely the Monte Carlo tradeoff (guaranteed fast, small chance of wrong answer) versus Las Vegas (always correct, small chance of needing the slower fallback).

5. **Streaming constraint.** KMP and Rabin-Karp (Monte Carlo version specifically) are viable — both never back up in the text, so they can process an unbounded stream with O(1) extra buffering per character. Brute force's explicit-backup form and Boyer-Moore both require re-reading earlier text positions on a mismatch, which is incompatible with a true one-pass, unbuffered stream (per the book's own note that KMP's no-backup property "makes KMP substring search more convenient for use on an input stream of undetermined length... than algorithms requiring backup, which need some complicated buffering").

6. **Boyer-Moore worst case.** The mismatched-character heuristic's biggest wins come from the "character not in pattern at all" case, which lets it skip the full pattern length. With a very small alphabet (e.g. binary: only 0 and 1), both possible characters are almost certainly already present somewhere in any reasonably long pattern, so the "not in pattern" branch essentially never fires — every mismatch instead falls into the smaller "character in pattern, align with its rightmost occurrence" case, which typically yields much smaller skips, eroding the sublinear advantage toward something closer to brute force's typical-case behavior.
