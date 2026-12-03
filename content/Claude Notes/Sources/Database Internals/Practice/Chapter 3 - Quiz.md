---
title: "Chapter 3 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 3 — Quiz

No answers here — see [[Chapter 3 - Quiz - Answers]].

## Medium

1. What does "endianness" describe?
   - A) Whether a file format supports versioning
   - B) The byte order used to represent multi-byte values
   - C) Whether a page uses checksums
   - D) The maximum size of a variable-length field

2. What is the main advantage of a Pascal (length-prefixed) string over a null-terminated string?
   - A) It uses less total storage in every case
   - B) Its length can be determined in constant time, without scanning the data
   - C) It cannot contain the null byte as data
   - D) It is required for Unicode support

3. In the simplest (1972, Bayer/McCreight) B-Tree page layout, what problem arises when inserting a key anywhere but the rightmost position?
   - A) The page must be checksummed again
   - B) Existing elements must be relocated to make room
   - C) The page header must be rewritten
   - D) The insert is silently rejected

4. What are the two regions a slotted page splits into, growing toward each other from opposite ends?
   - A) Keys and values
   - B) A pointer array and the actual cells
   - C) The header and the trailer
   - D) Fixed-size fields and checksums

5. Why are page checksums typically computed per-page rather than over the whole file?
   - A) Per-page checksums are cryptographically stronger
   - B) Computing over the whole file is usually impractical, and per-page checksums localize the impact of detected corruption to one page
   - C) The file format does not support whole-file checksums
   - D) Per-page checksums are required by the filesystem

## Hard

6. A slotted page stores cells in insertion order but needs to support binary search by key. How is this achieved without physically reordering the cells on every insert?
   - A) The page is periodically fully sorted and rewritten
   - B) The pointer array (not the cells) is kept sorted by key, and binary search operates on the pointer array
   - C) Binary search is not actually supported; only linear scans are used
   - D) Cells are stored twice, once in each order

7. Why does grouping all fixed-size fields before any variable-size field in a cell layout matter?
   - A) It is required by most filesystems
   - B) It allows every fixed-size field to be read via a precomputed, static offset, with only variable-size fields requiring computed offsets
   - C) It reduces the total number of bytes needed for the record
   - D) It is only a stylistic convention with no functional effect

8. What is the specific risk of using a raw file offset (instead of a page ID resolved via a lookup table) as a cross-page pointer?
   - A) Raw offsets take up more space than page IDs
   - B) Any relocation of the target page (e.g., during defragmentation) silently breaks every pointer that stored the old raw offset
   - C) Raw offsets cannot represent files larger than 4 GB
   - D) Raw offsets prevent the use of checksums

9. What is the key functional difference between a checksum/CRC and a cryptographic hash, as the chapter describes it?
   - A) Checksums are faster to compute but otherwise identical in guarantee to cryptographic hashes
   - B) Checksums/CRCs detect accidental corruption but are not designed to resist deliberate tampering; cryptographic hashes are
   - C) Cryptographic hashes cannot be used on binary data
   - D) Checksums require a secret key, cryptographic hashes do not

10. What is the purpose of an availability list (or SQLite's "freeblocks")?
    - A) To list all pages currently locked by a transaction
    - B) To track freed offset+size segments within a page so they can be reused by future inserts
    - C) To record which checksums have failed verification
    - D) To list all cells currently being read by active queries

## Very Hard

11. A storage engine stores both fixed-size and variable-size fields in a cell, but places the variable-size field first, before the fixed-size fields. What is the most direct consequence?
    - A) The cell becomes unreadable
    - B) The fixed-size fields' offsets become dependent on the variable-size field's length, losing the ability to use static precomputed offsets for them
    - C) The cell can no longer be checksummed
    - D) The page can no longer use a slotted layout

12. A page format uses best-fit for free-space reuse instead of first-fit. Under what condition does best-fit provide the least benefit over first-fit?
    - A) When all freed segments happen to be exactly the same size as new inserts
    - B) When the page is never defragmented
    - C) When checksums are disabled
    - D) When fixed-size fields are used exclusively

13. A database's on-disk format identifies its version using a magic number embedded directly in a fixed part of the page header. What property must that specific part of the header have, across every format version the engine has ever shipped, for this scheme to work at all?
    - A) It must be encrypted
    - B) It must be encoded in a way that remains stable and parseable regardless of which version follows it
    - C) It must be the same size as the page itself
    - D) It must include a cryptographic signature

14. Why does the chapter emphasize that CRCs are specifically good at catching "burst errors" (multiple consecutive corrupted bits), rather than just "any corruption"?
    - A) Because burst errors are rarer than single-bit errors and therefore more important to catch
    - B) Because burst errors are a common real-world failure mode in storage and network hardware, and CRCs are specifically constructed (via polynomial division) to have strong detection guarantees against that particular error pattern
    - C) Because single-bit errors are always caught by the filesystem automatically
    - D) Because burst errors only occur in networked, not disk-based, systems

15. A slotted page's pointer array stores page-local, relative cell offsets rather than absolute file offsets. What specific benefit does this provide, beyond what page-ID indirection for cross-page references already provides?
    - A) It allows a smaller integer type to represent each offset, since the maximum possible value is bounded by the page size rather than the whole file size
    - B) It eliminates the need for a page header entirely
    - C) It allows cells to be shared between multiple pages
    - D) It removes the need for a sorted pointer array
