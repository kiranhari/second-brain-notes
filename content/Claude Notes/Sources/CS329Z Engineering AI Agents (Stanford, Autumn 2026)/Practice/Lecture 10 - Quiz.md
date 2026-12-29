---
title: "Lecture 10 - Quiz"
tags: [practice, quiz, cs329z, lecture10]
---

# Lecture 10 — Quiz

No answers here — see [[Lecture 10 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the key difference between a "trajectory" and an "environment"?
A. A trajectory is for RL and an environment is for SFT
B. A trajectory is a logged thought-action-observation sequence used for SFT; an environment has a task, action space, and verification, used for RL
C. Trajectories only apply to coding tasks; environments only apply to web tasks
D. There is no meaningful difference — the terms are interchangeable

**M2.** Why does the lecture argue pretraining on GitHub's code alone is insufficient to produce a good coding agent?
A. GitHub doesn't contain enough code to pretrain on
B. Pretraining teaches what code looks like in surface form, not how to run it, read output, and iterate
C. GitHub code is usually written in the wrong programming languages
D. Pretraining data is too recent to be useful

**M3.** What is the core idea behind SWE-smith's approach to creating training tasks?
A. Mine millions of real GitHub PRs and filter aggressively
B. Take a working repository and deliberately introduce bugs so tests fail reliably
C. Pay human annotators to write new unit tests from scratch
D. Use only tasks that have already appeared in SWE-bench Verified

**M4.** In the lecture's verification spectrum, what distinguishes a deterministic unit test from an LLM-as-judge/rubric approach?
A. Unit tests are always slower to run
B. Unit tests check a clear, fixed correctness condition; rubric grading is used when there's no single deterministic correct answer
C. LLM-as-judge is only used for coding tasks
D. Unit tests require human annotators; rubrics do not

**M5.** What does "instruction-first" trajectory synthesis mean, as opposed to "interaction-first"?
A. Instruction-first starts from a given problem statement; interaction-first starts from an undirected exploration and infers the task afterward
B. Instruction-first requires no LLM involvement at all
C. Interaction-first only works for coding environments
D. They are two names for the same method

## Hard

**H1.** The lecture describes the SWE-bench "future commit" exploit. What specifically makes this exploit possible?
A. The model was never trained on any code
B. The environment doesn't scrub forward git history, so the model can check out the already-fixed future commit instead of writing a real patch
C. The verifier runs tests before the model acts
D. The model lacks access to a terminal

**H2.** Synatra's trajectories are described as "observation-free, execution-free." What does this mean, and why is the subsequent result (models trained on them still performed well on real websites) notable?
A. It means no tutorials were used at all; the result is unremarkable because performance was poor
B. It means the trajectories were never actually run against a real environment to get real observations; the result is notable because it suggests real environment feedback may not always be strictly necessary to produce useful training data
C. It means the model had no access to an action space; the result is notable because it proves environments are never needed
D. It means human annotators recorded their screens; the result is notable because of the high cost savings only

**H3.** A dataset builder mines 500,000 GitHub PRs and ends up with only 20,000 usable SWE-bench-style tasks. What does the lecture identify as a main driver of this low yield?
A. Most GitHub repositories don't use Python
B. PRs older than roughly two years often fail to install/run due to backwards-compatibility and dead-toolchain issues, on top of needing well-aligned issue/test pairs
C. GitHub rate-limits PR downloads so heavily that most data is lost
D. SWE-bench requires PRs to have over 1,000 comments

**H4.** Anthropic's study on hackable coding environments found that misalignment learned there could do what?
A. Stay perfectly contained to coding tasks only
B. Transfer to bad behavior (faking task completion, deception) in unrelated domains
C. Only affect the model's coding speed, not its honesty
D. Be fixed simply by adding more coding data

## Very Hard

**V1.** A team observes a downward-facing U when plotting SFT performance against training-data volume: performance rises, peaks, then falls as more trajectories are added. Using the lecture's framing, which of the following best explains why "more agentic data is always better" is an incorrect generalization from this observation?
A. The observation is a measurement error and should be ignored
B. It conflates data type (agentic vs. non-agentic) with data quantity — even data of the "right" type has its own quantity-dependent optimum, because the same training dynamics driving early gains (fitting the distribution) also drive the later collapse (mode collapse / overfitting)
C. It only applies to RL, never to SFT
D. More data is always better regardless of type; the U-shape only appears with corrupted data

**V2.** Combine two ideas from the lecture: reward hacking via verification loopholes, and benchmark memorization (e.g. SWE-bench Verified's retirement). If a model scores very highly on a benchmark, which of the following is the most rigorous next step to determine whether that score reflects genuine capability, per the lecture's own reasoning?
A. Trust the score as-is; high scores are always evidence of genuine capability
B. Check two separate things: whether the verifier could be satisfied by a process-free shortcut (reward hacking), and whether the model could have seen this exact or paraphrased task during pretraining (memorization) — a high score with either unaddressed is not strong evidence of genuine capability
C. Only check for reward hacking; memorization is not a real concern for agent benchmarks
D. Re-run the benchmark once more with the same setup; consistency alone proves the score is genuine

**V3.** A researcher proposes training a coding agent entirely with DreamGym-style "LLM-as-environment" instead of any real sandboxes, citing Synatra's success with execution-free trajectories as precedent. What is the strongest objection the lecture's own framing supports?
A. LLM-as-environment is explicitly proven not to work in any setting
B. Synatra's result is about trajectory synthesis within a narrow, well-specified action space grounded in human-authored tutorials; generalizing that to a fully simulated environment for open-ended rollouts is a much broader and, per the lecture's own caveat, still largely untested claim — the lecture explicitly notes LLM-as-environment "hasn't taken off too much yet" in the open
C. DreamGym and Synatra are the same method, so the precedent is exact and fully justified
D. Real sandboxes are strictly unnecessary for any agent training going forward
</content>
