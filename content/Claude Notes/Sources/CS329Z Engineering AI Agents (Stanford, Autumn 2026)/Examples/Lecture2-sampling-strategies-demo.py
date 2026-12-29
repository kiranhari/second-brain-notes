"""
Lecture 2 worked example — decoding/sampling strategies over a toy next-token distribution.

This is a teaching simulation, not a call to a real LLM API (same spirit as
Lecture 1's Examples/Lecture1-react-vs-cot-trace.py). It hard-codes a small
next-token probability distribution — the lecture's own "I am tired, I will
take a ___" example (~9:48) — and implements, from first principles, the four
decoding strategies the lecture walks through at 7:46-16:03:

  - greedy decoding        (always the single most likely token)
  - temperature scaling    (divide logits by T before softmax, re-normalize)
  - top-k sampling         (restrict to the k most likely tokens, renormalize)
  - top-p / nucleus sampling (restrict to the smallest set whose cumulative
                               probability >= p, renormalize)

The goal is to make the *shape* of "temperature spreads out a spiky
distribution" and "top-p / top-k cut off the tail" concrete and runnable,
exactly as Michael Ryan describes them on the whiteboard, rather than only
describing them in prose.

Run with: python3 -I Lecture2-sampling-strategies-demo.py
"""

import math
import random

# shortcut: logits below are invented to roughly match the lecture's slide
# shape (a few plausible completions, a long tail of implausible ones), not
# measured from a real model. Swap in real logprobs from an API call if you
# want this to reflect a specific model's actual distribution.
TOKENS_AND_LOGITS = [
    ("nap", 3.0),
    ("break", 2.6),
    ("rest", 2.3),
    ("shower", 1.0),
    ("walk", 0.5),
    ("pill", 0.0),
    ("vacation", -0.5),
    ("trip", -1.0),
    ("nosedive", -2.0),
    ("hike", -3.0),
]


def softmax(logits):
    m = max(logits)
    exps = [math.exp(x - m) for x in logits]  # subtract max for numerical stability
    total = sum(exps)
    return [e / total for e in exps]


def distribution(temperature=1.0):
    """Apply temperature scaling to the logits, then softmax (lecture, ~9:48-10:25)."""
    assert temperature > 0, "temperature must be positive"
    scaled = [logit / temperature for _, logit in TOKENS_AND_LOGITS]
    probs = softmax(scaled)
    return list(zip((tok for tok, _ in TOKENS_AND_LOGITS), probs))


def greedy(dist):
    """Always take the single most likely token (lecture, ~9:00)."""
    return max(dist, key=lambda tp: tp[1])[0]


def top_k(dist, k):
    """Restrict to the k most likely tokens, then renormalize (lecture, ~9:20)."""
    ranked = sorted(dist, key=lambda tp: tp[1], reverse=True)[:k]
    total = sum(p for _, p in ranked)
    return [(tok, p / total) for tok, p in ranked]


def top_p(dist, p):
    """Restrict to the smallest prefix whose cumulative prob >= p, renormalize (lecture, ~9:12)."""
    ranked = sorted(dist, key=lambda tp: tp[1], reverse=True)
    kept, cum = [], 0.0
    for tok, prob in ranked:
        kept.append((tok, prob))
        cum += prob
        if cum >= p:
            break
    total = sum(p for _, p in kept)
    return [(tok, p / total) for tok, p in kept]


def sample(dist, rng):
    """Sample one token from a (token, prob) distribution."""
    r = rng.random()
    cum = 0.0
    for tok, prob in dist:
        cum += prob
        if r <= cum:
            return tok
    return dist[-1][0]  # floating-point fallback


def describe(dist, label):
    ranked = sorted(dist, key=lambda tp: tp[1], reverse=True)
    shown = ", ".join(f"{tok}={p:.3f}" for tok, p in ranked[:5])
    print(f"{label:28s} top-5: {shown}")


def main():
    rng = random.Random(7)  # fixed seed for reproducible output

    print("Prompt: 'I am tired, I will take a ___'\n")

    base = distribution(temperature=1.0)
    describe(base, "Base distribution (T=1.0)")
    assert abs(sum(p for _, p in base) - 1.0) < 1e-9, "distribution must sum to 1"

    low_t = distribution(temperature=0.3)
    describe(low_t, "Low temperature (T=0.3)")
    print("  -> low T sharpens the distribution toward the single most likely token.\n")

    high_t = distribution(temperature=2.5)
    describe(high_t, "High temperature (T=2.5)")
    print("  -> high T flattens/spreads the distribution, boosting diversity.\n")

    print(f"Greedy decode:                {greedy(base)!r}  (always picks the mode)\n")

    k5 = top_k(base, k=5)
    describe(k5, "Top-k (k=5), renormalized")
    print()

    p30 = top_p(base, p=0.30)
    describe(p30, "Top-p (p=0.30), renormalized")
    print()

    print("5 stochastic samples from the base (T=1.0) distribution:")
    draws = [sample(base, rng) for _ in range(5)]
    print(" ", draws)

    print("\n5 stochastic samples from the low-temperature (T=0.3) distribution:")
    draws_lowT = [sample(low_t, rng) for _ in range(5)]
    print(" ", draws_lowT)
    print("  -> notice how much less diverse these draws are than the T=1.0 draws above,")
    print("     matching the lecture's claim that low temperature favors predictable")
    print("     (math/code-style) output and high temperature favors diverse")
    print("     (creative-writing-style) output.")


if __name__ == "__main__":
    main()
