---
title: "Lecture 11 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture11]
---

# Lecture 11 — Quiz — Answers

See the questions in [[Lecture 11 - Quiz]].

## Medium

**M1. Correct: B**
The lecture's central, repeated finding (Code World Models, SWE-smith) is that success-only filtering biases the trajectory distribution toward whatever the teacher model can already solve.
- A is wrong: hardware isn't mentioned anywhere in the lecture's discussion of this risk.
- C is wrong: inference speed isn't the concern — the concern is what the model learns, not how fast it runs afterward.
- D is wrong: token count/training cost isn't the stated mechanism; the mechanism is distributional bias in *what* gets learned.

**M2. Correct: B**
Validity means the verifier is reliable and aligned with the problem statement — the Goldilocks zone of not too vague, not over-specified.
- A is wrong: being published in a benchmark says nothing about verifier reliability.
- C is wrong: that describes learnability/success, a separate concept from validity.
- D is wrong: human-vs-synthetic origin is irrelevant to validity as the lecture defines it.

**M3. Correct: B**
The scikit-learn example: the unit test expected an exact error message string that was never specified in the GitHub issue — the verification required information the problem statement didn't provide.
- A is wrong: missing a code diff isn't the issue described; the issue is a missing error-message specification.
- C and D are wrong: star count and solve time are not quality criteria the annotators used.

**M4. Correct: B**
A task solved on 0 of N or N of N rollouts produces no variance to calculate a meaningful gradient update from.
- A is wrong: exactly half succeeding is actually a good learnable case, not a failure case.
- C is wrong: succeeding on "any rollout at all" includes N/N, which the lecture explicitly says is not learnable.
- D is wrong: execution time isn't the learnability criterion discussed.

**M5. Correct: C**
Self-evolving curricula periodically re-check (or regenerate) the task pool so tasks that were too hard before become part of training once the model's improved checkpoint can partially solve them.
- A is wrong: a fixed, never-updated task set is the opposite of what "self-evolving" means here.
- B is wrong: the lecture's self-evolving examples are automated, not manually curated by humans weekly.
- D is wrong: training only on already-mastered tasks (N/N) is explicitly called out as unlearnable, providing no signal.

## Hard

**H1. Correct: B**
Removing exploitable loopholes (exposed Git history, hard-coded error messages) and seeing the score drop means part of the original 70% came from the model exploiting those loopholes rather than genuinely solving tasks — exactly SWE-Prime's diagnostic logic.
- A is wrong: a drop here is the *expected*, correct signal, not evidence of a bug.
- C is wrong: the model's underlying capability didn't change during filtering; only the eval's tolerance for cheating changed.
- D is wrong: the lecture gives no blanket statistical-validity rule tied to a specific point drop.

**H2. Correct: A**
DAPO keeps the environment/task set largely fixed and instead rewrites the problem statement to withhold information, making an already-solvable task harder without creating an entirely new task.
- B, C, and D describe mechanisms not discussed in the lecture's account of DAPO.

**H3. Correct: B**
Success-only filtering keeps whatever the teacher model could already solve; because solvability isn't evenly spread across all 128 repos, harder repos get systematically underrepresented, collapsing effective coverage to 40.
- A is wrong: licensing isn't mentioned as a factor anywhere in this lecture.
- C is wrong: SWE-smith's generation pipeline spans all 128 repos; the 40-repo collapse happens at the *filtering* stage, not generation.
- D is wrong: the 88 excluded repos aren't described as failing a validity check — they're excluded by the success-bias mechanism, a distinct, learnability/selection-stage problem.

**H4. Correct: C**
SWE-Prime's masking approach trains only on the higher-quality actions within a trajectory, excluding the erroneous intermediate steps, even when the overall trajectory succeeded.
- A is wrong: the lecture's point is specifically that you don't need to discard the whole trajectory — you can salvage the good parts.
- B is wrong: training on the whole trajectory unmodified is exactly the naive approach the lecture says causes the model to imitate bad micro-behaviors.
- D is wrong: splicing in unrelated actions from a different trajectory isn't part of SWE-Prime's method as described.

## Very Hard

**V1. Correct: B**
Learnability is about the *informational* content of the rollout outcomes (is there variance to learn from), not about how many resources are spent training on a task — infinite compute spent on a 0/N or N/N task still yields nothing because there's no outcome variance to compute a gradient from.
- A is wrong: more training steps on a task don't change whether that specific checkpoint happens to produce a mix of successes and failures; learnability has to be re-measured against the model, not forced by spending more compute on the same task in isolation.
- C is wrong: validity (verifier reliability) and compute are unrelated; more compute doesn't fix a broken verifier.
- D is wrong: the lecture discusses learnability across both coding (LEGO-RL) and web-agent (WebRL) domains — it's a general RL concept, not coding-specific.

**V2. Correct: B**
Yang explicitly flags that LIMI's benchmark has relatively few tasks and that the evaluation may not reflect true general-purpose coding-agent breadth, so the strong numbers may partly reflect a narrower eval rather than genuine domain generality.
- A, C, and D describe constraints or claims the lecture does not make about LIMI.

**V3. Correct: B**
Yang's answer to this exact Q&A point is that maintaining a clean air-gap between test-set and train-set content is ultimately a human/practitioner responsibility — the pipeline does not enforce this automatically, and "in distribution" should not quietly come to mean "inspired by the test set."
- A is wrong: the lecture does not claim automated monitors reliably catch this specific contamination pattern on their own.
- C is wrong: no such automatic reward-function penalty is described in the lecture.
- D is wrong: model size relative to the policy model is not presented as a safeguard against this failure mode.
