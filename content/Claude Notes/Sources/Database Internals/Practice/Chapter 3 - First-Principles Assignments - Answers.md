---
title: "Chapter 3 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 3 — First-Principles Assignments — Answers

Model answers for [[Chapter 3 - First-Principles Assignments]].

### Assignment 1 — Slotted pages vs. fixed-size triplets
1. **Restate:** indirecting external references through a small, reorderable lookup layer is better than referencing data by its raw physical position directly.
2. **Assumption:** that data will be inserted, deleted, or reordered after its initial write — if every record were written once, in final sorted position, and never touched again, the advantage disappears.
3. **Ground truths:** updating a small, local pointer array is cheap; physically shifting variable-size records to keep them contiguous and sorted is expensive and gets more expensive as records vary more in size; key order needs to be queryable (for binary search) independent of insertion/physical order.
4. **Rebuild:** if data changes over time (inserts, deletes) and must stay searchable in key order, you want exactly one cheap, reorderable layer (the pointer array) to carry the "current logical order" burden, while the expensive-to-move payload (the actual cells) is written once and essentially left alone until defragmentation becomes necessary.
5. **Boundary:** a write-once, append-only file where records are written in final key order and never modified or deleted afterward (e.g., a cold archival export) gains nothing from slotted-page indirection — the fixed-size triplet layout (or an even simpler flat sorted array) is strictly simpler and has no indirection overhead, because the assumption in step 2 (data changes after being written) simply doesn't hold.

### Assignment 2 — Are per-page checksums "sufficient"?
1. **Restate:** computing and checking a checksum per page is enough to guarantee the data you read is correct.
2. **Assumption:** that the only threat being guarded against is *accidental* corruption (hardware faults, torn writes, bit flips) rather than a capable, motivated adversary trying to tamper with the data undetected.
3. **Ground truths:** a checksum/CRC is a small, fixed-size function of the data with no cryptographic hardness guarantee — it is computationally easy (often trivial) for someone with knowledge of the algorithm to modify data and recompute a matching checksum, since the function isn't designed to resist this.
4. **Rebuild:** per-page checksums are genuinely sufficient for their actual design goal — catching accidental corruption from hardware faults, torn writes, or transmission errors — because real-world accidental corruption doesn't try to "aim" for a matching checksum; it's effectively random with respect to the checksum function, which is exactly the condition under which simple checksums/CRCs work well.
5. **Boundary:** in any scenario involving an untrusted party with write access to the storage medium or the data in transit (a compromised host, a malicious insider, data crossing an adversarial network), checksums alone give a false sense of security, since that party can recompute a matching checksum after tampering — you'd need a cryptographic hash (or better, a signed/authenticated hash, e.g., HMAC) specifically designed to make forging a matching value computationally infeasible, which is precisely the distinction the chapter itself draws between checksums/CRCs and "strong cryptographic hashes designed for security."
