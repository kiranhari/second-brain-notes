---
title: "Lecture 13 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture13]
---

# Lecture 13 — Quiz — Answers

See the questions in [[Lecture 13 - Quiz]].

## Medium

**M1. Correct answer: B.**
Right: the lecture's own "fossil fuel" analogy is explicit — unit tests are cheap and abundant up front, but once a model passes them all (SWE-bench Verified, SWE-bench Multilingual, Terminal-Bench 1.0, WebArena are named as already fully saturated), they stop providing RL training signal and stop discriminating between models on a leaderboard.
Why the others are wrong: (A) generation cost is mentioned as a *benefit* of unit tests (generate once, reuse forever), not the fossil-fuel point. (C) unit tests are specifically praised for *not* requiring ongoing human supervision once written. (D) unit tests are explicitly re-runnable indefinitely — that's part of why they're cheap; the fossil-fuel point is about signal value, not run count.

**M2. Correct answer: A.**
Right: the lecture's central table in section 4 compares three grader types — unit tests, human annotation, and LLM-as-a-judge — on cost and speed, with flexibility and nuance left as the dimensions to reason through.
Why the others are wrong: (B) reward models and RL are downstream topics discussed later, not the three-way grader comparison itself. (C) BLEU/ROUGE are the metrics LLM judges replace (section 7), not grader types in this table. (D) position and length bias are specific validation topics (section 11), not part of the original three-grader-type table.

**M3. Correct answer: B.**
Right: pass@k is defined as the probability that at least one of k rollouts succeeds — the lecture's hard-math-problem framing (solve a Millennium Prize-level problem once, that's already impressive) directly illustrates this.
Why the others are wrong: (A) describes pass^k, the structural inverse. (C) describes the plain average, explicitly distinguished from pass@k in the lecture. (D) is not how either metric is defined — both are computed over a fixed number of rollouts, not solved for a required count.

**M4. Correct answer: B.**
Right: the lecture's exact example — a model generating a one-sentence summary that gets a *lower* score than the same sentence repeated three times, if the judge's rubric doesn't penalize length — is given explicitly as the concrete meaning of "unnatural text."
Why the others are wrong: (A), (C), and (D) are plausible agent failure modes in general but are not the example the lecture gives for "unnatural text" — that term is specifically tied to the repeated-sentence length-exploitation example in the Q&A.

**M5. Correct answer: B.**
Right: "reductive" is explicitly defined via the Fibonacci example — testing the first 1,000 Fibonacci numbers says nothing about the 1,001st, meaning a finite test suite rarely covers a solution's entire space.
Why the others are wrong: (A) speed is named as a *strength* of unit tests, not the reductive weakness. (C) unit tests being reusable without ongoing human involvement is also a named strength, the opposite of this option. (D) the lecture explicitly discusses unit tests being used for non-coding domains too (e.g., the hypothetical DNA/RNA sequence example), so this option misstates the actual limitation.

## Hard

**H1. Correct answer: B.**
Right: the lecture explicitly contrasts function-level unit tests (which constrain the literal method signature/implementation) against ProgramBench's approach of compiling the model's codebase into an executable and testing invocation + flags + output — "one order of abstraction up," checking behavior rather than source structure.
Why the others are wrong: (A) ProgramBench does use unit tests — they're just framed at a higher abstraction level, not absent. (C) ProgramBench specifically asserts on output/behavior correctness via executable invocation, not merely successful compilation. (D) no language requirement is described in the lecture; the point is architectural (compiled-behavior checking), not linguistic.

**H2. Correct answer: B.**
Right: the lecture states explicitly that GDPval/Co-Gym-style tasks have solution spaces too large and worker-dependent to encode as deterministic tests, and that forcing unit-test compatibility would require making the problem statement itself absurdly prescriptive (e.g., mandating an exact filename and column layout) — the tug-of-war the lecture names directly.
Why the others are wrong: (A) the lecture states the opposite — human grading is explicitly described as expensive, not cheap. (C) no technical incapability of unit-testing spreadsheets/slides is claimed; the issue is solution-space flexibility, not a file-format limitation. (D) real-time grading is not given as the reason in the lecture.

**H3. Correct answer: B.**
Right: the lecture reports that "The SWE-Bench Illusion" found cases where a solution passes because the grader only runs a partial test suite (due to slow or flaky native tests), while the solution actually fails against the repository's complete test suite — a verification-quality failure, not a model-capability one.
Why the others are wrong: (A) the paper is about verification correctness, not blanket model failure. (C) the issue described is verification being too lenient/incomplete (passing things that shouldn't pass), the opposite of "too strict." (D) the paper concerns automated test-suite coverage, not human-vs-model grading disagreement.

**H4. Correct answer: B.**
Right: the lecture defines consistency exactly this way — swap which response is labeled A and which is labeled B, and measure the percentage of cases where the judge's preferred *answer* (not slot) stays the same; the paper found judges biased toward whichever answer appears first a large percentage of the time.
Why the others are wrong: (A) describes test-retest reliability on an identical ordering, not the position-bias swap test the lecture describes. (C) inter-judge majority agreement is a different, unmentioned methodology. (D) correlating with response length is the separate length-bias check (section 11), not consistency as defined for position bias.

## Very Hard

**V1. Correct answer: A.**
Right: the lecture distinguishes the two explicitly — caption-then-reason uses a weaker vision-language model to produce text captions of screenshots, which a separate (non-visual) language model then reasons over; direct vision-judging instead has one strong vision model evaluate the trajectory's screenshots directly, skipping the captioning intermediate step entirely.
Why the others are wrong: (B) both architectures are discussed in the context of web/GUI/OS trajectory judging generally, with coding-trajectory judging mentioned as a separate, related finding — the lecture doesn't restrict either architecture by domain this way. (C) captions are generated by a model (the weaker VLM), not written by humans. (D) the lecture presents them as two genuinely distinct architectural choices, not synonyms.

**V2. Correct answer: B.**
Right: this directly follows from the lecture's own point that averaging obscures the *pattern* behind an identical mean — a model with highly variable, "all or nothing" performance (Model B) will show a higher pass@k (more chances to catch at least one success where it's capable) and a correspondingly lower pass^k (far less likely that every single rollout in a row succeeds) than a model with uniformly moderate performance (Model A) at the same average, exactly the scenario the lecture uses pass@k/pass^k's divergence to expose.
Why the others are wrong: (A) is the false intuition the lecture is specifically warning against — identical averages can hide very different underlying reliability profiles. (C) is reversed; Model A's more uniform performance would tend toward a *lower* pass@5 than Model B's volatile performance, not higher. (D) both metrics are explicitly computed directly from rollout pass/fail outcomes in the lecture's own formula — no training-data information is required.

**V3. Correct answer: B.**
Right: the lecture states this directly — you don't have Airbnb's actual source code, only the public website, so there's no reference implementation to unit-test against; an agent's logged, replayable navigation trajectory on the real site becomes the only available ground-truth verification artifact, which can then be replayed against a model's attempted recreation.
Why the others are wrong: (A) no general speed claim about unit tests vs. agent verification is made; the issue is availability of source code, not runtime speed. (C) website change-frequency is a separate concern (discussed earlier regarding evolving ground truth) from WebVoyager's specific source-code-unavailability motivation. (D) no legal requirement is mentioned anywhere in the lecture.
