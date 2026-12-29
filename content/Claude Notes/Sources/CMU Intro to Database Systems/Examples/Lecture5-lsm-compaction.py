"""
Lecture 5 worked example — Log-Structured Database Storage (CMU 15-445/645, Fall 2025)

A minimal, single-process simulation of:
  1. Sort-merge compaction of two SS-tables (lecture whiteboard example, ~47:40-49:55).
  2. A toy leveled-compaction driver: mem-table flushes land in Level 0 with
     overlapping key ranges; compacting Level 0 -> Level 1 produces non-overlapping
     ranges (~50:51-53:04).

This is deliberately NOT a real storage engine: no file I/O, no Bloom filters,
no concurrency, no durability/WAL. It exists purely to make the merge/discard
logic and the "overlapping vs non-overlapping key ranges" property visible
and testable, matching the lecture's own whiteboard abstraction level.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Record:
    key: int
    value: Optional[str]  # None means tombstone (a delete)
    is_delete: bool = False


class SSTable:
    """An immutable, sorted-by-key SS-table. `newer` SS-tables win on key conflicts."""

    def __init__(self, records: list[Record], generation: int):
        # generation: higher = newer, matching the lecture's newest-to-oldest ordering.
        self.records = sorted(records, key=lambda r: r.key)
        self.generation = generation

    def key_range(self) -> tuple[int, int]:
        return self.records[0].key, self.records[-1].key

    def overlaps(self, other: "SSTable") -> bool:
        a_lo, a_hi = self.key_range()
        b_lo, b_hi = other.key_range()
        return a_lo <= b_hi and b_lo <= a_hi


def compact(tables: list[SSTable]) -> SSTable:
    """
    Sort-merge compaction: merge N SS-tables, keeping only the newest record
    for each key. Mirrors the lecture's two-cursor walk, generalized to N tables.
    """
    # Flatten, then for each key keep only the record from the highest generation.
    best: dict[int, Record] = {}
    gen_of_key: dict[int, int] = {}
    for table in tables:
        for rec in table.records:
            if rec.key not in gen_of_key or table.generation > gen_of_key[rec.key]:
                best[rec.key] = rec
                gen_of_key[rec.key] = table.generation
    merged_records = sorted(best.values(), key=lambda r: r.key)
    new_generation = max(t.generation for t in tables)
    return SSTable(merged_records, generation=new_generation)


def compact_drop_tombstones(tables: list[SSTable]) -> SSTable:
    """Same as compact(), but also physically drops tombstones (as a final/bottom-level
    compaction would, once no older SS-table could still reference the deleted key)."""
    merged = compact(tables)
    merged.records = [r for r in merged.records if not r.is_delete]
    return merged


def self_check() -> None:
    # --- Lecture's own sort-merge example (~47:40-49:55) ---
    # Newer SS-table (generation 2): delete 100, put 101=A1, put 102=B1, put 103=X
    newer = SSTable(
        [
            Record(100, None, is_delete=True),
            Record(101, "A1"),
            Record(102, "B1"),
            Record(103, "X"),
        ],
        generation=2,
    )
    # Older SS-table (generation 1): put 101=A0, put 102=B0, delete 103, put 104=Y
    older = SSTable(
        [
            Record(101, "A0"),
            Record(102, "B0"),
            Record(103, None, is_delete=True),
            Record(104, "Y"),
        ],
        generation=1,
    )

    merged = compact([newer, older])
    merged_map = {r.key: (r.value, r.is_delete) for r in merged.records}

    assert merged_map[100] == (None, True), "key 100's delete (only in newer) must survive"
    assert merged_map[101] == ("A1", False), "newer put for 101 must win over older put"
    assert merged_map[102] == ("B1", False), "newer put for 102 must win over older put"
    assert merged_map[103] == ("X", False), "newer put for 103 must win over older delete"
    assert merged_map[104] == ("Y", False), "key only in older table must still appear"
    print("Sort-merge compaction matches the lecture's worked example. OK.")

    # --- Leveled compaction: Level 0 (overlapping) -> Level 1 (non-overlapping) ---
    l0_a = SSTable([Record(k, f"a{k}") for k in [1, 5, 10, 18]], generation=3)   # A-R-ish
    l0_b = SSTable([Record(k, f"b{k}") for k in [5, 9, 15, 20]], generation=2)   # E-T-ish
    l0_c = SSTable([Record(k, f"c{k}") for k in [2, 8, 17, 20]], generation=1)   # B-Q-ish

    assert l0_a.overlaps(l0_b) and l0_b.overlaps(l0_c), "Level 0 ranges are expected to overlap"

    # Compact all of Level 0 down into two non-overlapping Level 1 SS-tables,
    # splitting the merged key space in half (toy policy; real systems size-bound this).
    merged_l0 = compact([l0_a, l0_b, l0_c])
    keys = [r.key for r in merged_l0.records]
    mid = len(keys) // 2
    low_keys, high_keys = set(keys[:mid]), set(keys[mid:])

    l1_low = SSTable([r for r in merged_l0.records if r.key in low_keys], generation=merged_l0.generation)
    l1_high = SSTable([r for r in merged_l0.records if r.key in high_keys], generation=merged_l0.generation)

    assert not l1_low.overlaps(l1_high), "Level 1 SS-tables must have non-overlapping key ranges"
    print(f"Level 1 ranges after compaction: {l1_low.key_range()} and {l1_high.key_range()} -- non-overlapping. OK.")


if __name__ == "__main__":
    self_check()
