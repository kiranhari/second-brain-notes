"""
Lecture 19 - Timestamp Ordering Concurrency Control
Runnable trace of (1) basic Timestamp Ordering (T/O) with the Thomas Write Rule
and (2) Optimistic Concurrency Control (OCC) forward validation.

Mirrors the lecture's own worked examples (~16:00-38:41 for OCC's three phases
and forward-validation cases 1/2/3; T/O read-write rule is the "basic T/O
protocol" referenced at the top of Chapter 4). Not from any real engine's
source -- a teaching-sized re-implementation to make the abstract rules concrete.
"""

from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# Part 1: Basic Timestamp Ordering (T/O) with W-TS / R-TS tuple metadata
# ---------------------------------------------------------------------------

@dataclass
class TOObject:
    value: object
    read_ts: int = 0   # R-TS(X): largest timestamp of any transaction that read X
    write_ts: int = 0  # W-TS(X): largest timestamp of any transaction that wrote X


class AbortError(Exception):
    pass


class TODatabase:
    """Basic T/O protocol: every transaction gets its timestamp at the START
    (unlike OCC, which assigns it at validation). A read/write is allowed only
    if it does not require 'traveling back in time' relative to an already
    later transaction that touched the object. Writes use the Thomas Write
    Rule: a write that is already-stale (TS < R-TS) aborts, but a write that
    is merely older than the latest W-TS can be safely IGNORED instead of
    aborting, since no transaction ever read the version it would have
    produced, and the real serialization order never shows it happening.
    """

    def __init__(self):
        self.db = {}

    def put(self, key, value):
        self.db[key] = TOObject(value)

    def read(self, key, ts):
        obj = self.db[key]
        if ts < obj.write_ts:
            # We'd be reading a version older than one already "in the future"
            # relative to us -- i.e. we arrived too late. Abort.
            raise AbortError(f"TS({ts}) < W-TS({obj.write_ts}) on read({key})")
        obj.read_ts = max(obj.read_ts, ts)
        return obj.value

    def write(self, key, value, ts):
        obj = self.db[key]
        if ts < obj.read_ts:
            # Someone in our future already read the version we're about to
            # overwrite -- our write would retroactively change what they saw.
            raise AbortError(f"TS({ts}) < R-TS({obj.read_ts}) on write({key})")
        if ts < obj.write_ts:
            # Thomas Write Rule: our write is older than the latest committed
            # write, but nobody read the intermediate version -- just skip it,
            # don't abort. The final DB state is as if we'd never written it.
            return "ignored (Thomas Write Rule)"
        obj.value = value
        obj.write_ts = ts
        return "applied"


def demo_basic_to():
    print("=== Basic T/O + Thomas Write Rule ===")
    db = TODatabase()
    db.put("A", 100)

    # T1 (ts=1) writes A=200, then T2 (ts=2) writes A=300 (normal order: fine).
    print("T1(ts=1) write A=200:", db.write("A", 200, ts=1))
    print("T2(ts=2) write A=300:", db.write("A", 300, ts=2))
    assert db.db["A"].value == 300

    # Now T3 (ts=1, i.e. logically BEFORE T2) tries to write A. Without the
    # Thomas Write Rule this would abort (ts=1 < W-TS=2). With the rule, since
    # nobody has read W-TS=2's value yet (R-TS is still behind), we can just
    # ignore T3's write -- the final state is identical to T3 having run
    # before T2 and been overwritten, which is a valid serial order.
    print("T3(ts=1) write A=999:", db.write("A", 999, ts=1))
    assert db.db["A"].value == 300, "Thomas Write Rule should have ignored the stale write"

    # But if T2's value has since been READ by someone with a later timestamp,
    # an old write can no longer be silently ignored -- it must abort, because
    # a reader has already observed the version downstream of it.
    db.read("A", ts=3)
    try:
        db.write("A", 777, ts=2)
        raise SystemExit("expected an abort here")
    except AbortError as e:
        print("T(ts=2) write A=777 ->", e)

    print("Final committed value of A:", db.db["A"].value)
    print()


# ---------------------------------------------------------------------------
# Part 2: OCC -- Read / Validation / Write phases, forward validation
# ---------------------------------------------------------------------------

@dataclass
class Txn:
    name: str
    read_set: set = field(default_factory=set)
    write_set: set = field(default_factory=set)
    workspace: dict = field(default_factory=dict)
    start_order: int = 0   # physical arrival order, for narration only
    commit_ts: int = None  # assigned only at validation, per the lecture


class OCCDatabase:
    """OCC: read phase (buffer reads/writes in a private workspace), then
    validation phase (forward validation -- check the committing txn's WRITE
    set against every txn still active in the read phase), then write phase
    (install into the global DB and stamp the commit timestamp).
    """

    def __init__(self):
        self.db = {}
        self.active = []         # txns currently in the read phase
        self._clock = 0

    def put(self, key, value):
        self.db[key] = value

    def begin(self, name):
        t = Txn(name, start_order=len(self.active))
        self.active.append(t)
        return t

    def read(self, t: Txn, key):
        t.read_set.add(key)
        return t.workspace.get(key, self.db[key])

    def write(self, t: Txn, key, value):
        t.write_set.add(key)
        t.workspace[key] = value

    def validate_and_commit(self, t: Txn):
        """Forward validation: for every OTHER transaction t_j still in the
        read phase, t's write set must not intersect t_j's read set --
        otherwise t_j would silently miss a write it should have seen under a
        serializable ordering (lecture's case 3, ~37:11-38:41).
        """
        self._clock += 1
        t.commit_ts = self._clock

        for other in self.active:
            if other is t:
                continue
            if t.write_set & other.read_set:
                self.active.remove(t)
                raise AbortError(
                    f"{t.name} aborts: write set {t.write_set} intersects "
                    f"{other.name}'s read set {other.read_set}"
                )

        for key in t.write_set:
            self.db[key] = t.workspace[key]
        self.active.remove(t)
        return t.commit_ts


def demo_occ():
    print("=== OCC: Read / Validation / Write phases (forward validation) ===")
    db = OCCDatabase()
    db.put("A", 1)

    # Case 2 from the lecture (~29:13): T1 writes A, T2 merely reads something
    # ELSE (B) and A only AFTER T1 commits -- no overlap, both commit cleanly.
    t1 = db.begin("T1")
    db.write(t1, "A", 2)
    t2 = db.begin("T2")
    db.read(t2, "B") if "B" in db.db else None  # T2 reads an unrelated key
    print("T1 commits with ts =", db.validate_and_commit(t1))
    db.read(t2, "A")  # T2 now safely sees T1's committed write
    print("T2 commits with ts =", db.validate_and_commit(t2))

    # Case 3 from the lecture (~30:15): T3 reads A then writes A; T4 reads the
    # SAME A while T3 is still active and has not yet committed its write.
    # When T3 goes to validate, T4's read set (containing A) intersects T3's
    # write set (containing A) -> T4 would miss T3's write -> T3 must abort.
    db.put("A", 1)
    t3 = db.begin("T3")
    db.read(t3, "A")
    db.write(t3, "A", 2)
    t4 = db.begin("T4")
    db.read(t4, "A")
    try:
        db.validate_and_commit(t3)
        raise SystemExit("expected T3 to abort")
    except AbortError as e:
        print("T3 validation ->", e)


if __name__ == "__main__":
    demo_basic_to()
    demo_occ()
    print("\nAll assertions passed.")
