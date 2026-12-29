---
title: "Lecture 2 - Quiz - Answers"
tags: [practice, quiz, cmu-adb, lecture2]
---

# Lecture 2 — Quiz — Answers

Corresponds to [[Lecture 2 - Quiz]].

## Medium

**M1. Correct: B.**
A — Wrong: OLAP systems absolutely support WHERE clauses; the point is they don't need a point-lookup *structure* for this. B — Correct: the lecture states OLAP cares about aggregate information via sequential scans, not finding individual tuples, so B+trees/skip lists aren't needed (§2). C — Wrong: bulk-load build speed isn't the lecture's stated reason. D — Wrong: multi-column queries are explicitly described as the common case (§6), not the exception.

**M2. Correct: B.**
A — Wrong: both NSM and DSM use pages/files as organizational units; the distinction isn't "has pages vs. doesn't." B — Correct: this is the lecture's core definition in §5/§6. C — Wrong: fixed-vs-dynamic schema isn't the distinguishing factor named. D — Wrong: the lecture associates NSM with OLTP and DSM with OLAP as *typical fits*, not an absolute rule, and this isn't the structural definition asked for.

**M3. Correct: B.**
A — Wrong: variable-length values absolutely can be compressed (that's exactly what dictionary coding does to them); the fixed-length requirement is about something else. B — Correct: per §6, fixed length lets the system do simple offset arithmetic to jump to the right position across column files. C — Wrong: no such file-system requirement is mentioned. D — Wrong: the fixed-length requirement is general, not string-specific — it's precisely *because* strings are naturally variable-length that dictionary coding exists to convert them to fixed length.

**M4. Correct: B.**
A — Wrong: PAX still needs metadata (zone maps, headers) — it doesn't remove metadata. B — Correct: this is PAX's defining contribution per §7 — row groups plus per-group columnar layout. C — Wrong: PAX doesn't eliminate dictionary encoding; they're orthogonal (PAX is about layout, dictionary encoding is about value representation). D — Wrong: PAX keeps the columnar layout *within* row groups; it doesn't revert to row-oriented storage.

**M5. Correct: B.**
A — Wrong: no claim about spinning-disk load speed is made. B — Correct: this is exactly the two-part reason given in §7 — final size unknown until all data is written, plus the append-only HDFS/S3 constraint. C — Wrong: HDF5 is mentioned as unrelated historical precedent (§8), not as the source of this specific design requirement. D — Wrong: no parallel-read claim is made about footer placement.

**M6. Correct: B.**
A — Wrong: this reverses it — the lecture doesn't call indexes probabilistic. B — Correct: directly stated in §13 — index = location, filter = maybe/definitely-not without location. C — Wrong: no such OLTP/OLAP split is claimed for this distinction. D — Wrong: the lecture explicitly distinguishes the two terms, prompted by a question about the paper's own terminology ("page index" vs. filter).

**M7. Correct: B.**
A — Wrong: this reverses Bloom filters' actual guarantee. B — Correct: per §13, Bloom filters guarantee no false negatives but allow false positives. C — Wrong: the guarantee is asymmetric, not equal-probability on both sides. D — Wrong: false positives are explicitly possible; that's the defining tradeoff of a Bloom filter.

## Hard

**H1. Correct: B.**
A — Wrong: no format-switching to ORC occurs; this isn't something Parquet does. B — Correct: per §11, exceeding the 1MB dictionary cutoff makes Parquet fall back to plain encoding for everything after that point. C — Wrong: RLE is a separate, independent encoding choice, not an automatic fallback for dictionary overflow. D — Wrong: this is handled automatically by the writer, not treated as an error condition.

**H2. Correct: B.**
A — Wrong: the lecture's own research directly contradicts "settled and uncontroversial" — it found the opposite in practice for several workloads. B — Correct: exactly the §11/§15 finding — ORC's string-only choice is "common sense" but the research found Parquet's blanket dictionary approach often wins on float-heavy data like ML weights. C — Wrong: Parquet dictionary-encodes floats as a primary strategy, not as an RLE fallback. D — Wrong: the lecture presents this as a measurable, real difference, not cosmetic.

**H3. Correct: B.**
A — Wrong: the lecture explicitly says the file-size differences are "margin of error"-sized, not the driver of the speed difference. B — Correct: this is the exact mechanistic explanation given in §15 — ORC's 4-scheme flexibility requires runtime dispatch branching, which mispredicts on superscalar CPUs and costs more than the compression-ratio benefit. C — Wrong: no licensing claim is made. D — Wrong: row-group count differences aren't the stated explanation; the explanation is about decode-time branching, not scan volume.

**H4. Correct: A.**
A — Correct: per §7/§9, oversized row groups make zone maps near-useless (spanning too wide a range) and force pulling the whole oversized row group into memory before any processing can start. B — Wrong: S3 byte-range reads work regardless of row-group size; this isn't the stated problem. C — Wrong: encoding schemes can still vary per row group regardless of size (§7). D — Wrong: dictionary encoding isn't made mandatory by row-group size; it's an independent per-column decision.

**H5. Correct: B.**
A — Wrong: no CSV conversion is involved in shredding; this misapplies the lecture's separate CSV criticism from §8. B — Correct: this is the exact definition given in §14 — per-path-level columns plus repetition/definition metadata, enabling direct flattened-column scans. C — Wrong: shredding splits by nested path, not by exhaustively enumerating every possible field combination into one row. D — Wrong: shredding is a storage/layout technique applied *instead of* storing as text, not a compression step applied after JSON text storage.

## Very Hard

**V1. Correct: B.**
A — Wrong: dictionaries as described in the lecture are not probabilistic structures like Bloom filters; there's no "collision" risk described for this use case. B — Correct: per §11's thought experiment, the dictionary is the exhaustive, exact set of values present, so absence there is a hard guarantee, unlike a Bloom filter's probabilistic false-positive-only guarantee — the key distinguishing point the question tests. C — Wrong: absence from the dictionary is the normal, expected case for any value not present in the data; it does not imply corruption. D — Wrong: the dictionary lookup is an exact membership check on full values, not a prefix check.

**V2. Correct: B.**
A — Wrong: no such direct on/off benchmark is presented in this lecture for Snappy specifically. B — Correct: this precisely describes the argument's actual structure as laid out in the First-principles breakdown of this lecture's note — a hardware-trend premise combined with an adjacent (not identical) measured finding about ORC's branching cost, with the block-compression-specific claim itself argued by analogy/trend rather than isolated and directly measured in this lecture. C — Wrong: the 1MB cutoff is about dictionary size, unrelated to the block-compression argument. D — Wrong: the lecture doesn't present a controlled Snappy-vs-Zstandard-only experiment; it names Zstandard as currently better but doesn't claim this specific controlled comparison.

**V3. Correct: B.**
A — Wrong: the lecture does describe sorted dictionaries as a real option (§11); the premise isn't invalid for that reason. B — Correct: exactly the reasoning given in the lecture — because dictionary entries vary in length, a naive fixed-stride reverse-index array can't correctly locate variable-length entries without already knowing offsets, which is the problem it was trying to avoid. C — Wrong: no such numeric-only restriction is stated; the problem is general to variable-length entries. D — Wrong: this misstates the relationship; sorting doesn't eliminate the position-vs-offset tradeoff described.

**V4. Correct: B.**
A — Wrong: the lecture explicitly notes real gaps (missing SIMD support, a weaker ORC implementation), not a perfect match. B — Correct: directly stated in §15 — uneven feature support across Arrow's own implementations made a truly fair comparison hard to construct. C — Wrong: Arrow does support ORC in the study; it's used, just with acknowledged weaker completeness relative to its Parquet implementation. D — Wrong: Arrow's core implementations here are the C++ ones, chosen specifically for performance, not Python.
