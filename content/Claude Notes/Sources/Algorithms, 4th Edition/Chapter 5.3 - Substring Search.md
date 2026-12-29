---
title: "Chapter 5.3 — Substring Search"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 5.3
tags: [book-notes, algorithms, java, strings, substring-search]
status: done
---

# Chapter 5.3 — Substring Search

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 5 "Strings," Section 5.3 "Substring Search," pp. 758–786. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Four genuinely different algorithmic strategies — brute force, Knuth-Morris-Pratt's precomputed DFA, Boyer-Moore's right-to-left skipping, and Rabin-Karp's rolling hash — all solve "find a pattern of length M in a text of length N," trading off worst-case guarantees, backup requirements, extra space, and typical-case speed differently.

## Why this matters
Substring search (text editor "find," web search, intrusion detection on intercepted text) is one of the most frequently invoked string algorithms in practice. This section is also a showcase of algorithm design techniques: table-driven automata (KMP), problem-specific heuristics (Boyer-Moore), and randomized fingerprinting (Rabin-Karp) — each solving the same problem from a completely different angle.

## Direct quotes from the source
> [!quote] On the problem
> "Substring search is an interesting and classic problem: several very different (and surprising) algorithms have been discovered that not only provide a spectrum of useful practical methods but also illustrate a spectrum of fundamental algorithm design techniques."

> [!quote] On KMP's origin story
> "D. E. Knuth and V. R. Pratt laboriously followed through the construction Cook used to prove his theorem... But it turned out that J. H. Morris had discovered virtually the same algorithm as a solution to an annoying problem confronting him when implementing a text editor... The fact that the same algorithm arose from two such different approaches lends it credibility as a fundamental solution to the problem."

> [!quote] On Rabin-Karp's Monte Carlo/Las Vegas distinction
> "The Monte Carlo version of Rabin-Karp substring search is linear-time and extremely likely to be correct, and the Las Vegas version of Rabin-Karp substring search is correct and extremely likely to be linear-time."

> [!quote] On practical takeaway
> "Brute-force search is easy to implement and works well in typical cases (Java's indexOf() method in String uses brute-force search); Knuth-Morris-Pratt is guaranteed linear-time with no backup in the input; Boyer-Moore is sublinear (by a factor of M) in typical situations; and Rabin-Karp is linear."

## The chapter in full (so you never need to go back to the source)

### 1. Problem statement and a short history
Given text of length N and pattern of length M (think M ~ 100s, N ~ millions/billions), find an occurrence of the pattern in the text. A rich history: brute force is simple and widely used (worst case `MN`, typically `~M+N`). In 1970, S. Cook's abstract-machine theorem implied a linear-time algorithm existed; Knuth and Pratt turned Cook's (impractical) construction into a real algorithm — and independently, J. H. Morris had already discovered essentially the same algorithm solving a *text editor* problem (avoiding "backing up" in the input stream) — the convergence of a theoretical proof and an unrelated practical need onto the same algorithm is treated by the book as strong evidence of its fundamental importance. Published in 1976 (KMP). Before that publication, Boyer and Moore (and independently Gosper) found a *faster-in-practice* algorithm (1977ish) that skips large chunks of text by scanning the pattern right-to-left. In 1980, Rabin and Karp took an entirely different, hashing-based approach — simple like brute force, but linear with very high probability, and (uniquely among the four) naturally extends to 2D pattern matching (useful for image processing).

### 2. Brute-force substring search
Try every possible alignment position `i` in the text; for each, compare pattern characters one by one until a mismatch or a full match (`j == M`). Two equivalent implementations are given: the straightforward nested-loop version, and an "explicit backup" version using a single index `i` tracking `i+j` from the first version, with `i -= j; j = 0;` on mismatch — same character-compare count, different bookkeeping, but this second form sets up the conceptual leap KMP makes (not backing up `i` at all).

**Proposition M**: worst case is `~NM` character compares — achieved by pathological inputs like a pattern of all `A`s followed by a `B`, searched in text of all `A`s. In typical English text, performance is close to linear (`~1.1N` character compares) because nearly every mismatch happens on the very first character compared.

### 3. Knuth-Morris-Pratt (KMP)
**Core insight**: on a mismatch, we already know (from having matched) several characters of the text — specifically, we know they equal the pattern's characters up to the mismatch point. Instead of "forgetting" that knowledge by resetting and rescanning (brute force's `i -= j`), KMP precomputes, for every possible pattern position `j` and every possible mismatching character `c`, exactly which pattern position to resume at — **without ever moving the text pointer `i` backward**.

This requires care: naively "skip past everything already matched" breaks if the pattern can match *itself* at an overlapping offset (example given: pattern `AABAAA` in text `AABAABAAAA` — detecting a mismatch at position 5 requires restarting the match attempt at position 3, not skipping past it entirely, or the real match would be missed).

**The DFA formulation**: `dfa[c][j]` = "being in pattern-position `j`, having just read character `c`, which pattern position to go to next." On a match (`c == pat.charAt(j)`), always advance: `dfa[pat.charAt(j)][j] = j+1`. On a mismatch, the DFA must behave as if it had backed up the text pointer and rescanned — but it computes this *without actually doing that rescan*, by cleverly reusing the **already-built, smaller DFA columns** (`0` through `j-1`): for each `j`, copy `dfa[][X]` into `dfa[][j]` (the mismatch cases), then overwrite the one match entry, then update `X = dfa[pat.charAt(j)][X]` — where `X` tracks "what state would we be in if we backed up and rescanned the known characters." This is genuinely self-referential (the DFA under construction helps build itself) but works because `X < j` always, so the partially-built DFA already has everything needed.

```java
public int search(String txt) {
    int i, j, N = txt.length();
    for (i = 0, j = 0; i < N && j < M; i++)
        j = dfa[txt.charAt(i)][j];
    if (j == M) return i - M;
    else return N;
}
```
The search loop is strikingly simple once the DFA exists: `i` only ever increments.

**Proposition N**: KMP accesses no more than `M+N` characters total (M to build the DFA, N — worst case — to run `search()`). Construction costs `O(MR)` time/space (one column of `R` entries per pattern position); this `R` factor can be removed with a more intricate two-transition-per-state construction. Practical note: the speedup over brute force rarely matters for typical (non-self-repetitive) text, but KMP's **no-backup** property is valuable on its own — it works cleanly on streaming input (standard input, a network socket) where "backing up" would require complex buffering.

### 4. Boyer-Moore
Where backup *is* easy (you have the whole text in memory), scanning the pattern **right to left** against the text usually lets you skip far more text per mismatch than KMP can.

**Mismatched character heuristic**: precompute `right[c]` = the rightmost position of character `c` in the pattern (`-1` if `c` doesn't occur in the pattern at all). Scan the pattern from its last character backward against the text at the current alignment; on a mismatch at pattern position `j` against text character `c`:
- If `c` doesn't occur in the pattern at all (`right[c] == -1`), slide the pattern all the way past that text position: shift by `j+1`.
- If `c` does occur in the pattern, shift just enough to align that occurrence of `c` with the mismatch position: shift by `j - right[c]`.
- If this computed shift would be `≤ 0` (i.e., no actual rightward progress), force a shift of exactly `1` instead, to guarantee forward progress.

Both cases are unified in code via the `-1` convention: `skip = j - right[txt.charAt(i+j)]`, clamped to at least `1`.

Worked example from the book: searching for `NEEDLE` in `FINDINAHAYSTACKNEEDLE`, the mismatched-character heuristic reaches the actual match position using **only four character compares** before the final six-compare verification — dramatically fewer than the 21 text characters involved.

**Property O**: on typical inputs, Boyer-Moore with just this heuristic uses `~N/M` character compares — i.e., it's **sublinear** in the text length, since it's expected to skip roughly `M` characters per compare when most alphabet characters don't occur in the pattern at all. The book notes that a *full* Boyer-Moore implementation (not covered in detail) also precomputes pattern-self-overlap information (KMP-style) to give a true worst-case linear-time guarantee; the simplified `Algorithm 5.7` (mismatched-character heuristic only) can degrade to `O(NM)` worst case (left as Exercise 5.3.19 to construct such a case) — but in practice, this simplified heuristic alone is what drives the typical-case sublinear speed real text editors rely on.

### 5. Rabin-Karp fingerprint search
A completely different, hashing-based approach. Treat the pattern (and every length-`M` substring of the text) as an `M`-digit base-`R` number, and hash it via **modular hashing**: remainder mod a large prime `Q`. If a text substring's hash matches the pattern's hash, it's (almost certainly) a match.

**The key efficiency trick**: computing a fresh hash for *every* M-character substring from scratch would cost `O(M)` per position — no better than brute force. Instead, Rabin-Karp computes the hash for position `i+1` from the hash at position `i` in **O(1)**, via a rolling-hash update:
```
x_{i+1} = (x_i − t_i·R^{M−1})·R + t_{i+M}
```
— subtract off the contribution of the departing leading digit, multiply by `R` (shifting everything left one place), add the new trailing digit. Because modular arithmetic distributes over this (`(a mod Q) ± (b mod Q) ≡ (a±b) mod Q`), you can do this entire update while only ever storing *remainders* mod `Q`, never the actual huge numbers — enabling O(1) rolling updates even for M in the thousands.

```java
txtHash = (txtHash + Q - RM*txt.charAt(i-M) % Q) % Q; // remove leading digit
txtHash = (txtHash*R + txt.charAt(i)) % Q;             // add trailing digit
```
(The extra `+ Q` before the subtraction guarantees the intermediate value stays non-negative so Java's `%` behaves as expected.)

**Monte Carlo vs. Las Vegas**: the book's `RabinKarp.check()` as given always returns `true` — meaning on a hash match, it trusts the match **without verifying character-by-character** (which would require backup, defeating part of the appeal). This makes it a **Monte Carlo algorithm**: guaranteed fast (linear time), but could theoretically report a false match due to a hash collision — made acceptably unlikely by choosing `Q` enormous (> 10²⁰), giving a collision probability below `10⁻²⁰`. Adding an explicit character-by-character verification in `check()` turns it into a **Las Vegas algorithm**: always correct, but technically could (vanishingly rarely) degrade toward brute-force-like cost on verification.

**Property P**: Monte Carlo Rabin-Karp is linear-time and extremely likely correct; Las Vegas Rabin-Karp is correct and extremely likely linear-time. Rabin and Karp's own analysis: with properly chosen `Q`, collision probability for random strings is `~1/Q` — astronomically small for the `Q` values used in practice.

Rabin-Karp is called a **fingerprint search**: it represents a (potentially huge) pattern as a small fingerprint (its hash), and searches for that fingerprint rather than the pattern itself.

### 6. Summary comparison table
The book's own table (operation counts are "worst-case, typical" where applicable):

| Algorithm | Version | Chars examined (guarantee) | Chars examined (typical) | Backs up in input? | Correct? | Extra space |
|---|---|---|---|---|---|---|
| Brute force | — | MN | ~1.1N | yes | yes | 1 |
| KMP | full DFA | 2N | ~1.1N | no | yes | MR |
| KMP | mismatch transitions only | 3N | ~1.1N | no | yes | M |
| Boyer-Moore | full algorithm | 3N | N/M | yes | yes | R |
| Boyer-Moore | mismatched char heuristic only | MN | N/M | yes | yes | R |
| Rabin-Karp | Monte Carlo | 7N | 7N | no | yes† | 1 |
| Rabin-Karp | Las Vegas | 7N† | 7N | yes | yes | 1 |

(†probabilistic guarantee, assuming a uniform/independent hash function.)

Practical recommendation given explicitly: Java's own `String.indexOf()` uses brute force — it's simple and works well typically; choose **KMP** when you need a true linear-time worst-case guarantee *and* cannot back up (streaming input); choose **Boyer-Moore** when you want the best typical-case speed and backup is cheap (text fully in memory); choose **Rabin-Karp** when you need the generalization to 2D pattern matching, or multi-pattern search (hashing many patterns into a set, per Exercise 5.3.20).

## Core concepts (quick-scan version)

| Algorithm | Core idea | Guarantee | Typical cost | Needs backup? |
|---|---|---|---|---|
| Brute force | Try every alignment, compare left to right | O(MN) worst case | ~1.1N | Yes |
| KMP | Precomputed DFA; resume via table, never back up `i` | O(M+N) worst case | ~1.1N | No |
| Boyer-Moore | Scan pattern right to left; skip via rightmost-occurrence table | O(N/M) typical (simplified: O(NM) worst case) | ~N/M | Yes |
| Rabin-Karp | Rolling hash fingerprint of each M-window | Linear, probabilistic | ~linear | Monte Carlo: no; Las Vegas: yes |

## Explain it simply (the Feynman test)
Brute force is like checking every possible starting shelf position in a library for a specific 5-book sequence, one book at a time, giving up and sliding over one shelf the instant any book doesn't match.

KMP is smarter about *where* to slide after a mismatch: since you already know which books you *did* see before the mismatch, you can figure out — ahead of time, just by studying the sequence you're looking for — exactly how far you can safely slide without possibly skipping over the real match, so you never have to re-look at a book you've already seen.

Boyer-Moore flips the direction: check from the *last* book in the sequence backward. If the mismatched book doesn't appear anywhere in your target sequence at all, you can often jump the *entire* sequence-length forward in one leap — like discovering the last book you need is "Zoology" and the book right in front of you is "Apple"; since no book in your 5-book sequence is "Apple," you can safely skip your whole sequence's length ahead immediately.

Rabin-Karp is completely different: instead of comparing books directly, it computes a quick "fingerprint" number summarizing each 5-book window (like a checksum), and only actually looks closely at a window if its fingerprint matches your target sequence's fingerprint. The clever trick is being able to update that fingerprint instantly as you slide one position, instead of recomputing it from scratch every time.

## First-principles breakdown
**Claim: KMP never needs to back up the text pointer, yet is always correct.**
1. *Restated*: by thinking ahead about how the pattern could overlap with itself, you can precompute exactly where to resume after any possible mismatch, so you never need to literally rewind and reread text you've already seen.
2. *Assumption*: the resumption point depends **only on the pattern**, not on the text — this has to be true for precomputation (done once, before seeing any text) to work at all.
3. *Ground truth*: whether restarting the match attempt partway through the already-matched prefix is correct is a purely combinatorial question about the pattern's own internal self-overlaps (does a prefix of the pattern equal some suffix of what's already matched) — it never depends on what text produced the mismatch, only on the pattern's own structure.
4. *Rebuild*: because that resumption logic is pattern-only, you can solve it once upfront (building the DFA) and then simply look up the answer during the actual scan — turning what feels like it should require "rewinding" into a pure forward-only table lookup.
5. *Boundary*: this optimization pays for the `O(MR)` cost of building the DFA upfront — for a pattern searched only once in a short text, that setup cost might exceed brute force's total cost; KMP's advantage compounds across searching a *long* text or *reusing* the same DFA across multiple searches.

**Claim: Boyer-Moore's right-to-left scan with the mismatched-character heuristic is typically sublinear.**
1. *Restated*: checking the pattern from the end lets a single comparison frequently rule out an entire alignment window, not just one character's worth of progress.
2. *Assumption*: most characters that can appear in the text do **not** appear anywhere in the pattern — true for natural-language text with a short, specific search pattern.
3. *Ground truth*: if the text character causing a mismatch genuinely never appears in the pattern, there is no possible alignment within the next `M` text positions that could ever match (since that character would have to align with *some* pattern position, and it can't match any of them) — so skipping the entire pattern length is not a gamble, it's provably safe.
4. *Rebuild*: because most mismatches in realistic text/pattern pairs are caused by characters absent from the (typically short, specific) pattern, most comparisons let you skip `M` characters at once — so the total number of comparisons needed is roughly `(text length)/M`, i.e., sublinear in the text length.
5. *Boundary*: this breaks down for small alphabets (e.g. binary strings, DNA) where nearly every character *does* appear in the pattern, so the "character not in pattern" case rarely fires, and the heuristic degrades toward linear or even (adversarially) quadratic cost — exactly why the book flags Boyer-Moore's simplified heuristic as having a real `O(NM)` worst case, unlike the full algorithm (with KMP-style self-overlap tables) which restores the worst-case linear guarantee.

## Visual representation

```mermaid
flowchart LR
    S0((0)) -->|A| S1((1))
    S1 -->|B| S2((2))
    S2 -->|A| S3((3))
    S3 -->|B| S4((4))
    S4 -->|A| S5((5))
    S5 -->|C| S6(("6 = HALT"))
    S0 -->|B,C| S0
    S1 -->|A| S1
    S2 -->|B,C| S0
    S3 -->|A| S1
    S4 -->|B,C| S0
    S5 -->|A| S5
```

```mermaid
flowchart TD
    A["Boyer-Moore: compare pattern right-to-left at position i"] --> B{"Mismatch at pattern pos j,<br/>text char c?"}
    B -- "c not in pattern" --> C["Skip i by j+1 (skip whole window)"]
    B -- "c in pattern" --> D["Skip i by j - right[c] (align c with its rightmost occurrence)"]
    D --> E{"Computed skip <= 0?"}
    E -- Yes --> F["Force skip = 1"]
```

## Worked example — built directly in your vault
Implemented `Brute.java`, `KMP.java`, `BoyerMoore.java`, and `RabinKarp.java` in `Examples/`, each compiled and run against the book's own worked example — searching for `NEEDLE` in `FINDINAHAYSTACKNEEDLE` and `ABABAC`-style DFA test cases — verifying all four algorithms agree on the match position.

## Real-world implementation guide
1. For ordinary application code, just use the language's built-in substring search (`String.indexOf`, regex) — it's almost certainly brute-force-based and good enough.
2. Reach for KMP specifically when searching a **stream** you cannot rewind (network data, a pipe, very large files read incrementally).
3. Reach for Boyer-Moore when you're repeatedly searching a large, fully-buffered text for short, specific patterns (log grep, text editor "find") — this is genuinely one of the few cases where a textbook algorithm meaningfully beats a naive one in practice.
4. Reach for Rabin-Karp specifically for **multi-pattern search** (checking text against a large set of patterns simultaneously, via a set of hashes) or **2D pattern matching** (image/matrix search) — its rolling-hash idea generalizes there uniquely well among these four.

Checklist:
- [ ] Identify whether your use case needs streaming (no backup) — if so, KMP or Rabin-Karp, not Boyer-Moore.
- [ ] If building a many-pattern or 2D search feature, prototype with Rabin-Karp's fingerprinting idea first.
- [ ] Benchmark against the language's built-in search before implementing any of these by hand.

## What the source doesn't tell you — community perspective (2024–2025)
- **Modern production text search almost never hand-rolls KMP/Boyer-Moore/Rabin-Karp directly** — real systems use heavily optimized variants (Boyer-Moore-Horspool, Two-Way string matching used in glibc's `memmem`/`strstr`, or SIMD-vectorized substring search) that outperform the textbook versions by exploiting modern CPU instruction sets; understanding this section is what makes those optimized implementations comprehensible, not a replacement for using them.
- **Rabin-Karp's rolling-hash idea lives on prominently in deduplication and diffing tools** (rsync's rolling checksum, and content-defined chunking in backup/dedup systems) — a direct real-world descendant of the same "O(1) hash update when sliding one position" trick this section introduces.
- Community discussions of this book (interview-prep forums) frequently flag KMP's DFA-construction code as the single hardest piece of code in the entire book to derive from scratch under time pressure — common advice is to memorize the *mechanism* (not the code), since the self-referential construction (`X = dfa[pat.charAt(j)][X]`) is genuinely subtle.

## Deeper commentary — how this applies to your setup specifically
If you ever build a grep-like tool, a log search feature, or a streaming parser that needs to detect a delimiter/pattern in an unbounded input, this section directly supplies the relevant algorithm choice: KMP for the streaming case, Boyer-Moore for the buffered/repeated-search case.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] Default to the language's built-in substring search; reach for these algorithms only when streaming constraints or extreme scale demand it.
- [ ] Use KMP specifically when you cannot back up in the input (streams).
- [ ] Use Boyer-Moore specifically when you want the best typical-case speed on buffered text.
- [ ] Recognize Rabin-Karp's rolling hash as the right tool for multi-pattern or 2D search, and as the conceptual ancestor of rsync-style rolling checksums.

## Questions / things to decide for your own vault
- Do you want a dedicated cross-reference note linking Rabin-Karp's rolling hash here to modular hashing's treatment back in 3.4 (Hash Tables)?

## Practice
- Exercises: [[Chapter 5.3 - Exercises]] · Answers: [[Chapter 5.3 - Exercises - Answers]]
- Quiz: [[Chapter 5.3 - Quiz]] · Answers: [[Chapter 5.3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 5.3 - First-Principles Assignments]] · Answers: [[Chapter 5.3 - First-Principles Assignments - Answers]]
- Flashcards: tagged `#flashcards/algorithms-4e/ch5-3` in [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external sources were needed beyond the extracted book text; the community-perspective points reflect widely documented, easily-verifiable facts about glibc's `memmem`/`strstr` implementations and rsync's rolling checksum design.

## Footnotes
No numbered endnotes apply specifically to this section in the book's back matter.

## Claude's pick — what I'd flag as most important
- The KMP DFA's self-referential construction (`X = dfa[pat.charAt(j)][X]`) is the single most elegant piece of algorithmic machinery in this section — understanding *why* it works (the partially-built DFA already encodes everything needed) is more valuable than memorizing the code.
- Boyer-Moore's "skip by `j - right[c]`" is a genuinely practical, implementable-from-memory technique that delivers real speedups — worth keeping as a mental tool even outside formal algorithms work.
- Rabin-Karp's Monte Carlo/Las Vegas distinction is a clean, memorable example of a broader and very useful concept in randomized algorithm design.

## Related
- Previous: [[Chapter 5.2 - Tries]]
- Next: [[Chapter 5.4 - Regular Expressions]]
- MOC: [[Algorithms, 4th Edition - MOC]]
