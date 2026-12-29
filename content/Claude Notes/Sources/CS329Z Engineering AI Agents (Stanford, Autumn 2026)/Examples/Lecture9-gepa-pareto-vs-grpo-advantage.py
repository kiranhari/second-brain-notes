"""
Lecture 9 worked example — GEPA's Pareto-frontier selection vs. GRPO's advantage calculation.

This is a teaching simulation, not a call to a real LLM API. The lecture's own title
is literally "prompts vs. weights," so this script demonstrates one representative
mechanism from each side of that divide:

  Part 1 (context optimization / GEPA): given a toy pass/fail matrix of candidate
  prompts against devset tasks, compute the Pareto frontier — the set of prompts
  not strictly dominated by any other prompt's task coverage. This is the filtering
  step (section 9 of the note) that keeps GEPA's candidate pool from collapsing to
  one "best on average" prompt and losing task-complementary specialists.

  Part 2 (weight optimization / GRPO): given a toy group of rollout rewards for one
  prompt (e.g. unit-test pass rates across several sampled completions of the same
  coding task), compute each rollout's advantage as a z-score relative to the
  group's own mean and standard deviation — the value-model-free advantage
  calculation (section 11) that distinguishes GRPO from PPO.

Run with: python3 -I Lecture9-gepa-pareto-vs-grpo-advantage.py
"""

from __future__ import annotations

import statistics


# ---------------------------------------------------------------------------
# Part 1 — GEPA: Pareto-frontier filtering of candidate prompts
# ---------------------------------------------------------------------------

def pareto_frontier(pass_matrix: dict[str, set[str]]) -> set[str]:
    """Given {prompt_name: set of task_ids it solves}, return the non-dominated
    prompts. A prompt P is dominated if some other prompt Q solves a task set
    that is a strict superset of P's (Q solves everything P solves, plus more).
    """
    frontier = set(pass_matrix)
    for p, p_tasks in pass_matrix.items():
        for q, q_tasks in pass_matrix.items():
            if p == q:
                continue
            if p_tasks < q_tasks:  # q strictly covers everything p covers, and more
                frontier.discard(p)
                break
    return frontier


def demo_gepa_pareto() -> None:
    # Candidate prompts and which devset tasks each one solves.
    pass_matrix = {
        "P0_default": {"task1"},
        "P1_mutated": {"task2", "task3"},
        "P2_merged": {"task1", "task2", "task3"},   # dominates P0 and P1
        "P3_niche": {"task4"},                       # uniquely solves task4 — must survive
        "P4_weak": {"task1"},                        # strictly dominated by P2 (subset of P2's tasks)
    }

    frontier = pareto_frontier(pass_matrix)
    print("Pareto frontier:", sorted(frontier))

    # P2 solves a strict superset of both P0's and P4's task sets -> both dominated, excluded.
    assert "P0_default" not in frontier, "P2 should dominate and exclude P0"
    assert "P4_weak" not in frontier, "P2 should dominate and exclude P4"
    # P2 is the broadest solver and is not dominated by anyone -> must survive.
    assert "P2_merged" in frontier, "P2 is not dominated by any other candidate"
    # P3 is the *only* prompt solving task4, so nothing dominates it -> must survive,
    # exactly like the lecture's point that a uniquely useful specialist is kept
    # even if it scores lower "on average" than a generalist.
    assert "P3_niche" in frontier, "P3 uniquely solves task4 and must not be discarded"
    print("Part 1 (GEPA Pareto filtering) assertions passed.\n")


# ---------------------------------------------------------------------------
# Part 2 — GRPO: group-relative advantage as a z-score (no value model needed)
# ---------------------------------------------------------------------------

def grpo_advantages(group_rewards: list[float]) -> list[float]:
    """Compute each rollout's advantage as (reward - group_mean) / group_std.
    This is GRPO's core trick from the lecture: instead of training a separate
    value model to estimate per-token baseline usefulness (PPO's approach),
    just normalize each output's reward against the rest of its own sampled
    group.
    """
    mean = statistics.mean(group_rewards)
    stdev = statistics.pstdev(group_rewards)
    if stdev == 0:
        return [0.0 for _ in group_rewards]
    return [(r - mean) / stdev for r in group_rewards]


def demo_grpo_advantage() -> None:
    # Simulating the lecture's own example: a coding task sampled 6 times,
    # reward = fraction of 10 unit tests passed per rollout.
    group_rewards = [0.7, 0.7, 0.7, 0.6, 0.6, 0.6]  # mean = 0.65
    advantages = grpo_advantages(group_rewards)

    print("Group rewards:   ", group_rewards)
    print("Group advantages:", [round(a, 4) for a in advantages])

    mean = statistics.mean(group_rewards)
    stdev = statistics.pstdev(group_rewards)
    assert abs(mean - 0.65) < 1e-9

    # Rollouts above the group mean (0.7) get positive advantage; below-mean
    # rollouts (0.6) get negative advantage — exactly the lecture's "was this
    # output better than the average output we could have sampled" framing.
    for reward, advantage in zip(group_rewards, advantages):
        if reward > mean:
            assert advantage > 0, "above-mean reward must get positive advantage"
        elif reward < mean:
            assert advantage < 0, "below-mean reward must get negative advantage"

    # Hand-checked expected z-scores for this exact group.
    expected_high = (0.7 - mean) / stdev
    expected_low = (0.6 - mean) / stdev
    assert abs(advantages[0] - expected_high) < 1e-9
    assert abs(advantages[3] - expected_low) < 1e-9

    # Sanity check: a group with zero variance (every rollout equally good/bad)
    # must not divide by zero, and should carry no learning signal either way.
    flat_group = [0.5, 0.5, 0.5]
    assert grpo_advantages(flat_group) == [0.0, 0.0, 0.0]

    print("Part 2 (GRPO advantage calculation) assertions passed.")


if __name__ == "__main__":
    demo_gepa_pareto()
    demo_grpo_advantage()
