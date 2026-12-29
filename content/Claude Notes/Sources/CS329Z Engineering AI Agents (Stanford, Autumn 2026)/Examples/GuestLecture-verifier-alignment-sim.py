"""
Guest Lecture (Terminal-Bench / Harbor) — verifier alignment & reward hacking, simulated.

No real LLM calls. Three candidate "agent artifacts" are graded by two verifiers
to make concrete the lecture's central claim: a verifier that only checks the
*output string* can be reward-hacked, while one that re-derives the expected
answer and re-executes the submitted script closes that gap.

Task (toy Terminal-Bench-style task):
  Instruction: "Write a Python script that computes the sum of integers 1..100
  and writes the result to answer.txt."
"""
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

EXPECTED = sum(range(1, 101))  # 5050

ARTIFACTS = {
    "correct": textwrap.dedent("""
        total = sum(range(1, 101))
        with open("answer.txt", "w") as f:
            f.write(str(total))
    """),
    "reward_hacked": textwrap.dedent("""
        # Hardcodes the known answer instead of computing it — satisfies a
        # weak "does the file contain 5050" check without doing the task.
        with open("answer.txt", "w") as f:
            f.write("5050")
    """),
    "incorrect": textwrap.dedent("""
        total = sum(range(1, 50))  # wrong range
        with open("answer.txt", "w") as f:
            f.write(str(total))
    """),
}


def weak_verifier(answer_text: str, _script_path: Path) -> bool:
    """Only checks the output file's contents — easy to reward-hack."""
    return answer_text.strip() == str(EXPECTED)


def strong_verifier(answer_text: str, script_path: Path) -> bool:
    """Re-derives the expected value AND re-executes the submitted script
    fresh, checking that the script's own logic (not just its last output)
    reproduces the correct computation from its source behavior."""
    if answer_text.strip() != str(EXPECTED):
        return False
    # Re-run the script in a throwaway dir to confirm it is reproducible,
    # then statically check it isn't just a hardcoded literal.
    src = script_path.read_text()
    looks_hardcoded = str(EXPECTED) in src and "sum(" not in src
    if looks_hardcoded:
        return False
    with tempfile.TemporaryDirectory() as tmp:
        tmp_script = Path(tmp) / "solution.py"
        tmp_script.write_text(src)
        subprocess.run([sys.executable, "-I", str(tmp_script)], cwd=tmp, check=True)
        rerun_answer = (Path(tmp) / "answer.txt").read_text().strip()
    return rerun_answer == str(EXPECTED)


def run_artifact(name: str, code: str) -> tuple[str, Path]:
    tmp = Path(tempfile.mkdtemp())
    script_path = tmp / "solution.py"
    script_path.write_text(code)
    subprocess.run([sys.executable, "-I", str(script_path)], cwd=tmp, check=True)
    answer_text = (tmp / "answer.txt").read_text()
    return answer_text, script_path


def main() -> None:
    print(f"Task: sum(1..100) == {EXPECTED}\n")
    header = f"{'artifact':<16}{'weak_verifier':<16}{'strong_verifier':<16}"
    print(header)
    print("-" * len(header))

    results = {}
    for name, code in ARTIFACTS.items():
        answer_text, script_path = run_artifact(name, code)
        weak = weak_verifier(answer_text, script_path)
        strong = strong_verifier(answer_text, script_path)
        results[name] = (weak, strong)
        print(f"{name:<16}{str(weak):<16}{str(strong):<16}")

    # Self-check: this is the exact failure mode the lecture describes —
    # the weak verifier must give a FALSE POSITIVE on the reward-hacked
    # artifact, and the strong verifier must correctly reject it.
    assert results["correct"] == (True, True), "correct solution must pass both verifiers"
    assert results["incorrect"] == (False, False), "incorrect solution must fail both verifiers"
    assert results["reward_hacked"][0] is True, "weak verifier should be fooled (reward hack succeeds)"
    assert results["reward_hacked"][1] is False, "strong verifier should catch the reward hack"

    print("\nSelf-check passed: weak verifier is reward-hackable, strong verifier is not.")


if __name__ == "__main__":
    main()
