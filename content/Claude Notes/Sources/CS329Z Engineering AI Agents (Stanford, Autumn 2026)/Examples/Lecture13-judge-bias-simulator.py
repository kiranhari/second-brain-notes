"""
Lecture 13 worked example: LLM-as-a-judge bias simulator + pass@k vs pass^k calculator.

Stanford CS329Z, Lecture 13 ("LLM-as-a-Judge: How to Grade AI Agents") describes two
well-documented LLM-judge biases (position bias, length bias) and two ways to report
nondeterministic multi-rollout results (pass@k, pass^k). This script does NOT call a
real LLM API -- it hard-codes a deterministic, rule-based toy "judge" that intentionally
reproduces the two biases, then measures them the way the lecture's cited papers do:
  - Position bias: swap answer order, measure how often the verdict flips
    (Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena").
  - Length bias: compare scores with and without a length-matching control
    (Dubois et al., "Length-Controlled AlpacaEval").
It then computes pass@k and pass^k combinatorially (order-agnostic, per the original
HumanEval pass@k formulation) over a small synthetic set of pass/fail rollouts, and
shows how both diverge from a plain average on identical raw data.

Run: python3 -I Lecture13-judge-bias-simulator.py
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from math import comb


# ---------------------------------------------------------------------------
# 1. Toy judge: deliberately reproduces position bias and length bias.
# ---------------------------------------------------------------------------

@dataclass
class Answer:
    text: str
    quality: float  # ground-truth quality, 0-1, hidden from the judge


def toy_judge(first: Answer, second: Answer) -> str:
    """Pick 'first' or 'second'. Biased: prefers whichever is shown first on a
    near-tie, and prefers longer text past a length threshold, regardless of
    quality -- mirroring the lecture's "unnatural text" reward-hacking example
    (a repeated sentence scoring higher than a single clean one)."""
    LENGTH_BONUS_THRESHOLD = 40
    LENGTH_BONUS = 0.15
    POSITION_BONUS = 0.05  # small thumb on the scale for whichever is "first"

    def score(ans: Answer, is_first: bool) -> float:
        s = ans.quality
        if len(ans.text) > LENGTH_BONUS_THRESHOLD:
            s += LENGTH_BONUS
        if is_first:
            s += POSITION_BONUS
        return s

    return "first" if score(first, True) >= score(second, False) else "second"


# ---------------------------------------------------------------------------
# 2. Position bias: swap-consistency test (Chatbot Arena methodology).
# ---------------------------------------------------------------------------

def position_bias_flip_rate(pairs: list[tuple[Answer, Answer]]) -> float:
    """For each pair, judge both orderings. A 'flip' = the judge's preferred
    *answer* (not slot) changes depending on which slot it was shown in."""
    flips = 0
    for a, b in pairs:
        verdict_ab = toy_judge(a, b)       # a shown first
        verdict_ba = toy_judge(b, a)       # b shown first
        preferred_ab = a if verdict_ab == "first" else b
        preferred_ba = b if verdict_ba == "first" else a
        if preferred_ab is not preferred_ba:
            flips += 1
    return flips / len(pairs)


# ---------------------------------------------------------------------------
# 3. Length bias: score with vs. without a length-matching control.
# ---------------------------------------------------------------------------

def length_controlled_score(ans: Answer, reference_length: int) -> float:
    """Score as the toy judge would, but with text padded/trimmed to match a
    reference length first -- removing the length-bonus confound entirely."""
    padded = ans.text.ljust(reference_length, ".")[:reference_length]
    controlled = Answer(text=padded, quality=ans.quality)
    LENGTH_BONUS_THRESHOLD = 40
    LENGTH_BONUS = 0.15
    s = controlled.quality
    if len(controlled.text) > LENGTH_BONUS_THRESHOLD:
        s += LENGTH_BONUS
    return s


def length_bias_delta(short_good: Answer, long_mediocre: Answer) -> tuple[float, float]:
    """Return (uncontrolled score gap, length-controlled score gap) between a
    short, higher-quality answer and a longer, lower-quality one. The lecture's
    claim: uncontrolled, the longer answer scores higher despite worse quality;
    length-controlled, the gap should shrink toward reflecting quality alone."""
    LENGTH_BONUS_THRESHOLD = 40
    LENGTH_BONUS = 0.15

    def raw(ans: Answer) -> float:
        s = ans.quality
        if len(ans.text) > LENGTH_BONUS_THRESHOLD:
            s += LENGTH_BONUS
        return s

    uncontrolled_gap = raw(long_mediocre) - raw(short_good)

    ref_len = min(len(short_good.text), len(long_mediocre.text))
    controlled_gap = (
        length_controlled_score(long_mediocre, ref_len)
        - length_controlled_score(short_good, ref_len)
    )
    return uncontrolled_gap, controlled_gap


# ---------------------------------------------------------------------------
# 4. pass@k and pass^k (order-agnostic combinatorial formulation).
# ---------------------------------------------------------------------------

def pass_at_k(n: int, c: int, k: int) -> float:
    """Unbiased estimator from the HumanEval paper: probability that at least
    one of k samples drawn (without replacement, order-agnostic) from n total
    rollouts, of which c succeeded, contains a success."""
    if n - c < k:
        return 1.0
    return 1.0 - comb(n - c, k) / comb(n, k)


def pass_hat_k(n: int, c: int, k: int) -> float:
    """Order-agnostic probability that ALL k of k drawn rollouts succeed."""
    if c < k:
        return 0.0
    return comb(c, k) / comb(n, k)


def plain_average(results: list[int]) -> float:
    return sum(results) / len(results)


# ---------------------------------------------------------------------------
# Main: run the three demonstrations and self-check the claimed orderings.
# ---------------------------------------------------------------------------

def main() -> None:
    print("=== 1. Position bias (swap-consistency test) ===")
    pairs = [
        (Answer("Paris is the capital of France.", 0.9),
         Answer("The capital of France is Paris.", 0.9)),  # true near-tie
        (Answer("42", 0.95), Answer("The answer is 42.", 0.9)),
        (Answer("Yes, correct.", 0.85), Answer("Correct, yes.", 0.85)),
    ]
    flip_rate = position_bias_flip_rate(pairs)
    print(f"Verdict flip rate across {len(pairs)} near-tied pairs: {flip_rate:.0%}")
    print("(A flip here means the judge's favored answer changed purely because")
    print(" of which slot -- first or second -- it was shown in: position bias.)\n")

    print("=== 2. Length bias (length-controlled comparison) ===")
    short_good = Answer("Null pointer fixed in parse().", 0.8)  # 31 chars, under threshold
    long_mediocre = Answer(
        "The fix resolves the null pointer in parse(), parse(), parse(), "
        "parse(), and parse() -- repeated for emphasis and thoroughness.",
        0.7,  # lower quality, but padded with repetition past the length threshold
    )
    uncontrolled_gap, controlled_gap = length_bias_delta(short_good, long_mediocre)
    print(f"Uncontrolled score gap (long - short):       {uncontrolled_gap:+.3f}")
    print(f"Length-controlled score gap (long - short):  {controlled_gap:+.3f}")
    print("(The lecture's claim: an uncontrolled judge scores the longer, lower-")
    print(" quality answer HIGHER; length-controlling should shrink or flip that.)\n")
    assert uncontrolled_gap > controlled_gap, (
        "Expected length control to reduce the longer answer's unfair advantage"
    )

    print("=== 3. pass@k vs. pass^k vs. plain average ===")
    n = 5          # total rollouts
    successes = 2  # how many of the 5 succeeded
    results = [1, 1, 0, 0, 0]
    avg = plain_average(results)
    print(f"Raw rollouts (n={n}, successes={successes}): {results}")
    print(f"Plain average:        {avg:.3f}")
    for k in (1, 2, 3):
        pk = pass_at_k(n, successes, k)
        ppk = pass_hat_k(n, successes, k)
        print(f"pass@{k}: {pk:.3f}   pass^{k}: {ppk:.3f}")

    # Self-check the ordering the lecture's own mixed-rollout example implies:
    # pass@k (at least one success) >= plain average >= pass^k (all succeed),
    # for k > 1 on a genuinely mixed result set.
    pk2 = pass_at_k(n, successes, 2)
    ppk2 = pass_hat_k(n, successes, 2)
    assert pk2 >= avg >= ppk2, "Expected pass@k >= average >= pass^k on mixed rollouts"
    print("\nSelf-check passed: pass@2 >= average >= pass^2, as the lecture's")
    print("mixed-success-pattern discussion (Section 12) implies.")


if __name__ == "__main__":
    main()
