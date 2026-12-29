"""
Lecture 11 worked example — Better Data for AI Agents: Data Selection & Quality

Simulates the lecture's three-stage funnel (valid -> learnable -> selected) over a
synthetic pool of coding tasks spread across several repos, then compares two
selection policies:
  - "success-only": keep only tasks where the best simulated rollout succeeded
  - "coverage-aware": keep a repo-balanced sample that includes learnable-but-
    still-failing tasks, not just outright successes

This reproduces, in miniature, the lecture's SWE-smith finding: naive success-only
filtering collapses repo coverage (128 repos -> 40), while a coverage-aware policy
preserves it. Standard library only, no network/model calls (teaching simulation).

Run: python3 -I Lecture11-task-filtering-funnel.py
"""
import random

NUM_TASKS = 2000
NUM_REPOS = 20
ROLLOUTS_PER_TASK = 8
random.seed(7)


class Task:
    def __init__(self, task_id, repo, verifier_reliable, success_prob):
        self.task_id = task_id
        self.repo = repo
        self.verifier_reliable = verifier_reliable
        self.success_prob = success_prob  # true per-rollout success probability
        self.rollouts = [random.random() < success_prob for _ in range(ROLLOUTS_PER_TASK)]

    @property
    def num_successes(self):
        return sum(self.rollouts)

    @property
    def is_learnable(self):
        # Goldilocks band: succeeds on SOME but not ALL rollouts -> usable RL/SFT signal
        return 0 < self.num_successes < ROLLOUTS_PER_TASK

    @property
    def best_rollout_succeeded(self):
        return self.num_successes > 0


def build_task_pool():
    # Each repo has its own intrinsic difficulty (some repos are just harder for the
    # teacher model than others) -- this is what makes success-only filtering collapse
    # repo coverage: it keeps whatever the model finds easy, repo and all.
    repo_difficulty = {f"repo_{r}": random.betavariate(2.0, 2.0) for r in range(NUM_REPOS)}
    pool = []
    for i in range(NUM_TASKS):
        repo = f"repo_{i % NUM_REPOS}"
        # ~10% of tasks have an unreliable/misaligned verifier (the SWE-bench-Verified problem)
        verifier_reliable = random.random() > 0.10
        # per-task success probability is centered on its repo's difficulty, with noise
        base = 1.0 - repo_difficulty[repo]
        success_prob = min(0.97, max(0.03, base + random.uniform(-0.1, 0.1)))
        pool.append(Task(i, repo, verifier_reliable, success_prob))
    return pool


def stage_valid(pool):
    return [t for t in pool if t.verifier_reliable]


def stage_learnable(valid_tasks):
    return [t for t in valid_tasks if t.is_learnable]


def select_success_only(valid_tasks, min_successes=7):
    """Naive policy (mirrors the lecture's SFT-on-successes approach): keep only
    tasks/trajectories where the model succeeded on nearly every rollout. Because
    success rate tracks repo difficulty, this silently drops entire hard repos."""
    return [t for t in valid_tasks if t.num_successes >= min_successes]


def select_coverage_aware(valid_tasks, per_repo_cap=5):
    """Repo-balanced policy: cap how many tasks come from any one repo, preferring
    learnable tasks (some but not all rollouts succeed) but including at least a few
    tasks per repo even if the model mostly fails them, to preserve repo diversity."""
    by_repo = {}
    for t in valid_tasks:
        by_repo.setdefault(t.repo, []).append(t)
    selected = []
    for repo, tasks in by_repo.items():
        learnable = [t for t in tasks if t.is_learnable]
        pool_for_repo = learnable if learnable else tasks
        selected.extend(pool_for_repo[:per_repo_cap])
    return selected


def repo_coverage(tasks):
    return len(set(t.repo for t in tasks))


def main():
    pool = build_task_pool()
    valid_tasks = stage_valid(pool)
    learnable_tasks = stage_learnable(valid_tasks)

    success_only = select_success_only(valid_tasks)
    coverage_aware = select_coverage_aware(valid_tasks)

    print(f"Total candidate tasks:         {len(pool)}")
    print(f"After validity filter:         {len(valid_tasks)} (dropped unreliable verifiers)")
    print(f"After learnability filter:     {len(learnable_tasks)} (dropped 0/N or N/N tasks)")
    print()
    print(f"Success-only selection:        {len(success_only)} tasks, "
          f"{repo_coverage(success_only)}/{NUM_REPOS} repos covered")
    print(f"Coverage-aware selection:      {len(coverage_aware)} tasks, "
          f"{repo_coverage(coverage_aware)}/{NUM_REPOS} repos covered")
    print()

    # Self-check: coverage-aware must not lose repo diversity vs. success-only,
    # mirroring the lecture's claim that success-only filtering narrows coverage.
    assert repo_coverage(coverage_aware) >= repo_coverage(success_only), (
        "Expected coverage-aware selection to cover at least as many repos as "
        "success-only selection — this is the lecture's central claim."
    )
    assert repo_coverage(coverage_aware) == NUM_REPOS, (
        "Coverage-aware selection should include at least one task per repo."
    )
    print("Self-check passed: coverage-aware selection preserves repo diversity "
          "that success-only filtering loses.")


if __name__ == "__main__":
    main()
