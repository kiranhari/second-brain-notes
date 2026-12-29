"""
Lecture 24 — Two-Phase Commit (2PC) simulation, plus a majority-quorum variant.

A small, dependency-free simulation demonstrating exactly the scenarios the
lecture walks through:
  1. Unanimous-commit happy path (all participants vote OK).
  2. Explicit-abort path (one participant votes ABORT, e.g. an integrity
     violation) — the coordinator short-circuits to abort immediately on the
     first ABORT, without waiting on remaining votes.
  3. Participant-timeout path (one participant never responds) — the
     coordinator waits, then times out and treats it as an implicit ABORT.
  4. A majority-quorum coordinator (Paxos/Raft-style) that still commits in
     scenario 3's exact situation, showing why relaxing "unanimous" to
     "majority" removes 2PC's blocking problem.

Run with: python3 Lecture24-two-phase-commit-sim.py
"""

from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum


class Vote(Enum):
    OK = "OK"
    ABORT = "ABORT"


class TimeoutError_(Exception):
    """Raised by a Participant to simulate an unreachable/crashed node."""


@dataclass
class Participant:
    name: str
    # Scripted behavior: either a fixed vote, or "TIMEOUT" to simulate
    # a node that never responds to PREPARE.
    scripted_vote: str  # "OK", "ABORT", or "TIMEOUT"
    log: list[str] = field(default_factory=list)

    def vote(self, txn_id: int) -> Vote:
        if self.scripted_vote == "TIMEOUT":
            self.log.append(f"T{txn_id}: PREPARE received, no response sent (crashed/partitioned)")
            raise TimeoutError_(f"{self.name} did not respond to PREPARE for T{txn_id}")
        vote = Vote(self.scripted_vote)
        self.log.append(f"T{txn_id}: voted {vote.value}")
        return vote

    def finalize(self, txn_id: int, outcome: str) -> None:
        self.log.append(f"T{txn_id}: received {outcome}, acknowledged")


@dataclass
class Coordinator:
    """Classic unanimous two-phase commit coordinator."""
    participants: list[Participant]
    timeout_votes_as_abort: bool = True

    def run_transaction(self, txn_id: int) -> str:
        votes: dict[str, Vote] = {}
        aborted_early = False

        # Phase 1 — Prepare
        for p in self.participants:
            try:
                votes[p.name] = p.vote(txn_id)
            except TimeoutError_:
                # Lecture §4: coordinator times out -> treats this as an
                # implicit ABORT vote; no guarantee the node's changes landed.
                votes[p.name] = Vote.ABORT
                aborted_early = True
                continue
            if votes[p.name] == Vote.ABORT:
                aborted_early = True
                # Lecture §3: "soon as we get one denial vote, we switch into
                # the second phase" — don't wait on remaining participants.
                break

        outcome = "ABORTED" if aborted_early else "COMMITTED"

        # Phase 2 — Commit or Abort, broadcast to everyone (including those
        # who never got to vote, if we short-circuited).
        for p in self.participants:
            p.finalize(txn_id, outcome)

        return outcome


@dataclass
class MajorityCoordinator:
    """Paxos/Raft-style coordinator: commits on a majority, not unanimity."""
    participants: list[Participant]

    def run_transaction(self, txn_id: int) -> str:
        ok_votes = 0
        for p in self.participants:
            try:
                if p.vote(txn_id) == Vote.OK:
                    ok_votes += 1
            except TimeoutError_:
                continue  # a non-responding node simply doesn't count

        majority = (len(self.participants) // 2) + 1
        outcome = "COMMITTED" if ok_votes >= majority else "ABORTED"

        for p in self.participants:
            p.finalize(txn_id, outcome)
        return outcome


def scenario_unanimous_commit() -> None:
    participants = [Participant("P1", "OK"), Participant("P2", "OK"), Participant("P3", "OK")]
    coordinator = Coordinator(participants)
    outcome = coordinator.run_transaction(txn_id=1)
    print(f"[Scenario 1: unanimous commit]        -> {outcome}")
    assert outcome == "COMMITTED"


def scenario_explicit_abort() -> None:
    participants = [Participant("P1", "OK"), Participant("P2", "ABORT"), Participant("P3", "OK")]
    coordinator = Coordinator(participants)
    outcome = coordinator.run_transaction(txn_id=2)
    print(f"[Scenario 2: explicit abort (P2)]      -> {outcome}")
    assert outcome == "ABORTED"
    # P3 never got asked to vote (we short-circuited after P2's ABORT), but
    # it must still be told the final outcome in Phase 2.
    assert any("ABORTED" in line for line in participants[2].log)


def scenario_participant_timeout() -> None:
    participants = [Participant("P1", "OK"), Participant("P2", "TIMEOUT"), Participant("P3", "OK")]
    coordinator = Coordinator(participants)
    outcome = coordinator.run_transaction(txn_id=3)
    print(f"[Scenario 3: participant timeout (P2)] -> {outcome}  (plain 2PC blocks/aborts on any one missing vote)")
    assert outcome == "ABORTED"


def scenario_majority_survives_timeout() -> None:
    # Identical setup to scenario 3 (one participant unreachable), but now
    # under a majority-quorum coordinator -- this is exactly the problem
    # Paxos/Raft solve that plain 2PC cannot.
    participants = [Participant("P1", "OK"), Participant("P2", "TIMEOUT"), Participant("P3", "OK")]
    coordinator = MajorityCoordinator(participants)
    outcome = coordinator.run_transaction(txn_id=4)
    print(f"[Scenario 4: majority quorum, same timeout] -> {outcome}  (2 of 3 OK is enough)")
    assert outcome == "COMMITTED"


if __name__ == "__main__":
    scenario_unanimous_commit()
    scenario_explicit_abort()
    scenario_participant_timeout()
    scenario_majority_survives_timeout()
    print("\nAll self-checks passed.")
