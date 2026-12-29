"""
Lecture 13 worked example - iterator (Volcano) model vs. vectorized (batch) model.

Mirrors the lecture's own query-plan walkthrough (Chapter 5/6 of the transcript):

    Projection(HashJoin(Scan(R), Scan(S)))   with join R.id = S.rid
                                               and filter S.val > 100

Mode 1 ("row-at-a-time"): every operator implements open()/next()/close() and
returns exactly one tuple per call, exactly as the lecture describes the
Volcano/iterator model's next() contract. Pipeline 1 (scan R, build the hash
table) is a pipeline breaker: it must fully drain before pipeline 2 (scan S,
probe, filter, project) starts, matching the lecture's trace.

Mode 2 ("vectorized"): the same plan, same data, but next() returns a BATCH
of tuples at a time (default batch size 4 here, deliberately small so the
effect is visible on a tiny dataset). This is the lecture's point that
vectorization collapses to the iterator model when batch size == 1.

Both modes print every next()/next_batch() call as it happens, so you can see
pipeline 1 draining completely before pipeline 2 ever starts, and both
produce an identical final result. A call-count comparison is printed at the
end along with an assert-based self-check that both modes agree.

shortcut: single-threaded, no record IDs, no real hash-table collision
handling (uses a plain dict). Upgrade to a real engine (Project 3-style) for
concurrent/parallel execution (c.f. "next lecture" in the note) or non-trivial
join keys.
"""

from __future__ import annotations

from typing import Iterator


# ---------------------------------------------------------------------------
# Sample data, matching the lecture's R (build side) / S (probe side) framing
# ---------------------------------------------------------------------------

TABLE_R = [
    {"id": 1, "name": "andy"},
    {"id": 2, "name": "dana"},
    {"id": 3, "name": "ren"},
]

TABLE_S = [
    {"rid": 1, "val": 999},   # matches R.id=1, filtered out (val <= 100? no, 999>100 passes)
    {"rid": 2, "val": 50},    # matches R.id=2, filtered out (50 <= 100)
    {"rid": 3, "val": 250},   # matches R.id=3, passes
    {"rid": 9, "val": 500},   # no match in R, dropped by the join
]


# ---------------------------------------------------------------------------
# Mode 1: Iterator (Volcano) model -- one tuple per next() call
# ---------------------------------------------------------------------------

class RowScan:
    """Leaf operator: next() emits one tuple at a time from a table."""

    def __init__(self, name: str, table: list[dict], call_log: list[str]):
        self.name = name
        self.table = table
        self.call_log = call_log
        self._it: Iterator[dict] | None = None

    def open(self) -> None:
        self._it = iter(self.table)

    def next(self) -> dict | None:
        self.call_log.append(f"{self.name}.next()")
        return next(self._it, None)

    def close(self) -> None:
        self._it = None


class RowHashJoin:
    """
    Pipeline breaker: fully drains the build side (left/R) into a hash table
    before ever calling next() on the probe side (right/S) -- exactly the
    lecture's pipeline-1-then-pipeline-2 behavior.
    """

    def __init__(self, build: RowScan, probe: RowScan, call_log: list[str]):
        self.build = build
        self.probe = probe
        self.call_log = call_log
        self._hash_table: dict[int, dict] = {}
        self._pending: Iterator[dict] | None = None

    def open(self) -> None:
        self.call_log.append("HashJoin.open() -- pipeline 1: build hash table")
        self.build.open()
        while True:
            row = self.build.next()
            if row is None:
                break
            self._hash_table[row["id"]] = row
        self.build.close()
        self.call_log.append(
            f"HashJoin: hash table built ({len(self._hash_table)} entries) -- pipeline breaker cleared"
        )
        self.call_log.append("HashJoin: pipeline 2 starting")
        self.probe.open()
        self._pending = self._probe_gen()

    def _probe_gen(self) -> Iterator[dict]:
        while True:
            s_row = self.probe.next()
            if s_row is None:
                return
            match = self._hash_table.get(s_row["rid"])
            if match is not None:
                yield {**match, **s_row}

    def next(self) -> dict | None:
        self.call_log.append("HashJoin.next()")
        assert self._pending is not None, "open() must run before next()"
        return next(self._pending, None)

    def close(self) -> None:
        self.probe.close()


class RowFilter:
    """next() pulls from its child until it finds a tuple matching the predicate."""

    def __init__(self, child, predicate, call_log: list[str]):
        self.child = child
        self.predicate = predicate
        self.call_log = call_log

    def open(self) -> None:
        self.child.open()

    def next(self) -> dict | None:
        self.call_log.append("Filter.next()")
        while True:
            row = self.child.next()
            if row is None:
                return None
            if self.predicate(row):
                return row

    def close(self) -> None:
        self.child.close()


class RowProjection:
    def __init__(self, child, columns: list[str], call_log: list[str]):
        self.child = child
        self.columns = columns
        self.call_log = call_log

    def open(self) -> None:
        self.child.open()

    def next(self) -> dict | None:
        self.call_log.append("Projection.next()")
        row = self.child.next()
        if row is None:
            return None
        return {c: row[c] for c in self.columns}

    def close(self) -> None:
        self.child.close()


def run_iterator_model() -> tuple[list[dict], list[str]]:
    call_log: list[str] = []
    scan_r = RowScan("ScanR", TABLE_R, call_log)
    scan_s = RowScan("ScanS", TABLE_S, call_log)
    join = RowHashJoin(scan_r, scan_s, call_log)
    filt = RowFilter(join, lambda r: r["val"] > 100, call_log)
    proj = RowProjection(filt, ["name", "val"], call_log)

    proj.open()
    results = []
    while True:
        row = proj.next()
        if row is None:
            break
        results.append(row)
    proj.close()
    return results, call_log


# ---------------------------------------------------------------------------
# Mode 2: Vectorized (batch) model -- next_batch() returns up to N tuples
# ---------------------------------------------------------------------------

BATCH_SIZE = 4


def batches(table: list[dict], size: int) -> Iterator[list[dict]]:
    for i in range(0, len(table), size):
        yield table[i:i + size]


def run_vectorized_model(batch_size: int = BATCH_SIZE) -> tuple[list[dict], list[str]]:
    call_log: list[str] = []

    # Pipeline 1: scan R in batches, build the hash table (still a pipeline breaker).
    call_log.append("VecHashJoin: pipeline 1 -- build hash table (batched scan of R)")
    hash_table: dict[int, dict] = {}
    for batch in batches(TABLE_R, batch_size):
        call_log.append(f"ScanR.next_batch() -> {len(batch)} rows")
        for row in batch:
            hash_table[row["id"]] = row
    call_log.append(f"VecHashJoin: hash table built ({len(hash_table)} entries)")

    # Pipeline 2: scan S in batches, probe + filter + project per batch.
    call_log.append("VecHashJoin: pipeline 2 starting (batched scan of S)")
    results: list[dict] = []
    for batch in batches(TABLE_S, batch_size):
        call_log.append(f"ScanS.next_batch() -> {len(batch)} rows")
        out_batch = []
        for s_row in batch:
            match = hash_table.get(s_row["rid"])
            if match is None:
                continue
            joined = {**match, **s_row}
            if joined["val"] > 100:
                out_batch.append({"name": joined["name"], "val": joined["val"]})
        call_log.append(f"Projection.next_batch() -> {len(out_batch)} rows emitted")
        results.extend(out_batch)

    return results, call_log


# ---------------------------------------------------------------------------
# Run both modes, compare, self-check
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=== Mode 1: Iterator (Volcano) model -- one tuple per call ===")
    iter_results, iter_log = run_iterator_model()
    for entry in iter_log:
        print(f"  {entry}")
    print(f"  -> final output: {iter_results}")
    print(f"  -> total next()/open() calls logged: {len(iter_log)}\n")

    print(f"=== Mode 2: Vectorized model -- batches of {BATCH_SIZE} ===")
    vec_results, vec_log = run_vectorized_model()
    for entry in vec_log:
        print(f"  {entry}")
    print(f"  -> final output: {vec_results}")
    print(f"  -> total batch-call/log entries: {len(vec_log)}\n")

    # Self-check: both processing models must agree on the final result,
    # regardless of how many calls it took them to get there.
    def sort_key(row: dict) -> tuple:
        return (row["name"], row["val"])

    assert sorted(iter_results, key=sort_key) == sorted(vec_results, key=sort_key), (
        "Iterator-model and vectorized-model results diverged -- "
        "processing model must not change query semantics, only call granularity."
    )
    assert len(iter_log) > len(vec_log), (
        "Expected the batched model to need fewer logged calls than the "
        "row-at-a-time model for the same data (the lecture's core motivation "
        "for vectorization) -- shrink BATCH_SIZE or grow the tables if this fails."
    )

    print("Self-check passed: both processing models agree on results;")
    print(f"iterator model logged {len(iter_log)} calls vs. "
          f"vectorized model's {len(vec_log)} calls for the same query.")
