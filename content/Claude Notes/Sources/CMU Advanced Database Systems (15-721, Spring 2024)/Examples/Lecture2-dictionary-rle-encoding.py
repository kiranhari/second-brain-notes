"""
Lecture 2 - Data Formats and Encoding, Part 1
Toy, runnable reconstruction of the two encoding schemes the lecture spends the
most time on: dictionary encoding (unsorted and sorted) and run-length encoding
(RLE), plus a tiny bit-packing helper, chained together the way Parquet/ORC
chain dictionary coding -> RLE/bit-packing on the resulting integer codes
(lecture ~56:03-1:03:47).

Run directly: `python3 -I Lecture2-dictionary-rle-encoding.py`
No dependencies beyond the standard library.

shortcut: codes are stored as plain Python ints, not packed into real
fixed-width bitstrings on disk, and the dictionary is never spilled when it
exceeds a size threshold (per Parquet's real 1MB-dictionary fallback to PLAIN
encoding, lecture ~58:00-58:40). Upgrade if you need byte-accurate file output.
"""
from collections import OrderedDict


def dictionary_encode(column, sort_dictionary=False):
    """Replace each value with a small fixed-length integer code.

    Mirrors the lecture's description (~56:43-57:19): build a dictionary of
    distinct values, then store each column value as its dictionary code.
    Optionally sort the dictionary first (lecture ~57:43: "we can also
    optionally sort the values in the dictionary and that'll help us get some
    additional benefits for doing compression").
    """
    distinct = list(OrderedDict.fromkeys(column))  # first-seen order
    if sort_dictionary:
        distinct = sorted(distinct)
    code_of = {v: i for i, v in enumerate(distinct)}
    codes = [code_of[v] for v in column]
    return distinct, codes


def rle_encode(codes, min_run=1):
    """Collapse consecutive repeated codes into (value, run_length) pairs.

    `min_run` reproduces the lecture's point that formats only bother with RLE
    above a threshold: ORC triggers RLE at 3+ repeats, Parquet requires 8+
    (lecture ~56:12-56:28, ~1:02:56-1:03:03). Runs shorter than the threshold
    are emitted as individual (value, 1) entries, same as "falling back to
    plain" for that stretch.
    """
    if not codes:
        return []
    runs = []
    cur, count = codes[0], 1
    for c in codes[1:]:
        if c == cur:
            count += 1
        else:
            runs.extend(_emit_run(cur, count, min_run))
            cur, count = c, 1
    runs.extend(_emit_run(cur, count, min_run))
    return runs


def _emit_run(value, count, min_run):
    if count >= min_run:
        return [(value, count)]
    return [(value, 1)] * count


def rle_decode(runs):
    out = []
    for value, count in runs:
        out.extend([value] * count)
    return out


def bit_pack_width(max_code):
    """Minimum number of bits needed to represent 0..max_code (lecture
    ~1:02:34-1:02:49: dictionary codes don't need a full 32 bits if the
    domain is small, e.g. codes 0-20 only need 5 bits, not 32)."""
    if max_code <= 0:
        return 1
    width = 0
    while (1 << width) <= max_code:
        width += 1
    return width


def encode_column(column, sort_dictionary=False, rle_min_run=8):
    """Full chain: dictionary-encode, then RLE the codes, then report the
    bit-packed width those codes would need. Matches the lecture's pipeline:
    dictionary coding first, then additional compression (RLE / bit packing /
    frame-of-reference) applied on top of the resulting integer codes
    (~1:01:06-1:01:38, ~1:02:41-1:02:56)."""
    dictionary, codes = dictionary_encode(column, sort_dictionary)
    runs = rle_encode(codes, min_run=rle_min_run)
    width = bit_pack_width(max(codes) if codes else 0)
    return {
        "dictionary": dictionary,
        "codes": codes,
        "rle_runs": runs,
        "bits_per_code": width,
        "original_values": len(column),
        "distinct_values": len(dictionary),
        "rle_entries": len(runs),
    }


def decode_column(result):
    codes = rle_decode(result["rle_runs"])
    return [result["dictionary"][c] for c in codes]


if __name__ == "__main__":
    # The lecture's own running example (~59:12-1:00:49): a name column with
    # heavy repetition of "Andy".
    column = ["William", "Andy", "Andy", "Andy", "Andy", "Boris", "Andy", "Andy"]

    print("=== Unsorted dictionary (lecture's default walk-through) ===")
    result_unsorted = encode_column(column, sort_dictionary=False, rle_min_run=1)
    print("dictionary:", result_unsorted["dictionary"])
    print("codes:     ", result_unsorted["codes"])
    print("rle runs:  ", result_unsorted["rle_runs"])
    print("bits/code: ", result_unsorted["bits_per_code"])

    print("\n=== Sorted dictionary (lecture ~57:43: optional sort) ===")
    result_sorted = encode_column(column, sort_dictionary=True, rle_min_run=1)
    print("dictionary:", result_sorted["dictionary"])
    print("codes:     ", result_sorted["codes"])
    print("rle runs:  ", result_sorted["rle_runs"])

    # Self-check: round-trip must reproduce the original column exactly.
    for name, result in [("unsorted", result_unsorted), ("sorted", result_sorted)]:
        assert decode_column(result) == column, f"{name} round-trip failed!"
    print("\nRound-trip assertion passed for both dictionaries.")

    # Threshold demo: ORC-style (min_run=3) vs Parquet-style (min_run=8) on a
    # run of four repeated codes, matching the lecture's claim that Parquet's
    # RLE "doesn't have a big win" for runs shorter than 8 (~1:17:52-1:18:07).
    four_run_codes = [0, 1, 1, 1, 1, 2]
    print("\n=== RLE threshold comparison on a run of four repeats ===")
    print("ORC-style (min_run=3):    ", rle_encode(four_run_codes, min_run=3))
    print("Parquet-style (min_run=8):", rle_encode(four_run_codes, min_run=8))
