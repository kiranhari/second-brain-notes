"""
Lecture 12 worked example — the same raw rollouts, four different "reported scores."

This is a teaching simulation, not a call to a real LLM or a real benchmark harness.
The lecture's central claim (Sections 8, 10, 11) is that a benchmark score is the
output of a *function* with hidden inputs: the harness, the number of attempts and
how they're aggregated, and the verification style (binary pass/fail vs. continuous
partial credit, per SWE-fficiency's reward design in Section 9). Two people can run
"the same benchmark" on "the same model" and legitimately report different numbers,
without either of them being wrong, purely because of protocol choices downstream
of identical raw data.

This script hard-codes one toy agent's per-attempt outcomes on a fixed 10-task suite
(three attempts per task, each attempt given a partial-credit score in [0.0, 1.0]
representing how close the rollout got to a reference solution) and then computes
four different "reported scores" from that single fixed dataset:

  1. Single-attempt, binary      — use only attempt #1, round to pass/fail at >=0.5
  2. Single-attempt, continuous  — use only attempt #1, average the raw scores
  3. Best-of-3, binary           — take the best of 3 attempts per task, pass/fail
  4. Best-of-3, continuous       — take the best of 3 attempts per task, averaged

Run with: python3 -I Lecture12-benchmark-protocol-scorer.py
"""

from __future__ import annotations

import random

random.seed(12)  # reproducible synthetic data — this is a simulation, not a real eval

NUM_TASKS = 10
NUM_ATTEMPTS = 3
PASS_THRESHOLD = 0.5


def generate_toy_rollouts() -> list[list[float]]:
    """Simulate one agent's partial-credit score per attempt, per task.

    Each task gets NUM_ATTEMPTS independent rollout scores in [0.0, 1.0], with
    enough spread that single-attempt and best-of-N aggregation will disagree —
    exactly the scenario the lecture describes with "do you take one attempt,
    the average, or the best of N rollouts?" (Section 11).
    """
    rollouts = []
    for _ in range(NUM_TASKS):
        base = random.uniform(0.2, 0.7)
        attempts = [max(0.0, min(1.0, base + random.uniform(-0.35, 0.35))) for _ in range(NUM_ATTEMPTS)]
        rollouts.append(attempts)
    return rollouts


def score_single_attempt_binary(rollouts: list[list[float]]) -> float:
    """Protocol: only attempt #1 counts; pass if score >= threshold."""
    passes = sum(1 for attempts in rollouts if attempts[0] >= PASS_THRESHOLD)
    return passes / len(rollouts)


def score_single_attempt_continuous(rollouts: list[list[float]]) -> float:
    """Protocol: only attempt #1 counts; average the raw partial-credit score."""
    return sum(attempts[0] for attempts in rollouts) / len(rollouts)


def score_best_of_n_binary(rollouts: list[list[float]]) -> float:
    """Protocol: take the best of N attempts per task; pass if best >= threshold."""
    passes = sum(1 for attempts in rollouts if max(attempts) >= PASS_THRESHOLD)
    return passes / len(rollouts)


def score_best_of_n_continuous(rollouts: list[list[float]]) -> float:
    """Protocol: take the best of N attempts per task; average the best scores."""
    return sum(max(attempts) for attempts in rollouts) / len(rollouts)


def main() -> None:
    rollouts = generate_toy_rollouts()

    print("Raw per-task, per-attempt scores (this is the one fixed dataset):")
    for i, attempts in enumerate(rollouts, start=1):
        print(f"  Task {i:2d}: " + ", ".join(f"{a:.2f}" for a in attempts))

    s1 = score_single_attempt_binary(rollouts)
    s2 = score_single_attempt_continuous(rollouts)
    s3 = score_best_of_n_binary(rollouts)
    s4 = score_best_of_n_continuous(rollouts)

    print("\nFour 'reported scores' for the SAME model, SAME benchmark, SAME raw rollouts:")
    print(f"  1. Single-attempt, binary pass/fail .... {s1:.1%}")
    print(f"  2. Single-attempt, continuous credit ... {s2:.1%}")
    print(f"  3. Best-of-{NUM_ATTEMPTS}, binary pass/fail ......... {s3:.1%}")
    print(f"  4. Best-of-{NUM_ATTEMPTS}, continuous credit ........ {s4:.1%}")

    print(
        "\nThis is the lecture's point made concrete: 'Model scored X% on Benchmark Y' "
        "is an incomplete sentence. The protocol (attempts aggregated how, binary vs. "
        "continuous verification) changes the number just as much as the model's "
        "actual capability does."
    )

    # Self-check: best-of-N aggregation can never score lower than single-attempt
    # aggregation on the same underlying data, for both binary and continuous readings.
    # This is a basic sanity property any best-of-N aggregation scheme must satisfy.
    assert s3 >= s1, "best-of-N binary score should never be lower than single-attempt binary score"
    assert s4 >= s2, "best-of-N continuous score should never be lower than single-attempt continuous score"
    print("\nSelf-check passed: best-of-N scores are >= single-attempt scores, as expected.")


if __name__ == "__main__":
    main()
