"""
Lecture 22 - Database Crash Recovery (ARIES)
Worked example: a small, runnable ARIES-style redo/undo recovery trace.

Reproduces the lecture's three-phase recovery algorithm (analysis, redo, undo)
over a tiny write-ahead log, matching the worked example at ~58:34-1:03:38:
  - T1 commits before the crash.
  - T2 and T3 are still in-flight at crash time and must be undone.
  - A fuzzy checkpoint (CHECKPOINT_BEGIN/CHECKPOINT_END) sits in the log.
  - Recovery runs once, crashes again mid-undo (after T2's most recent
    change is reversed but before T2's earlier change or T3's change are
    touched), and runs a second time to show that resuming undo from
    scratch is safe (idempotent recovery, lecture ~1:03:51-1:04:17:
    "if I crash during redo/undo, I just do it again and I'm guaranteed
    to end up with the same database state").

This is a teaching simulation, not a production recovery manager: no real
disk I/O, no buffer pool, no concurrent execution.
"""

from dataclasses import dataclass, field
from typing import Optional


# ---------------------------------------------------------------------------
# Log record types (lecture sections 3-9)
# ---------------------------------------------------------------------------
@dataclass
class LogRecord:
    lsn: int
    type: str                      # BEGIN, UPDATE, COMMIT, ABORT, CLR, END,
                                    # CHECKPOINT_BEGIN, CHECKPOINT_END
    txn_id: Optional[int] = None
    prev_lsn: Optional[int] = None
    page: Optional[str] = None
    before: Optional[int] = None
    after: Optional[int] = None
    undo_next_lsn: Optional[int] = None
    # Checkpoint payload: snapshot of ATT/DPT at checkpoint-begin time.
    att_snapshot: Optional[dict] = None
    dpt_snapshot: Optional[dict] = None


class WriteAheadLog:
    def __init__(self):
        self.records: list[LogRecord] = []

    def append(self, **kwargs) -> int:
        lsn = len(self.records)
        self.records.append(LogRecord(lsn=lsn, **kwargs))
        return lsn

    def get(self, lsn: int) -> LogRecord:
        return self.records[lsn]


# ---------------------------------------------------------------------------
# Database state: pages hold a value and a pageLSN (lecture section 3)
# ---------------------------------------------------------------------------
@dataclass
class Page:
    value: int
    page_lsn: int = -1


class Database:
    def __init__(self):
        self.pages: dict[str, Page] = {}

    def apply(self, page: str, after: int, lsn: int) -> None:
        self.pages.setdefault(page, Page(value=0))
        self.pages[page].value = after
        self.pages[page].page_lsn = lsn


# ---------------------------------------------------------------------------
# Phase 1: Analysis (lecture section 7)
# ---------------------------------------------------------------------------
def analysis(wal: WriteAheadLog, checkpoint_begin_lsn: int):
    att: dict[int, str] = {}      # txn_id -> status ('undo' or 'commit')
    dpt: dict[str, int] = {}      # page -> recLSN

    begin_rec = wal.get(checkpoint_begin_lsn)
    end_rec = wal.get(checkpoint_begin_lsn + 1)  # CHECKPOINT_END immediately follows
    assert end_rec.type == "CHECKPOINT_END"
    att.update(end_rec.att_snapshot or {})
    dpt.update(end_rec.dpt_snapshot or {})

    for rec in wal.records[checkpoint_begin_lsn:]:
        if rec.type == "UPDATE" or rec.type == "CLR":
            att.setdefault(rec.txn_id, "undo")
            if rec.page not in dpt:
                dpt[rec.page] = rec.lsn
        elif rec.type == "COMMIT":
            att[rec.txn_id] = "commit"
        elif rec.type == "END":
            att.pop(rec.txn_id, None)

    return att, dpt


# ---------------------------------------------------------------------------
# Phase 2: Redo (lecture section 8) -- repeat history, unconditionally
# ---------------------------------------------------------------------------
def redo(wal: WriteAheadLog, dpt: dict[str, int], db: Database, start_lsn: int):
    for rec in wal.records[start_lsn:]:
        if rec.type in ("UPDATE", "CLR"):
            # Metadata-only check: if the page isn't in the DPT, or the DPT's
            # recLSN for it is already newer than this record, it's already
            # on disk -- skip. Otherwise, reapply (idempotent: reapplying an
            # already-applied change just overwrites with the same value).
            rec_lsn_for_page = dpt.get(rec.page)
            if rec_lsn_for_page is None or rec_lsn_for_page <= rec.lsn:
                db.apply(rec.page, rec.after, rec.lsn)


# ---------------------------------------------------------------------------
# Phase 3: Undo (lecture sections 6 and 9) -- CLRs, undoNextLSN chains
# ---------------------------------------------------------------------------
def undo(wal: WriteAheadLog, att: dict[int, str], db: Database,
         crash_after_n_clrs: Optional[int] = None):
    """
    Roll back every transaction still marked 'undo', writing a CLR for each
    reversed change. If crash_after_n_clrs is set, simulates a crash partway
    through undo by stopping after that many CLRs are written (and never
    writing END for the transaction being undone at that moment) -- exactly
    the "crash during abort" scenario the lecture discusses at ~1:02:25.
    """
    losers = [t for t, status in att.items() if status == "undo"]
    # Undo the most-recently-active loser first, as the lecture does.
    losers.sort(key=lambda t: _last_lsn_for_txn(wal, t), reverse=True)

    clrs_written = 0
    for txn in losers:
        cursor = _last_lsn_for_txn(wal, txn)
        while cursor is not None:
            rec = wal.get(cursor)
            if rec.type == "BEGIN":
                wal.append(type="END", txn_id=txn)
                att.pop(txn, None)
                break
            if rec.type == "CLR":
                # Already undone in a prior (crashed) recovery attempt -- do
                # NOT undo a CLR (lecture section 5: "we never undo an undo").
                # Just follow its undoNextLSN to resume from where it left off.
                cursor = rec.undo_next_lsn
                continue
            if rec.type == "UPDATE":
                # Reverse: swap before/after, point undo_next_lsn at prev_lsn.
                new_lsn = wal.append(
                    type="CLR", txn_id=txn, page=rec.page,
                    before=rec.after, after=rec.before,
                    undo_next_lsn=rec.prev_lsn,
                )
                db.apply(rec.page, rec.before, new_lsn)
                clrs_written += 1
                if crash_after_n_clrs is not None and clrs_written >= crash_after_n_clrs:
                    return  # simulate a crash: stop mid-undo, no END written
            cursor = rec.prev_lsn


def _last_lsn_for_txn(wal: WriteAheadLog, txn_id: int) -> Optional[int]:
    for rec in reversed(wal.records):
        if rec.txn_id == txn_id:
            return rec.lsn
    return None


# ---------------------------------------------------------------------------
# Build the lecture's worked-example log (section 9, ~58:34-1:03:38)
# ---------------------------------------------------------------------------
def build_log() -> tuple[WriteAheadLog, int]:
    wal = WriteAheadLog()
    T1, T2, T3 = 1, 2, 3

    wal.append(type="BEGIN", txn_id=T1)                                   # 0
    l1 = wal.append(type="UPDATE", txn_id=T1, page="P5", before=0, after=10, prev_lsn=0)  # 1
    wal.append(type="COMMIT", txn_id=T1)                                  # 2
    wal.append(type="END", txn_id=T1)                                     # 3

    wal.append(type="BEGIN", txn_id=T2)                                   # 4
    l2 = wal.append(type="UPDATE", txn_id=T2, page="P3", before=0, after=20, prev_lsn=4)  # 5

    # --- fuzzy checkpoint starts here: T1 is done, T2 is active with P3 dirty ---
    checkpoint_begin_lsn = wal.append(type="CHECKPOINT_BEGIN")            # 6
    wal.append(
        type="CHECKPOINT_END",
        att_snapshot={T2: "undo"},
        dpt_snapshot={"P3": l2},
    )                                                                      # 7

    wal.append(type="BEGIN", txn_id=T3)                                   # 8
    l3 = wal.append(type="UPDATE", txn_id=T3, page="P7", before=0, after=30, prev_lsn=8)  # 9
    l4 = wal.append(type="UPDATE", txn_id=T2, page="P3", before=20, after=25, prev_lsn=l2)  # 10

    # --- CRASH here: T2 and T3 both still active, neither committed ---
    return wal, checkpoint_begin_lsn


def seed_already_flushed_pages(wal: WriteAheadLog, dpt: dict[str, int], db: Database):
    """
    Pages NOT in the DPT are, by definition, pages whose last change already
    made it to disk before the crash (lecture section 8). Seed those pages'
    "on-disk" values directly from their last logged update so redo -- which
    correctly skips non-dirty pages entirely -- still has the real pre-crash
    value available, exactly as a real buffer pool reading from disk would.
    """
    for rec in wal.records:
        if rec.type in ("UPDATE", "CLR") and rec.page not in dpt:
            db.apply(rec.page, rec.after, rec.lsn)


def run_recovery(wal: WriteAheadLog, checkpoint_begin_lsn: int, db: Database,
                  crash_after_n_clrs: Optional[int] = None):
    att, dpt = analysis(wal, checkpoint_begin_lsn)
    seed_already_flushed_pages(wal, dpt, db)
    redo(wal, dpt, db, start_lsn=min(dpt.values()) if dpt else 0)
    undo(wal, att, db, crash_after_n_clrs=crash_after_n_clrs)
    return att, dpt


# ---------------------------------------------------------------------------
# Scenario 1: single clean recovery pass
# ---------------------------------------------------------------------------
def scenario_1_full_recovery():
    print("=== Scenario 1: full ARIES recovery after one crash ===")
    wal, ckpt_lsn = build_log()
    db = Database()

    att, dpt = run_recovery(wal, ckpt_lsn, db)

    final_values = {p: pg.value for p, pg in db.pages.items()}
    print(f"Final page values: {final_values}")
    print(f"ATT after recovery (should be empty -- everyone resolved): {att}")

    # T1 committed: P5 should keep T1's value (10).
    assert db.pages["P5"].value == 10
    # T2 and T3 never committed: their changes must be fully reversed back to 0.
    assert db.pages["P3"].value == 0, "T2's change to P3 should be undone back to 0"
    assert db.pages["P7"].value == 0, "T3's change to P7 should be undone back to 0"
    assert att == {}, "Every transaction should have an END record by the end of undo"
    print("PASS: committed txn's change survives; both uncommitted txns fully undone.\n")


# ---------------------------------------------------------------------------
# Scenario 2: crash occurs a SECOND time, mid-undo -- recovery must resume
# correctly without re-undoing already-finished work or losing T2's rollback.
# ---------------------------------------------------------------------------
def scenario_2_crash_during_undo():
    print("=== Scenario 2: crash during undo, then idempotent re-recovery ===")
    wal, ckpt_lsn = build_log()
    db = Database()

    # First recovery attempt: crash after exactly 1 CLR has been written.
    # Undo order processes the transaction with the latest lastLSN first --
    # that's T2 here (its second P3 update at lsn 10 is the newest log record
    # of any loser), so this CLR reverses T2's LATEST P3 change (25 -> 20).
    # T2 still has one more update to undo (its first one, 20 -> 0), and
    # T3's P7 change hasn't been touched at all yet.
    att_after_first, _ = run_recovery(wal, ckpt_lsn, db, crash_after_n_clrs=1)
    print(f"After first (interrupted) recovery attempt, P3={db.pages['P3'].value}, "
          f"P7={db.pages['P7'].value}")
    assert db.pages["P3"].value == 20, "T2's most recent update should have been reversed once"
    assert db.pages["P7"].value == 30, "T3's undo had not started yet at the simulated crash"

    # Second recovery attempt from scratch: re-run analysis -> redo -> undo
    # over the WAL as it now stands (which already contains T3's CLR and END,
    # plus whatever the first attempt wrote). This must be safe to just redo
    # everything and finish T2's undo, with no special-casing.
    att_final, dpt_final = run_recovery(wal, ckpt_lsn, db)
    print(f"After second (complete) recovery attempt, P3={db.pages['P3'].value}, "
          f"P7={db.pages['P7'].value}")

    assert db.pages["P5"].value == 10, "T1's committed change must still survive"
    assert db.pages["P3"].value == 0, "T2's change must now be fully undone"
    assert db.pages["P7"].value == 0, "T3's change must be undone (it was never even started before)"
    assert att_final == {}, "Both T2 and T3 must have END records after the second pass"
    print("PASS: second recovery pass correctly resumed T2's undo via its CLR's "
          "undoNextLSN (never re-undoing the already-written CLR) and separately "
          "completed T3's undo from scratch.\n")


if __name__ == "__main__":
    scenario_1_full_recovery()
    scenario_2_crash_during_undo()
    print("All scenarios passed.")
