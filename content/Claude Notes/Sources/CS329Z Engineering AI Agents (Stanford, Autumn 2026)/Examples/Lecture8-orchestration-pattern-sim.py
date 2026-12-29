"""
Lecture 8 worked example: simulating the four multi-agent orchestration patterns
(independent, centralized, decentralized, hybrid) on one toy task, to make the
lecture's cost/failure-mode ordering concrete.

This is a teaching simulation, not a call to a real LLM API: "agents" are plain
Python functions that each try to bucket five numbers by a property (even/odd,
prime, >10). The point is to see, in code you can read top to bottom, where
each orchestration pattern's distinctive coordination cost and failure mode
actually lives -- not to demonstrate real agent intelligence.

Run with: python3 -I Lecture8-orchestration-pattern-sim.py
"""

from __future__ import annotations

NUMBERS = [2, 7, 10, 11, 15]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, int(n**0.5) + 1))


def bucket(n: int) -> str:
    if is_prime(n):
        return "prime"
    if n % 2 == 0:
        return "even"
    return "odd"


# ---------------------------------------------------------------------------
# Pattern 1: Independent -- each "agent" buckets every number with no
# communication; results are aggregated only at the end. Failure mode: no
# agent can tell if another already did the same work, so duplication is
# invisible until aggregation.
# ---------------------------------------------------------------------------
def run_independent():
    overhead = 0
    results = []
    for agent_id in range(3):  # three agents, all given the SAME numbers
        agent_result = {n: bucket(n) for n in NUMBERS}
        results.append(agent_result)
        overhead += 0  # no messages sent -- that's the point, and the problem
    # aggregation: majority vote per number (here all agree, since each did the
    # whole job alone and redundantly -- 3x the compute for 1x the information)
    final = {n: results[0][n] for n in NUMBERS}
    redundant_work_units = len(NUMBERS) * (len(results) - 1)
    return final, overhead, redundant_work_units


# ---------------------------------------------------------------------------
# Pattern 2: Centralized -- one orchestrator assigns each number to exactly
# one worker and integrates the results. No duplication, but the orchestrator
# is a single point of coordination (and, at scale, a bottleneck).
# ---------------------------------------------------------------------------
def run_centralized():
    overhead = 0
    assignments = {n: f"worker_{i % 2}" for i, n in enumerate(NUMBERS)}
    final = {}
    for n, worker in assignments.items():
        overhead += 1  # assign message
        result = bucket(n)
        overhead += 1  # report-back message
        final[n] = result
    return final, overhead, 0


# ---------------------------------------------------------------------------
# Pattern 3: Decentralized swarm -- no orchestrator; a shared mutable task
# ledger is the only coordination device. Agents claim unclaimed numbers off
# the ledger until it's empty. Failure mode (not modeled here, but real):
# without locking, two agents can claim the same item at once.
# ---------------------------------------------------------------------------
def run_decentralized():
    task_ledger = {n: "unclaimed" for n in NUMBERS}
    overhead = 0
    final = {}
    agents = ["agent_a", "agent_b"]
    idx = 0
    for n in NUMBERS:
        agent = agents[idx % len(agents)]
        idx += 1
        overhead += 1  # claim-the-task message written to the ledger
        task_ledger[n] = agent
        final[n] = bucket(n)
        overhead += 1  # mark-complete message written back to the ledger
    assert all(v != "unclaimed" for v in task_ledger.values())
    return final, overhead, 0


# ---------------------------------------------------------------------------
# Pattern 4: Hybrid -- an orchestrator assigns work (like centralized) AND
# workers message each other directly when their assignments touch the same
# number twice (simulated here as every worker double-checking one other
# worker's answer). Highest communication overhead of the four patterns.
# ---------------------------------------------------------------------------
def run_hybrid():
    final, overhead, _ = run_centralized()
    # extra peer-to-peer verification pass on top of the centralized overhead
    for n in NUMBERS:
        overhead += 1  # worker-to-worker "can you confirm this bucket?" message
        overhead += 1  # peer's confirmation reply
    return final, overhead, 0


def main():
    patterns = {
        "independent": run_independent,
        "centralized": run_centralized,
        "decentralized": run_decentralized,
        "hybrid": run_hybrid,
    }

    expected = {n: bucket(n) for n in NUMBERS}
    print(f"Numbers: {NUMBERS}")
    print(f"Ground-truth buckets: {expected}\n")

    overheads = {}
    for name, fn in patterns.items():
        final, overhead, redundant = fn()
        assert final == expected, f"{name} pattern produced wrong buckets: {final}"
        overheads[name] = overhead
        extra = f" (+{redundant} redundant work units)" if redundant else ""
        print(f"{name:14s} -> correct: True | coordination messages: {overhead:2d}{extra}")

    # Sanity-check the lecture's own cost ordering:
    # single-agent (0 coordination messages, not simulated here) < centralized
    # < decentralized <= hybrid (hybrid should never be cheaper than centralized,
    # since it does everything centralized does plus peer messages).
    assert overheads["centralized"] <= overheads["decentralized"]
    assert overheads["hybrid"] >= overheads["centralized"]
    assert overheads["hybrid"] >= overheads["decentralized"]
    print("\nCost ordering check passed: centralized <= decentralized <= hybrid.")
    print("(Independent pays zero *messages* but pays in silent, invisible")
    print(" redundant work instead -- the lecture's point that the cost of")
    print(" coordination failure doesn't disappear, it just changes shape.)")


if __name__ == "__main__":
    main()
