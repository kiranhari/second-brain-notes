"""
Lecture 4 worked example — Iterator (Volcano) model vs. vectorized model, toy demo.

Demonstrates, on a tiny in-memory "table" of (key) integers, the structural difference
the lecture draws between:
  1. The iterator/Volcano model: next() returns ONE tuple at a time, control flow and
     data flow are mixed (calling next() on a parent implicitly calls next() on its child).
  2. The vectorized model: next() (here, get_batch()) returns a BATCH of tuples (a Python
     list standing in for a columnar "Vector") plus a selection vector of surviving offsets,
     so a filtered-out row is never physically removed/copied — only its offset is dropped
     from the selection vector, matching what the lecture calls "zero-copy" filtering.

Query modeled: SELECT key FROM t WHERE key > 3 AND key < 8

shortcut: single-threaded, single-column, no SIMD — this is for seeing the call-count/
shape difference only, not for benchmarking real throughput. Upgrade: add real numpy
vectors + an actual SIMD-friendly compare if you want real timing numbers.
"""
from dataclasses import dataclass, field

DATA = list(range(20))  # table t: keys 0..19
LOW, HIGH = 3, 8
BATCH_SIZE = 4


# ---------------------------------------------------------------------------
# 1. Iterator / Volcano model: one next() call == one tuple, calls counted.
# ---------------------------------------------------------------------------
class ScanIter:
    def __init__(self, data):
        self.data = data
        self.i = 0
        self.calls = 0

    def next(self):
        self.calls += 1
        if self.i >= len(self.data):
            return None  # EOF marker
        v = self.data[self.i]
        self.i += 1
        return v


class FilterIter:
    def __init__(self, child, low, high):
        self.child = child
        self.low, self.high = low, high
        self.calls = 0

    def next(self):
        self.calls += 1
        while True:
            t = self.child.next()
            if t is None:
                return None
            if self.low < t < self.high:
                return t  # only surviving tuples ever get sent up — matches the lecture


def run_iterator_model():
    scan = ScanIter(DATA)
    filt = FilterIter(scan, LOW, HIGH)
    out = []
    while True:
        t = filt.next()
        if t is None:
            break
        out.append(t)
    return out, filt.calls, scan.calls


# ---------------------------------------------------------------------------
# 2. Vectorized model: next() returns a batch + a selection vector (offsets kept).
# ---------------------------------------------------------------------------
@dataclass
class Batch:
    values: list
    sel: list = field(default_factory=list)  # selection vector: surviving offsets


class ScanVec:
    def __init__(self, data, batch_size):
        self.data = data
        self.batch_size = batch_size
        self.i = 0
        self.calls = 0

    def next_batch(self):
        self.calls += 1
        if self.i >= len(self.data):
            return None
        chunk = self.data[self.i:self.i + self.batch_size]
        self.i += len(chunk)
        return Batch(values=chunk, sel=list(range(len(chunk))))


class FilterVec:
    def __init__(self, child, low, high):
        self.child = child
        self.low, self.high = low, high
        self.calls = 0

    def next_batch(self):
        self.calls += 1
        batch = self.child.next_batch()
        if batch is None:
            return None
        # Zero-copy: rebuild the selection vector from offsets that already passed
        # upstream, never copy `values` itself (matches lecture's "don't resize/
        # reallocate between steps" point).
        batch.sel = [off for off in batch.sel if self.low < batch.values[off] < self.high]
        return batch


def run_vectorized_model():
    scan = ScanVec(DATA, BATCH_SIZE)
    filt = FilterVec(scan, LOW, HIGH)
    out = []
    while True:
        batch = filt.next_batch()
        if batch is None:
            break
        out.extend(batch.values[off] for off in batch.sel)
    return out, filt.calls, scan.calls


if __name__ == "__main__":
    iter_out, iter_filter_calls, iter_scan_calls = run_iterator_model()
    vec_out, vec_filter_calls, vec_scan_calls = run_vectorized_model()

    expected = [k for k in DATA if LOW < k < HIGH]

    # self-check: both models must produce the same logical result
    assert iter_out == expected, f"iterator model wrong: {iter_out} != {expected}"
    assert vec_out == expected, f"vectorized model wrong: {vec_out} != {expected}"

    print(f"Expected result:            {expected}")
    print(f"Iterator model result:      {iter_out}")
    print(f"Vectorized model result:    {vec_out}")
    print()
    print(f"Iterator model:   {iter_filter_calls} FilterIter.next() calls, "
          f"{iter_scan_calls} ScanIter.next() calls  (one call per tuple, {len(DATA)} tuples)")
    print(f"Vectorized model: {vec_filter_calls} FilterVec.next_batch() calls, "
          f"{vec_scan_calls} ScanVec.next_batch() calls  "
          f"(one call per batch of {BATCH_SIZE}, ceil({len(DATA)}/{BATCH_SIZE}) batches)")
    print()
    print("This is the lecture's core claim made concrete: the iterator model pays one")
    print("function-call ('next') per tuple on every operator in the pipeline; the")
    print("vectorized model amortizes that call cost over a whole batch, and represents")
    print("filtered-out rows via a selection vector instead of copying surviving rows")
    print("into a new buffer.")
