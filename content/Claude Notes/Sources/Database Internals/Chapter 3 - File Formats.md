---
title: "Chapter 3 — File Formats"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 3
tags: [book-notes, databases, storage-engines, file-formats]
status: done
---

# Chapter 3 — File Formats

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 3: "File Formats," pages 45–60. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> Designing a file format is manual memory management without malloc/free: you decide, byte by byte, how primitives become cells, cells become pages, and pages become a navigable file — and the slotted page is the one layout that lets variable-size records be freely reordered, deleted, and reclaimed without ever moving the bytes themselves.

## Why this matters
[[Chapter 2 - B-Tree Basics|Chapter 2]] established *why* B-Trees have high fanout and low height, but stayed conceptual — no bytes, no pages, no actual layout. This chapter is where B-Tree nodes (and any other on-disk structure) become real: binary encoding of primitives, page structure, and specifically the **slotted page** technique that [[Chapter 4 - Implementing B-Trees|Chapter 4]] builds directly on top of.

## Direct quotes from the source
> [!quote] On the core difference from in-memory programming
> "Creating a file format is in many ways similar to how we create data structures in languages with an unmanaged memory model. ... On disk, we have to take care of garbage collection and fragmentation ourselves."

> [!quote] On what a page format needs to support
> "To efficiently store variable-size records such as strings, binary large objects (BLOBs), etc., we can use an organization technique called slotted page."

> [!quote] On the checksum/security distinction
> "Noncryptographic hashes and CRCs should not be used to verify whether or not the data has been tampered with. For this, you should always use strong cryptographic hashes designed for security. The main goal of CRC is to make sure that there were no unintended and accidental changes in data."

## The chapter in full (so you never need to go back to the source)

### Motivation
Unlike main memory, where virtual memory makes addressing mostly transparent and allocation/deallocation is handled by the language runtime, disk access always requires computing an offset within a file and manually interpreting the bytes found there. Designing a file format means taking on, by hand, the jobs a memory allocator normally does for you: deciding fixed-size primitive layouts, handling variable-size data, and manually managing fragmentation and garbage collection — closer to programming in unmanaged C than to ordinary application code. This chapter's principles generalize beyond B-Trees to "any on-disk structure," and even to network wire formats.

### Binary encoding
**Primitive types.** Numeric types are fixed-size (byte=1, short=2, int=4, long=8 bytes) and require picking an explicit **endianness** for multi-byte values: **big-endian** stores the most significant byte first (lowest address), **little-endian** stores the least significant byte first (Figure 3-1 shows `0xAABBCCDD` in both orders). Encoder and decoder must agree on endianness, or the value is silently wrong — the book cites RocksDB's platform-specific endian-detection code as a concrete example of this being handled explicitly in real systems. Floating-point numbers follow **IEEE 754**: a 32-bit float packs 1 sign bit + 8 exponent bits + 23 fraction bits (Figure 3-2); since the representation is a fractional approximation, floats are inherently imprecise for many decimal values — a `double` is the 64-bit, higher-precision sibling.

**Strings and variable-size data.** Because a string's length isn't fixed, you need a convention. The chapter's preferred approach is the **Pascal string** (also called a UCSD string): a length prefix (e.g., a `uint16`) followed by exactly that many data bytes. This beats the alternative, **null-terminated strings**, in two ways: you can learn the length in O(1) instead of scanning for a terminator, and you can slice exactly `size` bytes straight into a language-native string constructor.

**Bit-packed data.** A boolean only needs 1 bit, so using a full byte per boolean wastes 7 bits — implementations commonly pack 8 booleans into one byte. **Enums** represent small, fixed sets of named values as integers (e.g., a B-Tree node type: `ROOT=0x00`, `INTERNAL=0x01`, `LEAF=0x02`). **Flags** generalize packed booleans to named, independent (non-mutually-exclusive) boolean attributes within one integer, using power-of-two bitmasks (`IS_LEAF_MASK = 0x01`, `VARIABLE_SIZE_VALUES = 0x02`, `HAS_OVERFLOW_PAGES = 0x04`) manipulated with OR (set), AND+NOT (unset), and AND+compare (test).

### General principles
Most file formats start by choosing a **page size** (usually a multiple of the filesystem block size) and whether the file uses a fixed-size header/trailer for metadata needed up front (e.g., version info, pointers to important sections) plus a body split into equal-sized pages (Figure 3-3). A **fixed schema** (known field count, order, and types) lets records skip storing field names entirely, using positional identifiers instead. A record with both fixed- and variable-size fields (the book's example: an employee record with ID, tax number, birth date, gender as fixed-size, first/last name as variable-size) typically groups all fixed-size fields first, with the variable-size fields' lengths stored in that fixed-size header so their start offsets can be computed without scanning. In general, binary formats are built as a hierarchy: primitives → fields → cells → pages → sections → regions, with no single universal rule for how many hierarchy levels you need — it depends entirely on the data.

### Page structure
Data and index files are split into fixed-size **pages**, typically 4–16 KB, matching one or more filesystem blocks. B-Tree leaf nodes hold key/data-record pairs; nonleaf nodes hold keys and child pointers — in practice, "node," "page," and sometimes "block" are used interchangeably. The original 1972 Bayer/McCreight paper describes the simplest possible page layout: a flat concatenation of fixed-size `(key, value, pointer)` triplets (Figure 3-4). This is simple but has two real problems: inserting anywhere but the rightmost position requires shifting every subsequent element, and it can't efficiently handle variable-size records at all.

### Slotted pages
The **slotted page** (or slot directory) design solves exactly those two problems, and is used by many real databases, including PostgreSQL. The core idea: split the page into two independent regions growing toward each other from opposite ends — a **pointer array** (slot IDs → cell offsets) on one side, and the actual variable-size **cells** on the other (Figure 3-5). A fixed-size **header** at the start of the page holds page-level metadata. This buys three things directly:
- **Minimal overhead** — the only extra cost is the pointer array itself.
- **Space reclamation** — deleting a record just nullifies or removes its pointer; the page can be defragmented (rewritten, compacting live cells) later when space is actually needed.
- **Dynamic layout** — code outside the page only ever references a slot by its ID, never by a raw byte offset, so the page is free to reorganize cells internally without breaking anything that points to it.

**Cell layout.** All cells on a page are assumed uniform — either all key-only cells (for nonleaf/internal B-Tree nodes) or all key-value cells (for leaves), and either all fixed-size or all variable-size — so this metadata is stored once per page rather than duplicated per cell. A **key cell** (used in internal nodes) needs: cell type (inferable from page metadata), key size, the child page ID it points to, and the key bytes themselves — e.g., `[int key_size][int page_id][bytes key]`. A **key-value cell** (used in leaves) instead needs key size, value size, key bytes, and the data record bytes — e.g., `[byte flags][int key_size][int value_size][bytes key][bytes data_record]`. Grouping all fixed-size fields first (before any variable-size field) lets every fixed-size field be read via a precomputed static offset; only variable-size fields need a computed offset. Because pages are fixed-size and managed via a page cache, cells reference *child pages by page ID* (translated to a real file offset via a lookup table elsewhere), not by raw file offset — and cell offsets *within* a page are page-local (relative to the page's own start), which lets them use a smaller integer type than a full file offset would need.

**Combining cells into slotted pages.** New cells are appended to the free space toward one end of the page (in **insertion order**), while their pointers in the slot array are kept **sorted in key order** — this is exactly how a slotted page supports binary search despite physically storing cells in whatever order they arrived. The book's worked example: inserting "Tom" then "Leslie" (Figure 3-7) leaves the cells physically in insertion order, but the pointer array re-sorted to alphabetical order; inserting "Ron" afterward (Figure 3-8) appends the new cell to the free space and shifts the *pointers* (not the cells) after the insertion point rightward to preserve lexicographic order.

**Managing variable-size data and free space.** Deleting a cell doesn't require physically removing it and shifting neighbors — it can just be marked deleted, with an in-memory **availability list** tracking freed offset+size pairs (Figure 3-9) for reuse by future inserts. (SQLite calls these freeblocks, tracked via a pointer to the first one in the page header, plus a running total of available bytes.) Fit strategies for reusing a freed segment: **first fit** (use the first segment big enough — simple, but can waste the leftover remainder if it's too small to be useful) or **best fit** (use whichever segment leaves the smallest leftover remainder — less wasteful, more bookkeeping). If no single free segment is large enough but enough *total* fragmented space exists, the page is **defragmented** (live cells rewritten contiguously) to reclaim it; if even that isn't enough, an **overflow page** is needed (detailed in Chapter 4). One optimization the book flags: some implementations store keys and values in physically separate areas on the leaf level specifically to improve search locality when keys are small — once the key is found, its value is fetched via a corresponding value-cell pointer, at the cost of one extra pointer to maintain per variable-size key.

### Versioning
Storage engines usually have to support more than one on-disk format version simultaneously (current + legacy, for backward compatibility), which means the engine must be able to identify a file's format version before fully parsing it. Three concrete strategies the book names: **filename-based versioning** (Apache Cassandra prefixes data filenames with a version code — `na` for 4.0, `ma` for 3.0 — so the version is visible without opening the file); **a separate version file** (PostgreSQL's `PG_VERSION` file); or **embedding the version in the file header itself**, which requires that the version-identifying part of the header be encoded in a format stable across all versions, sometimes signaled via **magic numbers** (covered in Chapter 4).

### Checksumming
Disk-resident files can be silently corrupted by software bugs or hardware failures; **checksums** and **CRCs (cyclic redundancy checks)** exist to detect this before corrupt data propagates further. They are not the same guarantee: plain **checksums** (XOR-with-parity or summation) are the weakest — they can't reliably catch multi-bit corruption. **CRCs** (computed via lookup tables and polynomial division) can detect **burst errors** (multiple consecutive corrupted bits), which matter because a large share of real-world storage/network failures manifest exactly that way. Critically, **neither checksums nor non-cryptographic hashes/CRCs are a security mechanism** — they guard against *accidental* corruption, not intentional tampering; detecting tampering requires a cryptographic hash designed for that purpose. Practically, computing one checksum over an entire file is usually impractical (you rarely read the whole file at once anyway), so checksums are computed **per page** and stored in that page's header — this both keeps the check cheap (small input) and limits the blast radius of a detected corruption to one page rather than invalidating the whole file.

### Summary (the book's own)
The chapter covers binary data organization end to end: serializing primitives, combining them into cells, assembling cells into slotted pages, and navigating the result. It covers variable-size data handling (strings, byte arrays) via size-prefixed cells, and the slotted page format specifically, which lets records be referenced from outside by a stable cell ID, stored physically in insertion order, while preserving logical key order via a sorted offset/pointer array. These principles generalize to any binary file or network-protocol format, not just B-Trees.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Endianness | Byte order for multi-byte values: big-endian (MSB first) or little-endian (LSB first) |
| IEEE 754 | Standard floating-point binary representation (sign + exponent + fraction) |
| Pascal string | Length-prefixed string encoding; O(1) length lookup, no terminator scan |
| Null-terminated string | String encoding that scans byte-wise for an end marker |
| Flags | Packed, independent named booleans in one integer, via power-of-two bitmasks |
| Enum | Small integer code representing a low-cardinality named value |
| Page | Fixed-size unit (4–16 KB) a data/index file is split into |
| Fixed-size triplet layout | Simplest B-Tree page format: flat `(key, value, pointer)` concatenation; poor at inserts/variable data |
| Slotted page | Page split into a sorted pointer array + insertion-ordered variable-size cells |
| Key cell | Separator key + child page ID (used in internal/nonleaf nodes) |
| Key-value cell | Key + data record (used in leaf nodes) |
| Availability list / freeblocks | Tracked list of freed offset+size segments available for reuse |
| First fit | Reuse the first free segment big enough; may waste a small leftover remainder |
| Best fit | Reuse whichever free segment leaves the smallest leftover remainder |
| Defragmentation | Rewriting a page to reclaim scattered free space into one contiguous region |
| Overflow page | Extra page used when a cell doesn't fit even after defragmenting |
| Versioning strategies | Filename prefix, separate version file, or in-header version/magic number |
| Checksum | Weak corruption-detection value (XOR/parity); not security-grade |
| CRC | Stronger corruption-detection value; catches burst errors; still not security-grade |

## Explain it simply (the Feynman test)
Imagine a notebook page where you want to write several notes of different lengths, be able to delete any one of them later, and still read them back in alphabetical order — without ever having to erase and rewrite the whole page just to keep things tidy.

The trick (a **slotted page**) is: write your actual notes starting from the *bottom* of the page going up, in whatever order you think of them. Then, at the *top* of the page, keep a small numbered list of arrows, one per note, each arrow pointing down to where that note physically lives — and keep *that list of arrows* sorted alphabetically by what each note says. Want to find "Leslie"? You don't hunt through the whole page — you binary-search the small sorted arrow list at the top, which tells you exactly where "Leslie" the note is written. Want to delete "Tom"? Just cross out his arrow — you don't have to erase the actual note or shift anything else around. Want to add "Ron" in the right alphabetical spot? Write the actual note anywhere there's blank space at the bottom, then just slide the *arrows* (not the notes) around so the sorted list still reads correctly.

This separation — notes stay wherever they were first written, only the small arrow list gets reorganized — is the entire trick that makes slotted pages fast to update without constantly rewriting everything.

A **checksum** is like writing the total of all the digits in your phone number next to it: if you misread or mistype even one digit later, the total won't match anymore, so you know *something* is wrong — but it won't catch every possible mistake, and it definitely doesn't stop someone from deliberately changing the number and recalculating a new (also "correct") total to match. That second problem is what a cryptographic hash is for instead.

## First-principles breakdown

**Claim: "Slotted pages let you reference a cell from outside the page without caring about its exact physical location."**

1. **State it plainly.** By indirecting every external reference through a small, stable ID (a slot number) instead of a raw byte offset, the page is free to move the actual bytes around internally at any time.
2. **Ground truths.** Updating a pointer that lives *inside* the same page (the slot array entry) is cheap and entirely local; updating pointers that live in *other* pages or files (anything that references this page's cells from the outside) is comparatively expensive, since those external references may be scattered across many other pages. Any design that minimizes the second kind of update at the cost of the first is a good trade, because local updates are strictly cheaper to make consistent than distributed ones.
3. **What's empirical vs. assumed.** This is a direct structural consequence of indirection (the same idea underlying virtual memory, inode tables, and object references generally) — it isn't an empirical claim about any particular workload, it's a logical guarantee of the design, as long as every external reference actually goes through the slot ID and never bypasses it to a raw offset.
4. **Rebuild.** If you want to be free to reorganize data physically (for defragmentation, compaction, or reordering) without having to chase down and update every place that might reference it, you need exactly one layer of indirection between "logical identity" and "physical location," with that layer's own representation (the slot array) being cheap enough to update that reorganizing underneath it is actually worth doing.
5. **Boundary condition.** The indirection isn't free: following a slot pointer costs one extra hop compared to a design that stores raw offsets directly (the historical "direct vs. indirection" tradeoff from [[Chapter 1 - Introduction and Overview|Chapter 1]], reappearing at a different structural layer). It also only helps *within* a page — if an external, cross-page reference still stores a raw file offset to the page itself (rather than a stable page ID resolved through a separate lookup table), moving the *page* as a whole still breaks those references, which is exactly why the book separately emphasizes using page IDs, not raw offsets, for inter-page pointers.

## Visual representation

![Endianness](../Database%20Internals/Images/Ch3-Figure-3-1-Endianness.png)
*Figure 3-1 (book's original). Big- and little-endian byte order for 0xAABBCCDD.*

![Float representation](../Database%20Internals/Images/Ch3-Figure-3-2-Float-Representation.png)
*Figure 3-2 (book's original). Binary representation of a single-precision (32-bit) float: sign, exponent, fraction.*

![File organization](../Database%20Internals/Images/Ch3-Figure-3-3-File-Organization.png)
*Figure 3-3 (book's original). A file's overall shape: header, pages, optional trailer.*

![Fixed-size record page](../Database%20Internals/Images/Ch3-Figure-3-4-Fixed-Size-Record-Page.png)
*Figure 3-4 (book's original). The original (1972) B-Tree page layout: a flat concatenation of (key, value, pointer) triplets.*

![Slotted page](../Database%20Internals/Images/Ch3-Figure-3-5-Slotted-Page.png)
*Figure 3-5 (book's original). Slotted page: header, sorted pointer array, insertion-ordered cells, growing toward each other.*

```mermaid
flowchart TD
    subgraph Page["One page"]
        H[Header: metadata, flags, counts]
        P["Pointer array (sorted by key)"]
        C["Cells (physically in insertion order)"]
    end
    H --> P
    P -. slot 0 .-> C
    P -. slot 1 .-> C
    P -. slot 2 .-> C
```

![Offset and cell growth direction](../Database%20Internals/Images/Ch3-Figure-3-6-Offset-Cell-Growth.png)
*Figure 3-6 (book's original). Pointers grow from one end of the page, cells grow from the other.*

![Insert Tom then Leslie](../Database%20Internals/Images/Ch3-Figure-3-7-Random-Order-Insert.png)
*Figure 3-7 (book's original). "Tom" then "Leslie" inserted — cells stay in insertion order, pointers are re-sorted alphabetically.*

![Appending Ron](../Database%20Internals/Images/Ch3-Figure-3-8-Appending-Ron.png)
*Figure 3-8 (book's original). Inserting "Ron": new cell appended to free space, pointer array entries shifted to preserve key order.*

```mermaid
sequenceDiagram
    participant App
    participant Page
    App->>Page: Insert "Ron"
    Page->>Page: Append Ron's cell to free space (unordered)
    Page->>Page: Find Ron's alphabetical position in pointer array
    Page->>Page: Shift pointers after that position rightward
    Page->>Page: Insert new pointer to Ron's cell
    Note over Page: Cells never moved — only the pointer array changed
```

![Fragmented page and availability list](../Database%20Internals/Images/Ch3-Figure-3-9-Fragmented-Page.png)
*Figure 3-9 (book's original). A fragmented page with an availability list tracking freed segments.*

## Worked example — built directly in your vault
This chapter is the natural point to build the "cumulative toy B-Tree" artifact flagged as an open question since Chapter 1 — a slotted-page byte layout is concrete and testable. Held pending your answer to that open question (see "Questions" below), so it isn't built prematurely in the wrong shape.

## Real-world implementation guide
1. Next time you inspect a database's on-disk files (e.g., `pg_filedump` on a PostgreSQL page, or SQLite's own page format documentation), look specifically for the header → pointer array → cells structure this chapter describes — it's directly visible in both.
2. If you're designing any custom binary format (a cache file, a custom log format, a network protocol), apply the chapter's ordering rule directly: group fixed-size fields first, variable-size fields last, so fixed fields can use precomputed offsets.
3. If you're debugging a "why did this file-based cache get slower over time" issue, check whether the format supports in-place deletion/reclamation (an availability list) or whether every delete silently wastes space until a full rewrite — this is a common, checkable root cause.
4. If you're deciding whether to add checksums to a custom file format, apply the chapter's distinction precisely: per-page checksums for accidental-corruption detection (cheap, localizes damage) are a different requirement from cryptographic integrity verification (tamper detection) — don't let one stand in for the other.

Checklist for this week:
- [ ] Look up whether your primary database stores per-page checksums by default, and whether that default recently changed (see "What the source doesn't tell you" below).
- [ ] If you maintain any custom binary file format, check whether it groups fixed- before variable-size fields, and whether deletions reclaim space or just leak it.
- [ ] Note one place in your own systems where "checksum" and "security/tamper-detection" might currently be conflated, and correct the assumption if so.

## What the source doesn't tell you — community perspective (2025–2026)
- **PostgreSQL made data-page checksums default-on starting with PostgreSQL 18 (2025), a real shift from the book's 2019-era framing of checksumming as an opt-in, engine-specific design choice.** PostgreSQL 18 enables checksums by default for new clusters, and PostgreSQL 19 is reported to be moving toward making checksums effectively mandatory/universal — directly relevant to this chapter's "page checksums, computed and stored in the page header" discussion, since it shows how one major real engine's default actually changed years after the book's publication. [SQLite Internals, Postgres 19 Checksums (dev.to)](https://dev.to/soytuber/sqlite-internals-postgres-19-checksums-plcbmbasic-extension-35ll), [PostgreSQL: Feature Description — checksum on data pages](https://www.postgresql.org/about/featurematrix/detail/checksum-on-data-pages/)
- **SQLite deliberately does *not* add general-purpose page checksums outside of WAL mode, and its WAL checksum behavior has a sharp, non-obvious edge case.** A widely discussed 2025 post ("PSA: SQLite WAL checksums fail silently and may lose data") found that when a WAL checksum mismatch is detected, SQLite's documented behavior is to silently drop all *subsequent* frames in the WAL rather than raising an error — intentional, not a bug, but an easy assumption to get wrong if you expect "checksum failure" to always mean "loud failure." This is a concrete, current illustration of the book's own point that checksums only provide the specific guarantee you design them to provide, not a generic safety net. [PSA: SQLite WAL checksums fail silently and may lose data](https://avi.im/blag/2025/sqlite-wal-checksum/)
- **"Torn writes" remain an active, named problem in 2025 discussions, directly motivating the per-page checksum design this chapter describes.** Disks historically guarantee atomicity only at the (512-byte to 4 KB) sector level, while database pages are typically larger — a power failure mid-write can leave a page partially written (a torn write), which per-page checksums (plus recovery techniques like PostgreSQL's full-page images) are specifically designed to detect and recover from. [Torn Write Detection and Protection (2025)](https://transactional.blog/blog/2025-torn-writes)

## Deeper commentary — how this applies to your setup specifically
Same open item as the prior two chapters — I don't yet know which specific engines or custom formats you work with day to day. One genuinely useful exercise once you tell me: pick one file your own stack actually writes to disk (a database's data file, a custom cache, a log file) and I can walk through, concretely, which of this chapter's techniques (Pascal strings, flags, slotted pages, checksums) it does or doesn't use, and why that's a reasonable or risky choice for its workload.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to draw a slotted page from memory: header, sorted pointer array, insertion-ordered cells, growing toward each other.
- [ ] Be able to state the difference between a checksum/CRC (accidental corruption) and a cryptographic hash (tamper detection), and why one can't substitute for the other.
- [ ] Check whether your primary production database has page checksums enabled, and if it defaults to off, understand why you might want to turn it on.

## Questions / things to decide for your own vault
- Still open from Chapters 1–2: should a cumulative toy storage-engine implementation start now, using this chapter's slotted-page design as its first real on-disk artifact?
- Would you like a dedicated comparison note mapping this chapter's generic slotted-page model onto a specific real engine's actual page format (e.g., PostgreSQL's `PageHeaderData` + `ItemId` array, which maps almost one-to-one onto this chapter's header + pointer array + cells)?

## Practice
- Exercises: [[Chapter 3 - Exercises]] · Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]] · Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]] · Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch3` — see [[Database Internals - Flashcards]]

## Sources (external, beyond the original material)
- [SQLite Internals, Postgres 19 Checksums, & PL/CBMBASIC Extension (dev.to)](https://dev.to/soytuber/sqlite-internals-postgres-19-checksums-plcbmbasic-extension-35ll)
- [PostgreSQL: Feature Description — checksum on data pages](https://www.postgresql.org/about/featurematrix/detail/checksum-on-data-pages/)
- [PSA: SQLite WAL checksums fail silently and may lose data (2025)](https://avi.im/blag/2025/sqlite-wal-checksum/)
- [Torn Write Detection and Protection (2025)](https://transactional.blog/blog/2025-torn-writes)
- [Database Internals Ch. 3 — File Formats (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-3/)

## Footnotes
[^1]: Bhattacharjee, Abhishek, Daniel Lustig, and Margaret Martonosi. 2017. *Architectural and Operating System Support for Virtual Memory*. San Rafael, CA: Morgan & Claypool Publishers. Cited for the virtual-memory contrast that opens the chapter's motivation.
[^2]: Fowler, Martin. 2011. "The LMAX Architecture." Cited for mechanical-sympathy main-memory layout techniques (CPU cache lines, prefetching).
[^3]: Savard, John. 2005. "Floating-Point Formats." Cited for the IEEE 754 single-precision float representation (Figure 3-2).
[^4]: Silberschatz, Abraham, Henry F. Korth, and S. Sudarshan. 2010. *Database Systems Concepts* (6th Ed.). New York: McGraw-Hill. Cited for the slotted page / "page with slots" terminology.
[^5]: Ramakrishnan, Raghu, and Johannes Gehrke. 2002. *Database Management Systems* (3rd Ed.). New York: McGraw-Hill. Cited as an alternate source for the "slot directory" terminology.
[^6]: Koopman, Philip, Kevin R. Driscoll, and Brendan Hall. 2015. "Selection of Cyclic Redundancy Code and Checksum Algorithms to Ensure Critical Data Integrity." U.S. Department of Transportation Federal Aviation Administration. Cited for checksum computation methods (XOR, parity, summation).
[^7]: Stone, J., M. Greenwald, C. Partridge, and J. Hughes. 1998. "Performance of checksums and CRCs over real data." *IEEE/ACM Transactions on Networking* 6, no. 5 (October): 529-543. Cited for CRC burst-error detection and implementation (lookup tables, polynomial division).
[^8]: Bayer, R., and E. M. McCreight. 1972. "Organization and maintenance of large ordered indices." Cited again here as the source of the original fixed-size-triplet page layout (Figure 3-4), which the slotted page design improves on.

## Claude's pick — what I'd flag as most important
- The slotted page's core trick — indirection through a sorted pointer array so cells never need to physically move for reordering or deletion — is one of the most reused ideas in real database engines (PostgreSQL, SQLite); understanding it here pays off directly when reading real engine source or documentation later.
- The checksum-vs-cryptographic-hash distinction is a genuinely common real-world confusion worth internalizing precisely — "it has a checksum" is not a security claim, ever.
- The fixed-fields-before-variable-fields layout rule is a small, broadly reusable technique worth applying to any custom binary format you design, not just database pages.

## Related
- Previous: [[Chapter 2 - B-Tree Basics]]
- Next: [[Chapter 4 - Implementing B-Trees]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
