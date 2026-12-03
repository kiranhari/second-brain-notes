---
title: "Chapter 3 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 3 — Quiz — Answers

Questions in [[Chapter 3 - Quiz]].

## Medium

1. **B.** Endianness is the byte order convention (big-endian: most significant byte first; little-endian: least significant byte first) used to represent multi-byte numeric values.
2. **B.** A Pascal string stores its length up front, so the reader knows exactly how many bytes to consume without scanning for a terminator — an O(1) length lookup versus a scan for null-terminated strings.
3. **B.** Without a pointer-indirection layer, the simplest fixed-size-triplet layout stores records as a flat concatenation, so inserting anywhere but the end requires physically shifting every subsequent element to make room.
4. **B.** A slotted page splits into a pointer array (on one side) and the actual cells (on the other), growing toward each other — this is the layout's defining structural feature.
5. **B.** Checksumming an entire file is rarely practical, and computing/storing checksums per page both keeps verification cheap and confines the blast radius of detected corruption to a single page instead of the whole file.
6. **B.** The pointer array — not the cells themselves — is kept sorted by key, so binary search runs over the small, sorted pointer array; the cells can stay wherever they were originally written.
7. **B.** Fixed-size fields placed first can be read via static, precomputed byte offsets, since their position never depends on any preceding variable-length data; only fields after a variable-size field need a computed (not static) offset.
8. **B.** A raw offset is only valid as long as the target page never moves; defragmentation, compaction, or any relocation silently invalidates every pointer that stored the old offset directly, with no way to detect the staleness without additional bookkeeping.
9. **B.** Checksums and CRCs are designed to catch accidental corruption cheaply, but are not designed to resist a deliberate, computationally-aware attacker; cryptographic hashes are specifically designed to make deliberate forgery computationally infeasible.
10. **B.** An availability list / freeblocks list tracks freed (offset, size) segments within a page precisely so future inserts can check it first and reuse freed space instead of always appending to untouched free space.

## Hard

11. **B.** If a variable-size field comes first, every field after it has an offset that depends on that field's length — none of the subsequent fields, even if individually fixed-size, can use a single static offset anymore, since that offset now varies cell to cell.
12. **A.** Best-fit's advantage over first-fit is minimizing wasted leftover space when segment sizes vary; if every freed segment happens to exactly match new insert sizes, first-fit would find a perfect match just as easily as best-fit would, so there's nothing for best-fit's extra bookkeeping to improve on in that specific case.
13. **B.** For a magic-number/version scheme to work at all, the part of the header holding that information has to be parseable the same way regardless of which version comes after it — otherwise the engine couldn't even determine the version without already knowing the version, a circular requirement the scheme exists specifically to avoid.
14. **B.** CRCs are deliberately constructed (via their specific generator polynomial and the resulting polynomial-division check) to guarantee detection of particular error patterns, and burst errors are a well-documented, common real-world failure mode in storage and network hardware — so CRCs are engineered against the failures that actually happen in practice, not against corruption in the abstract.
15. **A.** Because a cell offset only ever needs to address positions within one page, its maximum possible value is bounded by the page size (e.g., 16 KB) rather than the entire file's size, letting the format use a smaller integer type (e.g., a 16-bit offset) than a full file-relative offset would require — a compactness benefit distinct from (and additional to) page-ID indirection, which solves the separate problem of pages being relocatable.
