# Worked Example — Slotted Page Layout (Lecture 3)

Companion artifact to [[Lecture 3 - Database Storage Files Pages Tuples]], §9. A demo, not a production implementation.

## 1. Page struct layout (4KB page, pseudocode)

```c
// Fixed page size for this example
#define PAGE_SIZE 4096

struct PageHeader {
    uint32_t checksum;       // detect on-disk corruption
    uint16_t page_size;      // = PAGE_SIZE
    uint16_t version;        // layout/software version
    uint16_t num_slots;      // how many slots currently used
    uint16_t free_space_ptr; // offset where tuple data currently starts (grows downward from PAGE_SIZE)
};

// Slot array entry — one per tuple, grows downward from just after the header
struct Slot {
    uint16_t offset; // byte offset within the page where this tuple's data starts
    uint16_t length; // length of this tuple's data in bytes; 0 = deleted/tombstoned slot
};

// Page memory layout, byte 0 .. PAGE_SIZE-1:
//   [0 .. sizeof(PageHeader))                  -> PageHeader
//   [sizeof(PageHeader) .. sizeof(PageHeader) + num_slots*sizeof(Slot)) -> Slot array (grows DOWN as slots added)
//   ... free space in the middle ...
//   [free_space_ptr .. PAGE_SIZE)               -> actual tuple bytes (grows UP from the bottom as tuples added)
```

## 2. Resolving a Record ID to bytes

Given `RID = (page_id, slot_num)`:

```c
Page* page = buffer_pool_get_page(page_id);     // Lecture 4 territory — assume we already have it in memory
Slot*  slot_array = (Slot*)(page->data + sizeof(PageHeader));
Slot   target      = slot_array[slot_num];

if (target.length == 0) {
    // tombstoned / deleted — tuple no longer exists
} else {
    uint8_t* tuple_bytes = page->data + target.offset;
    // interpret tuple_bytes using the table's catalog schema
}
```

This is the "simple arithmetic" the lecture describes at ~36:47 and ~55:13 — no computation beyond offset lookup and pointer cast, resolved at read time.

## 3. Insert → Delete → Compact trace (matches Lecture 3 §9 narrative at 44:43–49:29)

Start: empty page. `num_slots = 0`, `free_space_ptr = 4096`.

**Insert tuple A (100 bytes), tuple B (80 bytes), tuple C (120 bytes):**

| Step | num_slots | free_space_ptr | Slot array | Tuple data region |
|---|---|---|---|---|
| after insert A | 1 | 3996 | slot0=(3996,100) | A at [3996,4096) |
| after insert B | 2 | 3916 | slot0=(3996,100), slot1=(3916,80) | B at [3916,3996), A at [3996,4096) |
| after insert C | 3 | 3796 | slot0, slot1, slot2=(3796,120) | C,B,A packed upward from bottom |

**Delete tuple B (slot1):**
- Naive version: data for B still physically sits at [3916,3996) — we just mark `slot1.length = 0` (tombstone). No other slot changes. `num_slots` stays 3 (slot1 is just dead).
- Any Record ID elsewhere in the system that points at `(page_id, 1)` immediately knows (via `length==0`) that tuple is gone — no cascading updates needed anywhere else.

**Compact (reclaim B's gap), per lecture's "move tuple 4 to tuple 2's spot" example:**
- Move C's bytes from [3796,3916) up to occupy B's old slot [3916,3996) — wait, more precisely: shift C's 120 bytes to start at offset 3916 instead of 3796, eliminating the 80-byte gap left by B.
- Update **only** `slot2.offset` from 3796 → 3916. `slot2.length` unchanged at 120.
- `free_space_ptr` updates from 3796 → 3916 (80 bytes of space reclaimed for new inserts).
- **Nothing else in the system changes.** Any index entry or external reference holding RID `(page_id, 2)` still resolves correctly — it never stored C's raw byte offset, only its slot number — confirming the lecture's claim (49:15–49:27) that the "blast radius" of this reorganization is confined to this one page's slot array.

## Self-check
- shortcut: this example ignores page-header checksum recomputation after compaction and ignores concurrency (two threads compacting the same page at once) — both are real production concerns, deferred to the concurrency-control unit later in the course.
- Invariant to verify understanding: after any compact operation, `free_space_ptr` must equal the offset of whichever occupied tuple currently sits lowest in the page (i.e. closest to the header). After the compact step above, C is the only remaining tuple and its new offset is 3916 — so `free_space_ptr == 3916` is the correct post-compaction value. If you implement this for real, write a unit test asserting that invariant holds after every compact operation.
