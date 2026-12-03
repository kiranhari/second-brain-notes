---
title: "Chapter 3 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 3 — Exercises — Answers

See questions in [[Chapter 3 - Exercises]].

### 1. Encoding 0x01020304
Big-endian (most significant byte first, lowest address): `01 02 03 04`.
Little-endian (least significant byte first, lowest address): `04 03 02 01`.
Both represent the same logical value; only the byte order on disk/in memory differs. A decoder must know which convention was used to encode the value, or it will reconstruct the wrong number.

### 2. Pascal-string key, fixed 8-byte value cell layout
```
[int key_size][bytes key (key_size bytes)][long value (8 bytes, fixed)]
```
`key_size` is read first (a fixed-size field), telling the reader exactly how many bytes to then read for `key`. Since `value` is fixed-size and comes after the variable-size `key`, its offset is `4 + key_size` bytes from the start of the cell — computable, but not a static precomputed constant the way it would be if value came first. Placing the fixed-size `value` before the variable-size `key` instead would let `value`'s offset be a true static constant (always byte 0), which is the layout convention the chapter recommends when you have a choice.

### 3. Pointer array after Zoe, Amy, Mia, then deleting Amy
After all three inserts (cells physically stored in insertion order: Zoe, Amy, Mia), the pointer array is sorted alphabetically: `[→Amy, →Mia, →Zoe]` — three pointers, pointing at cells that are *not* in that physical order on the page. After deleting Amy (pointer removed, cell not yet reclaimed): the pointer array becomes `[→Mia, →Zoe]` — two pointers — while Amy's actual cell bytes remain physically present on the page, now unreferenced, until a defragmentation pass reclaims that space (or an availability-list entry is created for it, per the chapter's SQLite-freeblock example).

### 4. Raw offsets vs. page IDs for cross-page pointers
If a cross-page pointer stores a raw file offset directly, that offset silently becomes stale the moment the target page is moved (relocated during defragmentation, compaction, or any maintenance operation) — every single pointer referencing that page anywhere in the file would need to be found and updated simultaneously, which is exactly the kind of expensive, scattered update the chapter's "indirection" philosophy (also seen in Chapter 1's primary-key-indirection discussion) is designed to avoid. Using a page ID instead, resolved through a separate lookup table whenever the page is actually accessed, means a page can move freely — only the one lookup-table entry for that page ID needs updating, not every pointer to it.

### 5. First-fit fragmentation scenario
Insert four 100-byte records (A, B, C, D) filling a page with no free space. Delete B and C (now two separate 100-byte free segments, non-adjacent, separated by the still-live D). Now insert a 150-byte record: under first-fit, the allocator finds B's freed segment first (100 bytes) — too small — then C's (100 bytes) — also too small — and since neither single segment can fit 150 bytes, the insert fails or triggers defragmentation, *even though* the combined free space (200 bytes, from B + C together) would be plenty if it were contiguous. This is the classic first-fit "wasted leftover fragments" problem the chapter names, distinct from best-fit, which would at least identify the closest-fitting single segment rather than wasting search time on an unusable one — though neither strategy alone solves non-contiguous fragmentation; only defragmentation does.

### 6. CRC failure vs. cryptographic hash mismatch
A CRC failure tells you data was **accidentally** altered — a bit flip from a hardware fault, an incomplete/torn write, a transmission error — because CRCs are specifically designed and tuned to catch common accidental error patterns (like burst errors) cheaply, with no resistance to someone deliberately engineering a different payload that still produces the same CRC (which is computationally easy for a non-cryptographic CRC). A cryptographic hash mismatch, by contrast, is designed to also resist **deliberate** tampering — it's computationally infeasible (by construction) for an attacker to craft different data that hashes to the same value. So a CRC mismatch alone should make you suspect hardware/transmission issues; it should never be treated as proof that a file wasn't deliberately tampered with, since a motivated attacker can recompute a matching CRC trivially.
