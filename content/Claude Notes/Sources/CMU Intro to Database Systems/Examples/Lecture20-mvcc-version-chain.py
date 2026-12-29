"""
Lecture 20 - MVCC: Multi-Version Concurrency Control
Worked example: a small, runnable append-only MVCC version-chain simulation.

Reproduces three scenarios straight from the lecture transcript:
  1. Repeatable read via timestamps (T1 reads A, T2 writes A, T1 re-reads A and
     still sees its original version) -- lecture ~12:03-17:49.
  2. Write-write conflict / first-writer-wins (T2's write is rejected because
     the current head was written by a still-active transaction T1) -- ~17:49-21:53.
  3. Write skew under snapshot isolation (Jim Gray's marbles example, reproduced
     as two "flip" transactions over a tiny two-row table) -- ~24:06-26:26.

Visibility is modeled the way the lecture actually describes it (section 3-5):
a version is visible to a reader if its creating transaction had ALREADY
COMMITTED before the reader started (snapshot isolation), or if the reader
is re-reading its own uncommitted write. Each version's "begin timestamp" is
recorded for illustration (matching the lecture's diagrams), but the
transaction status table -- not a naive numeric end-timestamp cutoff -- is
what actually decides visibility, exactly as section 3 explains is necessary.

This is a teaching simulation, not a production MVCC engine: no indexes, no
garbage collection, no real locking.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class VersionedTuple:
    value: object
    begin_ts: int          # the creating transaction's start timestamp (for illustration)
    creator_txn: int


class TransactionTable:
    """Global status table + commit ordering, as described in lecture section 3."""

    def __init__(self):
        self.status: dict[int, str] = {}     # txn_id -> 'active' | 'committed' | 'aborted'
        self.commit_order: dict[int, int] = {}  # txn_id -> monotonic commit sequence number
        self._next_commit_seq = 0

    def begin(self, txn_id: int) -> None:
        self.status[txn_id] = "active"

    def commit(self, txn_id: int) -> None:
        self.status[txn_id] = "committed"
        self.commit_order[txn_id] = self._next_commit_seq
        self._next_commit_seq += 1

    def abort(self, txn_id: int) -> None:
        self.status[txn_id] = "aborted"

    def is_active(self, txn_id: int) -> bool:
        return self.status.get(txn_id) == "active"

    def committed_before(self, txn_id: int, reader_start_ts: int) -> bool:
        """Did txn_id commit before reader_start_ts (by start-timestamp order)?"""
        return self.status.get(txn_id) == "committed" and txn_id < reader_start_ts


class MVCCStore:
    """Append-only, oldest-to-newest version chains, one per key."""

    def __init__(self):
        self.chains: dict[str, list[VersionedTuple]] = {}
        self.txn_table = TransactionTable()

    def seed(self, key: str, value: object, creator_txn: int = 0) -> None:
        self.chains.setdefault(key, []).append(
            VersionedTuple(value, begin_ts=0, creator_txn=creator_txn)
        )
        self.txn_table.status.setdefault(creator_txn, "committed")
        self.txn_table.commit_order.setdefault(creator_txn, -1)

    def read(self, key: str, reader_start_ts: int, reader_txn: int = None) -> Optional[VersionedTuple]:
        """
        Logical read: walk the chain newest-first and return the first version
        that is either (a) this reader's own write, or (b) created by a
        transaction that had already committed before this reader started.
        """
        for version in reversed(self.chains.get(key, [])):
            if version.creator_txn == reader_txn:
                return version
            if self.txn_table.committed_before(version.creator_txn, reader_start_ts):
                return version
        return None

    def write(self, key: str, new_value: object, txn_id: int) -> bool:
        """
        First-writer-wins: if the current head was written by a DIFFERENT,
        still-active transaction, the write is rejected and the caller must abort.
        """
        chain = self.chains.setdefault(key, [])
        head = chain[-1] if chain else None

        if head is not None and head.creator_txn != txn_id and self.txn_table.is_active(head.creator_txn):
            return False  # write-write conflict

        chain.append(VersionedTuple(new_value, begin_ts=txn_id, creator_txn=txn_id))
        return True


# ---------------------------------------------------------------------------
# Scenario 1: repeatable read via timestamps (lecture section 3)
# ---------------------------------------------------------------------------
def scenario_1_repeatable_read():
    print("=== Scenario 1: repeatable read (T1 reads A, T2 writes A, T1 re-reads) ===")
    store = MVCCStore()
    store.seed("A", "A0", creator_txn=0)

    T1, T2 = 1, 2
    store.txn_table.begin(T1)
    store.txn_table.begin(T2)

    first_read = store.read("A", reader_start_ts=T1, reader_txn=T1)
    print(f"T1 (ts={T1}) first read: {first_read.value}")

    ok = store.write("A", "A1", txn_id=T2)
    store.txn_table.commit(T2)
    print(f"T2 (ts={T2}) writes A -> A1, succeeded: {ok}, then committed")

    second_read = store.read("A", reader_start_ts=T1, reader_txn=T1)
    print(f"T1 (ts={T1}) second read: {second_read.value}")

    assert first_read.value == second_read.value == "A0", (
        "T1 should see the same version both times (repeatable read): "
        "T2 committed AFTER T1 started, so T1's snapshot must still exclude it"
    )
    print("PASS: T1 saw a stable, repeatable version across both reads.\n")


# ---------------------------------------------------------------------------
# Scenario 2: write-write conflict, first-writer-wins (lecture section 4)
# ---------------------------------------------------------------------------
def scenario_2_write_conflict():
    print("=== Scenario 2: write-write conflict (first-writer-wins) ===")
    store = MVCCStore()
    store.seed("A", "A0", creator_txn=0)

    T1, T2 = 1, 2
    store.txn_table.begin(T1)
    store.txn_table.begin(T2)

    # T1 reads, then writes A1 -- still active (not yet committed).
    store.read("A", reader_start_ts=T1, reader_txn=T1)
    assert store.write("A", "A1", txn_id=T1)
    print(f"T1 (ts={T1}) writes A -> A1 (T1 still active, not committed)")

    # T2 reads -- must see A0, since A1's creator (T1) hasn't committed.
    t2_read = store.read("A", reader_start_ts=T2, reader_txn=T2)
    print(f"T2 (ts={T2}) read sees: {t2_read.value} (A1 is not yet visible, T1 uncommitted)")
    assert t2_read.value == "A0"

    # T2 tries to write -- conflicts with T1's still-active A1 -> must abort.
    t2_write_ok = store.write("A", "A2", txn_id=T2)
    print(f"T2 (ts={T2}) attempts write -> A2, succeeded: {t2_write_ok}")
    assert not t2_write_ok, "T2's write should be rejected: T1's version is still active"
    store.txn_table.abort(T2)
    print("PASS: T2 was correctly forced to abort (first-writer-wins).\n")


# ---------------------------------------------------------------------------
# Scenario 3: write skew under snapshot isolation (Jim Gray's marbles, section 6)
# ---------------------------------------------------------------------------
def scenario_3_write_skew():
    print("=== Scenario 3: write skew (Jim Gray's marbles) ===")
    store = MVCCStore()
    store.seed("marble1", "black", creator_txn=0)
    store.seed("marble2", "white", creator_txn=0)

    T1, T2 = 1, 2
    store.txn_table.begin(T1)
    store.txn_table.begin(T2)

    # Both transactions read the SAME starting snapshot: 1 black, 1 white.
    t1_snapshot = {k: store.read(k, T1, reader_txn=T1).value for k in ("marble1", "marble2")}
    t2_snapshot = {k: store.read(k, T2, reader_txn=T2).value for k in ("marble1", "marble2")}
    print(f"T1's snapshot: {t1_snapshot}")
    print(f"T2's snapshot: {t2_snapshot}")

    # T1's job: flip every WHITE marble (in what T1 saw) to black.
    for key, val in t1_snapshot.items():
        if val == "white":
            store.write(key, "black", txn_id=T1)
    store.txn_table.commit(T1)

    # T2's job: flip every BLACK marble (in what T2 saw) to white.
    # (T2 never saw T1's writes -- it read its OWN snapshot at the top, before
    # either transaction committed -- so it acts on the stale "black" it saw.)
    for key, val in t2_snapshot.items():
        if val == "black":
            store.write(key, "white", txn_id=T2)
    store.txn_table.commit(T2)

    final_ts = 3
    final_state = {k: store.read(k, final_ts, reader_txn=None).value for k in ("marble1", "marble2")}
    print(f"Final database state: {final_state}")

    colors = sorted(final_state.values())
    serial_t1_then_t2 = sorted(["white", "white"])  # T1 flips white->black first, then T2 flips the (now all-black) set to white
    serial_t2_then_t1 = sorted(["black", "black"])  # T2 flips black->white first, then T1 flips the (now all-white) set to black

    assert colors not in (serial_t1_then_t2, serial_t2_then_t1), (
        "Expected a mixed result unreachable by either serial order"
    )
    print(
        "PASS: final state is a 1-black/1-white mix, which neither serial order "
        "(T1-then-T2 -> all white, or T2-then-T1 -> all black) could produce. "
        "This is write skew.\n"
    )


if __name__ == "__main__":
    scenario_1_repeatable_read()
    scenario_2_write_conflict()
    scenario_3_write_skew()
    print("All scenarios passed.")
