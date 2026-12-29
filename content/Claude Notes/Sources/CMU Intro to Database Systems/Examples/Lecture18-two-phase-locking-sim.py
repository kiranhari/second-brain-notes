"""
Lecture 18 — Two-Phase Locking simulation.

A small, dependency-free simulation of a lock manager that demonstrates:
  1. Basic 2PL growing/shrinking-phase enforcement, and the unrepeatable-read
     bug that occurs when a transaction unlocks-then-relocks an object.
  2. Strong-strict 2PL (all locks released atomically at commit) avoiding
     that bug and cascading aborts.
  3. A waits-for-graph deadlock detector (DFS cycle detection).
  4. Wait-Die deadlock prevention on the same conflict that deadlocked in (3).

Run with: python3 Lecture18-two-phase-locking-sim.py
"""

from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum


class LockMode(Enum):
    SHARED = "S"
    EXCLUSIVE = "X"

COMPATIBLE = {
    (LockMode.SHARED, LockMode.SHARED): True,
    (LockMode.SHARED, LockMode.EXCLUSIVE): False,
    (LockMode.EXCLUSIVE, LockMode.SHARED): False,
    (LockMode.EXCLUSIVE, LockMode.EXCLUSIVE): False,
}


class LockManager:
    """Minimal lock manager: object -> list of (txn_id, mode) holders."""

    def __init__(self) -> None:
        self.holders: dict[str, list[tuple[int, LockMode]]] = {}
        self.wait_for: dict[int, set[int]] = {}  # txn -> set of txns it waits for

    def try_lock(self, txn: int, obj: str, mode: LockMode) -> bool:
        current = self.holders.setdefault(obj, [])
        for holder_txn, holder_mode in current:
            if holder_txn == txn:
                continue
            if not COMPATIBLE[(holder_mode, mode)]:
                self.wait_for.setdefault(txn, set()).add(holder_txn)
                return False
        current.append((txn, mode))
        self.wait_for.pop(txn, None)
        return True

    def unlock(self, txn: int, obj: str) -> None:
        self.holders[obj] = [h for h in self.holders.get(obj, []) if h[0] != txn]

    def unlock_all(self, txn: int) -> None:
        for obj in list(self.holders.keys()):
            self.unlock(txn, obj)

    def has_cycle(self) -> list[int] | None:
        """DFS cycle detection over the waits-for graph. Returns the cycle, or None."""
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {t: WHITE for t in self.wait_for}
        path: list[int] = []

        def dfs(t: int) -> list[int] | None:
            color[t] = GRAY
            path.append(t)
            for nxt in self.wait_for.get(t, ()):
                if color.get(nxt, WHITE) == GRAY:
                    return path[path.index(nxt):] + [nxt]
                if color.get(nxt, WHITE) == WHITE:
                    result = dfs(nxt)
                    if result:
                        return result
            path.pop()
            color[t] = BLACK
            return None

        for t in list(self.wait_for.keys()):
            if color.get(t, WHITE) == WHITE:
                cycle = dfs(t)
                if cycle:
                    return cycle
        return None


@dataclass
class Txn:
    tid: int
    timestamp: int  # lower = older, for Wait-Die
    phase: str = "growing"  # "growing" or "shrinking" (basic 2PL)
    held: set[str] = field(default_factory=set)
    aborted: bool = False


def scenario_1_unrepeatable_read():
    """Transcript ~11:46-12:51: T1 unlocks-then-relocks A under 'basic 2PL
    without discipline', sees T2's intervening write -> unrepeatable read.
    Then redo it with correct 2PL discipline (hold the lock across both
    reads) and show the anomaly disappears."""
    print("=== Scenario 1: unrepeatable read from unlock-then-relock ===")

    # (a) Careless interleaving: T1 unlocks A, T2 writes A, T1 re-locks A.
    lm = LockManager()
    db = {"A": 10}
    assert lm.try_lock(1, "A", LockMode.EXCLUSIVE)
    first_read = db["A"]
    lm.unlock(1, "A")  # VIOLATION: releasing then later re-acquiring (shrinking phase entered early)
    assert lm.try_lock(2, "A", LockMode.EXCLUSIVE)
    db["A"] = 99  # T2 writes
    lm.unlock(2, "A")
    assert lm.try_lock(1, "A", LockMode.SHARED)  # T1 re-acquires, violating 2PL
    second_read = db["A"]
    print(f"  (a) careless: T1 read A={first_read}, then A={second_read} -> "
          f"unrepeatable read: {first_read != second_read}")
    assert first_read != second_read, "expected the anomaly to occur"

    # (b) Correct 2PL discipline: T1 holds its lock on A across both reads.
    lm2 = LockManager()
    db2 = {"A": 10}
    assert lm2.try_lock(1, "A", LockMode.EXCLUSIVE)
    r1 = db2["A"]
    # T2 cannot get the lock while T1 holds it -- it would block in a real system.
    blocked = lm2.try_lock(2, "A", LockMode.EXCLUSIVE)
    r2 = db2["A"]  # T1 reads again, lock never released in between
    lm2.unlock_all(1)
    print(f"  (b) correct 2PL: T1 read A={r1}, then A={r2} -> "
          f"unrepeatable read: {r1 != r2}; T2's request blocked: {not blocked}")
    assert r1 == r2, "2PL discipline should prevent the unrepeatable read"
    assert not blocked, "T2 should have been denied while T1 holds the lock"
    print("  PASS\n")


def scenario_2_deadlock_detection():
    """Transcript ~35:52-36:14: T1 holds A, wants B; T2 holds B, wants A."""
    print("=== Scenario 2: deadlock detection via waits-for graph ===")
    lm = LockManager()
    assert lm.try_lock(1, "A", LockMode.EXCLUSIVE)
    assert lm.try_lock(2, "B", LockMode.SHARED)
    assert not lm.try_lock(2, "A", LockMode.SHARED)   # T2 blocks on T1
    assert not lm.try_lock(1, "B", LockMode.EXCLUSIVE)  # T1 blocks on T2 -> cycle

    cycle = lm.has_cycle()
    print(f"  waits-for edges: {lm.wait_for}")
    print(f"  cycle detected: {cycle}")
    assert cycle is not None, "expected a deadlock cycle"
    print("  PASS -- victim selection would abort one of these transactions\n")


def scenario_3_wait_die_prevention():
    """Same conflict as scenario 2, but using Wait-Die timestamp ordering
    instead of after-the-fact detection: T1 (older, ts=1) wants a lock held
    by T2 (younger, ts=2) -> T1 is allowed to wait. T2 (younger) then wants
    a lock held by T1 (older) -> T2 must abort (die) instead of deadlocking."""
    print("=== Scenario 3: Wait-Die deadlock prevention (same conflict) ===")
    t1 = Txn(tid=1, timestamp=1)  # older
    t2 = Txn(tid=2, timestamp=2)  # younger
    lm = LockManager()
    assert lm.try_lock(1, "A", LockMode.EXCLUSIVE)
    assert lm.try_lock(2, "B", LockMode.SHARED)

    # T2 (younger, ts=2) wants A, held by T1 (older, ts=1).
    # Wait-Die: requester older than holder -> wait. Here requester(T2) is
    # younger than holder(T1) -> T2 must abort.
    def wait_die(requester: Txn, holder_ts: int) -> str:
        return "WAIT" if requester.timestamp < holder_ts else "ABORT"

    decision_t2 = wait_die(t2, t1.timestamp)
    print(f"  T2 (ts={t2.timestamp}) requests lock held by T1 (ts={t1.timestamp}): {decision_t2}")
    assert decision_t2 == "ABORT"
    if decision_t2 == "ABORT":
        t2.aborted = True
        lm.unlock_all(2)

    # T1 (older, ts=1) now wants B. B is free since T2 aborted and released it.
    got_b = lm.try_lock(1, "B", LockMode.EXCLUSIVE)
    print(f"  T1 then acquires B (T2's lock released on abort): granted={got_b}")
    assert got_b
    assert lm.has_cycle() is None, "Wait-Die should prevent any cycle from forming"
    print("  PASS -- no deadlock ever formed, at the cost of aborting T2\n")


if __name__ == "__main__":
    scenario_1_unrepeatable_read()
    scenario_2_deadlock_detection()
    scenario_3_wait_die_prevention()
    print("All scenarios passed.")
