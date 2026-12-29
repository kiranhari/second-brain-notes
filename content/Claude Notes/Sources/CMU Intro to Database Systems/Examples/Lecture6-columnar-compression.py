"""
Lecture 6 - Column-Store Databases: toy columnar compression schemes.

Implements, in-memory only (no real pages/files/dictionaries-on-disk), the
four core compression techniques walked through on the whiteboard:
  - Run-length encoding (RLE)
  - Bit-packing with a patch table for outliers ("mostly encoding")
  - Bitmap encoding
  - Delta encoding (+ composed with RLE)

Each scheme exposes compress()/decompress() and is verified lossless via
assert-based self-checks, matching the lecture's "lossless only" requirement.
"""

from typing import List, Tuple, Dict


# ---------------------------------------------------------------------------
# 1. Run-length encoding
# ---------------------------------------------------------------------------
def rle_compress(values: List) -> List[Tuple]:
    """Return list of (value, start_offset, run_length)."""
    if not values:
        return []
    out = []
    cur = values[0]
    start = 0
    for i in range(1, len(values)):
        if values[i] != cur:
            out.append((cur, start, i - start))
            cur = values[i]
            start = i
    out.append((cur, start, len(values) - start))
    return out


def rle_decompress(runs: List[Tuple]) -> List:
    out = []
    for value, _start, length in runs:
        out.extend([value] * length)
    return out


# ---------------------------------------------------------------------------
# 2. Bit-packing with a patch table ("mostly encoding")
# ---------------------------------------------------------------------------
def bitpack_compress(values: List[int], packed_bits: int = 8) -> Dict:
    """
    Pack values into `packed_bits`-wide slots. Any value that doesn't fit
    gets a sentinel (all-ones at that width) and a side "patch table" entry.
    """
    sentinel = (1 << packed_bits) - 1
    max_fit = sentinel - 1  # reserve sentinel value itself
    packed = []
    patch_table: Dict[int, int] = {}
    for offset, v in enumerate(values):
        if v <= max_fit:
            packed.append(v)
        else:
            packed.append(sentinel)
            patch_table[offset] = v
    return {"packed": packed, "patch_table": patch_table, "bits": packed_bits}


def bitpack_decompress(blob: Dict) -> List[int]:
    sentinel = (1 << blob["bits"]) - 1
    out = []
    for offset, v in enumerate(blob["packed"]):
        if v == sentinel and offset in blob["patch_table"]:
            out.append(blob["patch_table"][offset])
        else:
            out.append(v)
    return out


# ---------------------------------------------------------------------------
# 3. Bitmap encoding
# ---------------------------------------------------------------------------
def bitmap_compress(values: List) -> Dict:
    """One bitmap (list of 0/1) per distinct value."""
    distinct = sorted(set(values), key=lambda v: str(v))
    bitmaps = {val: [1 if v == val else 0 for v in values] for val in distinct}
    return {"bitmaps": bitmaps, "n": len(values)}


def bitmap_decompress(blob: Dict) -> List:
    out = [None] * blob["n"]
    for val, bits in blob["bitmaps"].items():
        for i, b in enumerate(bits):
            if b:
                out[i] = val
    return out


def bitmap_count(blob: Dict, value) -> int:
    """Fast aggregate: count occurrences of `value` via its bitmap only."""
    return sum(blob["bitmaps"].get(value, []))


# ---------------------------------------------------------------------------
# 4. Delta encoding (optionally composed with RLE on the deltas)
# ---------------------------------------------------------------------------
def delta_compress(values: List[int]) -> Dict:
    if not values:
        return {"base": None, "deltas": []}
    base = values[0]
    deltas = [values[i] - values[i - 1] for i in range(1, len(values))]
    return {"base": base, "deltas": deltas}


def delta_decompress(blob: Dict) -> List[int]:
    if blob["base"] is None:
        return []
    out = [blob["base"]]
    for d in blob["deltas"]:
        out.append(out[-1] + d)
    return out


def delta_then_rle_compress(values: List[int]) -> Dict:
    d = delta_compress(values)
    runs = rle_compress(d["deltas"])
    return {"base": d["base"], "delta_runs": runs}


def delta_then_rle_decompress(blob: Dict) -> List[int]:
    if blob["base"] is None:
        return []
    deltas = rle_decompress(blob["delta_runs"])
    out = [blob["base"]]
    for d in deltas:
        out.append(out[-1] + d)
    return out


# ---------------------------------------------------------------------------
# Self-checks (shortcut: toy in-memory model, no real page/file I/O or
# order-preserving dictionary encoding; upgrade if this needs to touch an
# actual Parquet/ORC-like on-disk format)
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # RLE on the lecture's is_dead example: sorted -> compresses well
    is_dead_sorted = ["no", "no", "no", "yes", "yes", "yes", "yes"]
    runs = rle_compress(is_dead_sorted)
    assert rle_decompress(runs) == is_dead_sorted
    assert len(runs) < len(is_dead_sorted), "sorted RLE should shrink"

    # RLE on an UNSORTED version -> can balloon, as the lecture warns
    is_dead_unsorted = ["no", "yes", "no", "yes", "no", "yes", "no"]
    runs_bad = rle_compress(is_dead_unsorted)
    assert rle_decompress(runs_bad) == is_dead_unsorted
    assert len(runs_bad) >= len(is_dead_unsorted) - 1, \
        "worst-case alternating input should NOT shrink via RLE"

    # Bit-packing + patching: ages mostly small, one huge outlier
    ages = [25, 30, 42, 19, 999999, 50]
    packed = bitpack_compress(ages, packed_bits=8)
    assert bitpack_decompress(packed) == ages
    assert 4 in packed["patch_table"]  # the 999999 outlier at offset 4

    # Bitmap encoding + fast aggregate count
    flags = ["no", "no", "yes", "no", "yes", "yes"]
    bm = bitmap_compress(flags)
    assert bitmap_decompress(bm) == flags
    assert bitmap_count(bm, "yes") == 3
    assert bitmap_count(bm, "no") == 3

    # Delta encoding on near-monotonic timestamps, then composed with RLE
    timestamps = [100, 101, 102, 103, 103, 104]
    d = delta_compress(timestamps)
    assert delta_decompress(d) == timestamps

    composed = delta_then_rle_compress(timestamps)
    assert delta_then_rle_decompress(composed) == timestamps
    # composed representation should be no larger than plain delta's deltas list
    assert len(composed["delta_runs"]) <= len(d["deltas"])

    print("All columnar compression round-trips verified lossless.")
    print(f"RLE (sorted):    {len(is_dead_sorted)} values -> {len(runs)} runs")
    print(f"RLE (unsorted):  {len(is_dead_unsorted)} values -> {len(runs_bad)} runs (no win)")
    print(f"Bit-pack+patch:  {len(ages)} values, {len(packed['patch_table'])} patched outlier(s)")
    print(f"Bitmap count:    yes={bitmap_count(bm, 'yes')} no={bitmap_count(bm, 'no')}")
    print(f"Delta+RLE:       {len(timestamps)} values -> base={composed['base']}, "
          f"{len(composed['delta_runs'])} delta-run(s)")
