"""
Lecture 12 — Row-oriented/text vs. columnar/binary wire-protocol serialization,
reproducing (in miniature) the lecture's core finding: materializing rows and
text-encoding them costs real, measurable time and space versus sending
columnar, binary-packed batches directly (the Arrow/ADBC-style approach).

shortcut: this models only serialization/deserialization cost, not actual
network transfer, compression, or the row/column impedance mismatch on a
real client API (e.g. JDBC's result.next()/getInt() pattern) — it isolates
just the encoding choice the lecture's Sections 9, 13, and 14 describe.
Upgrade: add a simulated network-latency parameter (time.sleep per chunk)
to also reproduce the lecture's Section 17 compression-crossover finding.
"""
import random
import struct
import time

random.seed(12)


def make_columnar_dataset(num_rows):
    """A 'server-side' result set already stored as separate columns."""
    ids = [i for i in range(num_rows)]
    values = [round(random.uniform(0, 1000), 3) for _ in range(num_rows)]
    names = [f"item_{i % 500:04d}" for i in range(num_rows)]  # fixed 9-char width
    return {"id": ids, "value": values, "name": names}


def serialize_row_oriented_text(columns):
    """Naive ODBC/JDBC-heritage path: materialize rows, text-encode every
    field, length-prefix each field (Sections 9 + 13 + 14, option 1)."""
    num_rows = len(columns["id"])
    out = bytearray()
    for i in range(num_rows):
        for col in ("id", "value", "name"):
            field_text = str(columns[col][i]).encode("ascii")
            out += len(field_text).to_bytes(2, "little")
            out += field_text
    return bytes(out)


def deserialize_row_oriented_text(blob):
    rows = []
    pos = 0
    row = []
    while pos < len(blob):
        length = int.from_bytes(blob[pos:pos + 2], "little")
        pos += 2
        field = blob[pos:pos + length].decode("ascii")
        pos += length
        row.append(field)
        if len(row) == 3:
            rows.append(tuple(row))
            row = []
    return rows


def serialize_columnar_binary(columns):
    """Arrow/ADBC-style path: pack each column directly as fixed-width
    binary, no text conversion, no row materialization (Section 9 + 10)."""
    num_rows = len(columns["id"])
    out = bytearray()
    out += struct.pack(f"<{num_rows}q", *columns["id"])          # int64 column
    out += struct.pack(f"<{num_rows}d", *columns["value"])        # float64 column
    for name in columns["name"]:
        out += name.encode("ascii").ljust(9, b"\x00")             # fixed-width string column
    return bytes(out)


def deserialize_columnar_binary(blob, num_rows):
    pos = 0
    ids = struct.unpack_from(f"<{num_rows}q", blob, pos)
    pos += 8 * num_rows
    values = struct.unpack_from(f"<{num_rows}d", blob, pos)
    pos += 8 * num_rows
    names = []
    for i in range(num_rows):
        chunk = blob[pos:pos + 9]
        names.append(chunk.rstrip(b"\x00").decode("ascii"))
        pos += 9
    return {"id": ids, "value": values, "name": names}


def benchmark(num_rows):
    columns = make_columnar_dataset(num_rows)

    t0 = time.perf_counter()
    text_blob = serialize_row_oriented_text(columns)
    _ = deserialize_row_oriented_text(text_blob)
    text_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    bin_blob = serialize_columnar_binary(columns)
    _ = deserialize_columnar_binary(bin_blob, num_rows)
    bin_time = time.perf_counter() - t0

    return len(text_blob), len(bin_blob), text_time, bin_time


def self_check():
    # Note: at small row counts, naive text encoding can actually be *smaller*
    # than fixed-width binary (e.g. a 2-digit int costs 3 text bytes vs. 8
    # binary bytes) — this mirrors the lecture's own finding (Section 15) that
    # MonetDB's text protocol was competitive, even faster, than some binary
    # ones, because raw size isn't the only cost. What the lecture's benchmarks
    # (Sections 15-18) consistently show instead is serialize+deserialize
    # *time*: per-value text conversion and length-prefix bookkeeping cost more
    # CPU per row than struct-packing whole columns at once, and that gap
    # should widen as row count grows.
    for n in (500, 5000, 20000):
        text_size, bin_size, text_time, bin_time = benchmark(n)
        print(f"rows={n:>6}  text: {text_size:>8}B {text_time*1000:7.2f}ms   "
              f"binary: {bin_size:>8}B {bin_time*1000:7.2f}ms")
        assert bin_time < text_time, (
            "Expected columnar binary (de)serialization to be faster than "
            "row-oriented text (de)serialization — if this fails, check "
            "whether per-row Python-level overhead changed."
        )
    print("Self-check passed: columnar/binary encoding beat row-oriented/text "
          "encoding on (de)serialization time at every scale tested.")


if __name__ == "__main__":
    self_check()
