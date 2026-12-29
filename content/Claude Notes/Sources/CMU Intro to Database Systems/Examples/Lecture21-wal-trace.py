"""
Lecture 21 - Write-Ahead Logging + Shadow Paging
Runnable trace of a write-ahead log and the backward-scan-to-checkpoint
crash-recovery algorithm described in the lecture (SS6, SS8, SS10).

Models:
  - WALRecord: BEGIN / UPDATE / COMMIT / CHECKPOINT
  - WriteAheadLog: append-only log; "flushed" records simulate durability
  - recover(): backward scan from newest record to the last checkpoint,
    classifying each transaction active since the checkpoint as REDO
    (has a commit record) or UNDO (no commit record) - the steal/no-force
    recovery logic from SS6/SS10.

Run directly: python3 Lecture21-wal-trace.py
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class WALRecord:
    rtype: str                      # "BEGIN" | "UPDATE" | "COMMIT" | "CHECKPOINT"
    txn_id: Optional[str] = None
    obj: Optional[str] = None
    before: Optional[int] = None
    after: Optional[int] = None

    def __repr__(self):
        if self.rtype == "UPDATE":
            return f"UPDATE(T{self.txn_id}, {self.obj}, {self.before}->{self.after})"
        if self.rtype == "CHECKPOINT":
            return "CHECKPOINT"
        return f"{self.rtype}(T{self.txn_id})" if self.txn_id else self.rtype


@dataclass
class WriteAheadLog:
    """Append-only log. flush() simulates the durable write; records appended
    but never flushed represent data lost in a crash (e.g. the in-memory log
    buffer not yet synced)."""
    records: list = field(default_factory=list)
    flushed_count: int = 0

    def append(self, rec: WALRecord):
        self.records.append(rec)

    def flush(self):
        """Simulate an fsync: everything appended so far becomes durable."""
        self.flushed_count = len(self.records)

    def durable_records(self):
        return self.records[: self.flushed_count]


def recover(log: WriteAheadLog):
    """Backward scan from the newest durable record to the last CHECKPOINT.
    Classifies every txn active since the checkpoint as REDO (committed)
    or UNDO (no commit record found) -- SS6/SS10's algorithm."""
    durable = log.durable_records()

    # Find the last checkpoint, scanning backward.
    checkpoint_idx = -1
    for i in range(len(durable) - 1, -1, -1):
        if durable[i].rtype == "CHECKPOINT":
            checkpoint_idx = i
            break

    relevant = durable[checkpoint_idx + 1:] if checkpoint_idx >= 0 else durable

    committed, touched = set(), set()
    for rec in relevant:
        if rec.txn_id:
            touched.add(rec.txn_id)
        if rec.rtype == "COMMIT":
            committed.add(rec.txn_id)

    redo_txns = committed
    undo_txns = touched - committed
    return redo_txns, undo_txns, relevant


def apply_redo_undo(initial_state: dict, durable_records: list, redo_txns: set, undo_txns: set):
    """Reconstruct final object state: redo committed txns' updates (forward,
    using after-values), undo uncommitted txns' updates (using before-values,
    applied in reverse order so the earliest before-value wins)."""
    state = dict(initial_state)

    for rec in durable_records:
        if rec.rtype == "UPDATE" and rec.txn_id in redo_txns:
            state[rec.obj] = rec.after

    for rec in reversed(durable_records):
        if rec.rtype == "UPDATE" and rec.txn_id in undo_txns:
            state[rec.obj] = rec.before

    return state


# --------------------------------------------------------------------------
# Scenario 1 (SS6): T1 commits; its dirty page was NEVER flushed to disk
# before a crash. WAL's no-force policy means this is fine -- redo recovers it.
# --------------------------------------------------------------------------
def scenario_1_redo_after_no_force():
    log = WriteAheadLog()
    log.append(WALRecord("BEGIN", txn_id="1"))
    log.append(WALRecord("UPDATE", txn_id="1", obj="A", before=0, after=99))
    log.append(WALRecord("COMMIT", txn_id="1"))
    log.flush()  # all T1 records durable before commit was acknowledged

    # Simulate crash: page A in the buffer pool was NEVER written to disk
    # (no-force), only the log was flushed. "Disk" (pre-recovery) still shows A=0.
    disk_state_before_recovery = {"A": 0}

    redo, undo, relevant = recover(log)
    assert redo == {"1"} and undo == set(), "T1 committed; expect pure REDO"

    final_state = apply_redo_undo(disk_state_before_recovery, relevant, redo, undo)
    assert final_state["A"] == 99, "Redo must restore A to T1's committed value"
    print("Scenario 1 (redo after no-force crash): PASS -> A =", final_state["A"])


# --------------------------------------------------------------------------
# Scenario 2 (SS3/SS6): T1 is UNCOMMITTED but its dirty page was "stolen"
# (written to disk) before a crash. Steal requires undo using the log's
# before-value.
# --------------------------------------------------------------------------
def scenario_2_undo_after_steal():
    log = WriteAheadLog()
    log.append(WALRecord("BEGIN", txn_id="1"))
    log.append(WALRecord("UPDATE", txn_id="1", obj="A", before=0, after=55))
    log.flush()  # log record durable (required before the steal is allowed)
    # T1 never commits -- crash happens here. Steal already wrote A=55 to disk.
    disk_state_before_recovery = {"A": 55}

    redo, undo, relevant = recover(log)
    assert redo == set() and undo == {"1"}, "T1 never committed; expect pure UNDO"

    final_state = apply_redo_undo(disk_state_before_recovery, relevant, redo, undo)
    assert final_state["A"] == 0, "Undo must reverse the stolen, uncommitted write"
    print("Scenario 2 (undo after steal crash): PASS -> A =", final_state["A"])


# --------------------------------------------------------------------------
# Scenario 3 (SS10): checkpoint-bounded recovery, matching the lecture's
# T1/T2/T3 example. T1 committed BEFORE the checkpoint (ignored entirely).
# T2 committed AFTER the checkpoint (redo). T3 never committed (undo).
# --------------------------------------------------------------------------
def scenario_3_checkpoint_bounded_recovery():
    log = WriteAheadLog()

    # T1: fully committed before the checkpoint -- recovery must ignore it.
    log.append(WALRecord("BEGIN", txn_id="1"))
    log.append(WALRecord("UPDATE", txn_id="1", obj="X", before=0, after=10))
    log.append(WALRecord("COMMIT", txn_id="1"))

    log.append(WALRecord("CHECKPOINT"))

    # T2: committed AFTER the checkpoint -> redo.
    log.append(WALRecord("BEGIN", txn_id="2"))
    log.append(WALRecord("UPDATE", txn_id="2", obj="Y", before=0, after=20))
    log.append(WALRecord("COMMIT", txn_id="2"))

    # T3: never commits (crash catches it mid-transaction) -> undo.
    log.append(WALRecord("BEGIN", txn_id="3"))
    log.append(WALRecord("UPDATE", txn_id="3", obj="Z", before=5, after=999))

    log.flush()  # everything above is durable; crash happens right here

    # Disk state right before recovery: checkpoint flushed X=10 already.
    # T2's page for Y was never flushed (no-force). T3's page for Z WAS
    # flushed (steal), so disk shows the stolen, uncommitted value.
    disk_state_before_recovery = {"X": 10, "Y": 0, "Z": 999}

    redo, undo, relevant = recover(log)
    assert redo == {"2"}, "Only T2 should be redone"
    assert undo == {"3"}, "Only T3 should be undone"
    assert "1" not in redo and "1" not in undo, "T1 (pre-checkpoint) must be ignored entirely"

    final_state = apply_redo_undo(disk_state_before_recovery, relevant, redo, undo)
    assert final_state == {"X": 10, "Y": 20, "Z": 5}, f"Unexpected final state: {final_state}"
    print("Scenario 3 (checkpoint-bounded recovery): PASS ->", final_state)


if __name__ == "__main__":
    scenario_1_redo_after_no_force()
    scenario_2_undo_after_steal()
    scenario_3_checkpoint_bounded_recovery()
    print("\nAll WAL recovery scenarios passed.")
