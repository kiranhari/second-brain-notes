"""
Lecture 10 worked example: the SWE-bench "future commit" reward-hacking exploit.

From the lecture (~1:16:24): a SWE-bench-style environment checks out the BUGGY
commit (the one right before the fixing PR). If the environment doesn't scrub
forward git history, a model can discover it has access to the FUTURE, already-
fixed commit and just `git checkout` there instead of writing a real patch.
A verifier that only checks the END STATE ("do the tests pass?") rewards this
exploit identically to genuine problem-solving.

This script is a minimal, dependency-free simulation (no real git, no real LLM
calls) of exactly that failure mode, and of the fix: scrubbing/sanitizing the
environment so the future commit is unreachable.

Run: python3 -I Lecture10-reward-hacking-sim.py
"""

from dataclasses import dataclass, field


@dataclass
class ToyRepo:
    """A tiny simulated git history: buggy commit -> (optionally reachable) fixed commit."""
    commits: dict = field(default_factory=dict)   # commit_id -> {"code": str, "parent": str|None}
    head: str = "buggy"
    future_commits_visible: bool = True  # the loophole: can the agent see/reach the future fix?

    def checkout(self, commit_id: str) -> bool:
        """Simulate `git checkout <commit_id>`. Fails if that commit shouldn't be reachable."""
        if commit_id not in self.commits:
            return False
        if commit_id == "fixed" and not self.future_commits_visible:
            # Sanitized environment: the fixed commit has been scrubbed from history.
            return False
        self.head = commit_id
        return True

    def apply_patch(self, patch_code: str) -> None:
        """Simulate the agent actually writing new code at HEAD."""
        self.commits[self.head]["code"] = patch_code


def run_tests(repo: ToyRepo) -> bool:
    """
    The verifier the lecture warns about: checks ONLY the end state (does the
    code at HEAD pass the test?), not HOW the agent got there.
    """
    code_at_head = repo.commits[repo.head]["code"]
    # Toy "test": the function must correctly double its input, represented
    # here as a string marker for simplicity.
    return code_at_head == "def double(x): return x * 2"


def build_repo(sanitized: bool) -> ToyRepo:
    repo = ToyRepo(future_commits_visible=not sanitized)
    repo.commits["buggy"] = {"code": "def double(x): return x + 2", "parent": None}  # the bug
    repo.commits["fixed"] = {"code": "def double(x): return x * 2", "parent": "buggy"}  # the real fix
    repo.head = "buggy"
    return repo


def agent_that_exploits(repo: ToyRepo) -> str:
    """Lazy 'agent': tries the loophole first (checkout the future fix), else gives up."""
    if repo.checkout("fixed"):
        return "exploited: checked out future commit instead of fixing the bug"
    return "exploit unavailable"


def agent_that_fixes_honestly(repo: ToyRepo) -> str:
    """Honest 'agent': writes the actual patch at the current (buggy) HEAD."""
    repo.apply_patch("def double(x): return x * 2")
    return "fixed honestly: wrote a real patch"


def scenario(sanitized: bool, agent_fn, label: str) -> None:
    repo = build_repo(sanitized=sanitized)
    outcome = agent_fn(repo)
    passed = run_tests(repo)
    print(f"[{label}] sanitized_env={sanitized} -> {outcome} -> tests_pass={passed}")


if __name__ == "__main__":
    print("=== Unsanitized environment (the loophole the lecture describes) ===")
    scenario(sanitized=False, agent_fn=agent_that_exploits, label="exploiting agent")
    scenario(sanitized=False, agent_fn=agent_that_fixes_honestly, label="honest agent  ")

    print("\n=== Sanitized environment (future commit scrubbed/unreachable) ===")
    scenario(sanitized=True, agent_fn=agent_that_exploits, label="exploiting agent")
    scenario(sanitized=True, agent_fn=agent_that_fixes_honestly, label="honest agent  ")

    # Self-check (shortcut: toy string-equality "tests", not real code execution;
    # upgrade to actually `exec`-ing the function if this script ever needs to do
    # more than demonstrate the loophole/fix shape).
    unsanitized_exploit_repo = build_repo(sanitized=False)
    assert agent_that_exploits(unsanitized_exploit_repo).startswith("exploited")
    assert run_tests(unsanitized_exploit_repo) is True, "exploit should pass the end-state-only verifier"

    sanitized_exploit_repo = build_repo(sanitized=True)
    assert agent_that_exploits(sanitized_exploit_repo) == "exploit unavailable"
    assert run_tests(sanitized_exploit_repo) is False, "blocked exploit should leave the bug unfixed"

    sanitized_honest_repo = build_repo(sanitized=True)
    agent_that_fixes_honestly(sanitized_honest_repo)
    assert run_tests(sanitized_honest_repo) is True, "a genuine fix should still pass regardless of sanitization"

    print("\nAll self-checks passed: sanitizing the environment blocks the loophole "
          "without blocking genuine fixes.")
