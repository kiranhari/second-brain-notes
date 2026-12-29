---
title: "Lecture 3 - Quiz - Answers"
tags: [practice, database-systems, quiz]
---

# Lecture 3 — Quiz — Answers

Answer key and explanations for [[Lecture 3 - Quiz]].

## Medium

**M1. Correct: B.**
Definition level counts how many optional/repeated fields on the path are actually present, not the schema's nominal depth. A is wrong because the lecture explicitly distinguishes "how deep you actually are" (definition) from the schema's full potential depth — a missing field doesn't count. C describes repetition level, not definition level. D is unrelated to either level; both are logical path-tracking integers, not physical offsets.

**M2. Correct: B.**
Pavlo states directly that a decade-plus ago, network was "always the slowest thing," then disk, then memory/CPU — so paying compression cost to shrink bytes moved over the network/disk was the right tradeoff then. A is false — SIMD existed before 2011, just less central to database design focus. C is not a reason given in the lecture (reversibility is a property of lightweight encodings too). D misstates block compression's purpose; it's not required for columnar benefits at all.

**M3. Correct: B.**
BtrBlocks samples 10 locations × 64 values (~1%) per chunk and tries all candidate lightweight encodings on the sample, picking the best, with ~2% total overhead. A is backwards — BtrBlocks deliberately avoids Z-standard-style compressors. C contradicts the lecture's description of an automatic, algorithmic selection process. D is the kind of static, non-adaptive approach the lecture contrasts BtrBlocks against (closer to Parquet's limited heuristics).

**M4. Correct: C.**
FSST's defining mechanism is substring-level (up to 8 bytes) single-byte codes, unlike dictionary encoding's whole-string-to-one-code mapping. A is false — FSST is a string-targeted technique. B is false — one of FSST's explicit goals (per the lecture) is to avoid needing full decompression before operating on data, unlike opaque block compressors. D is false — FSST's symbol table is central to the scheme, not eliminated; it's exposed to the DB rather than hidden.

**M5. Correct: C.**
Below the lecture's stated threshold (4,096 set positions), a chunk is stored as a sparse array of 16-bit integers; above it, as a dense bitmap — adapting per-chunk to actual density. A, B, and D are not criteria the lecture describes; roaring bitmaps' adaptivity is specifically about per-chunk set-bit density.

**M6. Correct: A.**
Decoding an RLE run of arbitrary length N requires a loop that expands N repetitions — a data-dependent, variable-trip-count operation, which SIMD's fixed-lane, branch-free instruction model cannot express directly. B and C are factually wrong about RLE's scope and value sizes. D is false — RLE is fully deterministic.

**M7. Correct: B.**
The lecture is explicit that FastLanes is "not a complete file format in the same way that BtrBlocks is" — it's a low-level SIMD-maximizing encoding/layout scheme. A directly contradicts this. C is false — FastLanes still uses encoding schemes (plus delta encoding specifically). D is false — FastLanes is general-purpose, covering the same core data types as BtrBlocks, not string-only.

## Hard

**H1. Correct: C.**
Per the lecture's live, on-air correction (matching a viewer's YouTube comment), repetition level tracks which structural level most recently repeated — the second `Language` within an already-repeating `Name` reflects the `Language` level repeating, which the lecture settles on as level 2 in its corrected understanding, not a simple count of total repeated-group occurrences (which would be the flawed reasoning behind options B and D).

**H2. Correct: A.**
The lecture explicitly states naive random (scattered) sampling "will make run-length encoding look terrible" because it misses the contiguous runs that make RLE effective, which is why BtrBlocks instead jumps to a handful of locations and grabs 64 *contiguous* values at each. B is false — sampling is specifically meant to be cheaper than full scans, not more expensive. C and D aren't claims the lecture makes.

**H3. Correct: B.**
Bit-slicing's early-exit requires only finding *one* high-order bit position where the tuple's bit is 1 while the predicate's corresponding bit is 0 — that single observation proves the tuple's value is numerically larger at that bit's significance, regardless of any lower-order bits, so the tuple can be excluded immediately without reading further. A contradicts the entire early-exit mechanism the lecture describes. C is nonsensical — parity is irrelevant. D is false — the lecture's own worked example is a range predicate (`< 15217`).

**H4. Correct: C.**
The lecture frames FSST as solving dictionary encoding's blind spots: substring-level repetition (not just whole-value repetition) and partial/prefix matching without full decompression. A overstates FSST's weakness — it's a genuine complement, not strictly worse. B is wrong — low-cardinality, exact-repeat data is dictionary encoding's best case, not FSST's distinguishing strength (FSST shines on higher-cardinality or substring-sharing data). D is false — FSST targets string columns generally, not numeric-strings specifically.

**H5. Correct: B.**
Pavlo explicitly ties this to the relational model treating a relation as an unordered set — no ordering guarantee exists absent an explicit `ORDER BY`, so reordering tuples physically for SIMD convenience doesn't break any promise SQL ever made. A is false — `ORDER BY` is optional, not mandated. C mischaracterizes the reordering, which operates across tuples/values in a column, not within a single row. D is not the stated justification — the justification is about what guarantees exist in the first place, not about reversing the reorder.

**H6. Correct: B.**
Pavlo's own example (bulk-loading a petabyte) makes this concrete: exhaustively trying every scheme against the full dataset scales with data volume and becomes computationally and economically (someone pays for the compute) infeasible at real scale, which is exactly why the ~2% overhead sampling approach is the accepted tradeoff. A, C, and D are not reasons given in the lecture.

## Very Hard

**V1. Correct: B.**
The lecture confirms BtrBlocks commits to the sample-selected scheme without re-verifying/backtracking against the full chunk; an unrepresentative sample risks a suboptimal (but still correct) encoding choice — never incorrect query results, since encoding selection affects compression efficiency, not logical correctness. A and C overstate the failure mode into a correctness or availability problem the mechanism doesn't actually have. D invents a fallback behavior not described in the lecture.

**V2. Correct: B.**
The lecture explains that after SIMD-decoding values in their SIMD-friendly (reordered) layout, the results must be written ("sprayed") back out to the offsets that correspond to their *original logical* positions — otherwise the decoded values would land contiguously in the wrong relative order, breaking the correspondence needed to "jump to other columns" via consistent offsets. A is false — the lecture presents this as a necessary step of the scheme, not optional. C misstates SIMD hardware capability (SIMD registers can write contiguously; the issue is the *target* layout, not an inherent write limitation). D confuses this with a different (unrelated) property; the scatter is about position correctness, not output volume.

**V3. Correct: A.**
Bit-slicing fundamentally depends on every value in a column occupying the same fixed bit-width, with a clean "position k across all values" meaning the same thing for every value. FSST's whole benefit is variable-length substring matching collapsed into single-byte codes whose "value" depends on a separately-maintained symbol table — the codes are not directly comparable bit-by-bit the way raw fixed-width integers are, so building a meaningful per-bit-position slice over FSST-encoded bytes would require first committing to some fixed interpretation that undercuts FSST's own substring-matching flexibility. B, C, and D invent constraints and claims not present in (and contrary to) the lecture.

**V4. Correct: B.**
The lecture (and the roaring-bitmap community research in the main note) establishes that roaring bitmaps are an *exact* membership structure — no false positives — but still require real (if adaptively compressed) storage for the data they index, whereas Bloom filters trade a controllable false-positive rate for often dramatically smaller fixed memory. Neither technique strictly dominates; they answer different questions ("is this definitely in the set, exactly" vs. "is this probably in the set, cheaply"). A, C, and D all assert a strict dominance the lecture's own framing (and the roaring-bitmap-vs-Bloom-filter distinction raised live in class) does not support.

**V5. Correct: B.**
Both the shredding scheme's definition/repetition columns and bit-weaving's padding bit are small, bounded, per-value storage costs paid specifically to make the physical layer support an operation (avoiding full document reconstruction for path lookups; enabling branch-free predicate evaluation and result recording) that would otherwise be impossible or much slower — and in both cases, this overhead is entirely invisible to the SQL/application layer, consistent with the lecture's logical/physical independence theme. A overgeneralizes into an absolute rule the lecture never states. C invents a size constraint not discussed for either technique generally. D is false — shredding is in active, widespread production use (BigQuery/Dremel-style systems); the lecture doesn't claim either technique was "abandoned."
