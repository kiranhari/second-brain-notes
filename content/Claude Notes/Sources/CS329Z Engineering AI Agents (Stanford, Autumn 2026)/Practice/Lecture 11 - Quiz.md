---
title: "Lecture 11 - Quiz"
tags: [practice, quiz, cs329z, lecture11]
---

# Lecture 11 — Quiz

No answers here — see [[Lecture 11 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the main risk of training a model only on trajectories where the agent succeeded?
A. The model will overfit to the specific hardware the trajectories ran on
B. The trajectory distribution gets biased toward whatever the teacher model could already solve
C. The model will become too slow at inference time
D. Successful trajectories always contain more tokens than failed ones, raising training cost

**M2.** In the lecture's funnel framework, what does it mean for a task to be "valid"?
A. The task has been used in at least one published benchmark
B. The verifier is reliable and aligned with the problem statement
C. The model has solved the task at least once
D. The task was created by a human rather than synthetically

**M3.** What made the original SWE-bench Verified annotation process find that a task was poorly specified?
A. The problem statement didn't include a code diff
B. The problem statement was missing information that the unit test implicitly required, such as an exact error message
C. The repository had fewer than 100 stars on GitHub
D. The task took more than 10 minutes for a human to solve

**M4.** In the lecture's description of why RL needs "learnable" tasks, what rollout outcome produces no usable gradient signal?
A. The model succeeds on exactly half of the rollouts
B. The model succeeds on 0 of N rollouts, or on all N of N rollouts
C. The model succeeds on any rollout at all
D. The rollouts take longer than expected to execute

**M5.** What is the main idea behind "self-evolving curricula" as described for WebRL and similar approaches?
A. The model is shown a fixed, unchanging set of tasks for the entire training run
B. Human annotators manually write new harder tasks every week
C. The task pool is periodically re-filtered or regenerated so previously-too-hard tasks enter training once the model can partially solve them
D. The model is only ever trained on tasks it has already mastered

## Hard

**H1.** A team filters its coding-task eval set to remove tasks with exposed Git history and hard-coded error-message checks. After filtering, the model's measured accuracy drops from 70% to 58%. What is the most likely correct interpretation, per the lecture's SWE-Prime discussion?
A. The filtering process introduced a bug and should be reverted
B. The original 70% was partly inflated by the model exploiting loopholes that the filtering removed
C. The model genuinely got worse at coding during the filtering process
D. A 12-point drop always indicates the eval set is now too small to be statistically valid

**H2.** DAPO's approach to generating harder training tasks, as described in the lecture, differs from simply collecting an entirely new, harder task pool. What does DAPO do instead?
A. It keeps the environment/task set largely fixed and rewrites the problem statement to withhold information
B. It replaces failing tasks with tasks from a different programming language
C. It increases the number of rollouts per task until the task becomes harder by definition
D. It lowers the reward threshold required to count as a success

**H3.** SWE-smith trains across 128 repositories. The lecture states that success-only trajectory filtering reduces effective training coverage to only 40 of those repositories. What is the most precise explanation for why this happens?
A. The other 88 repositories do not have valid licenses for training data
B. Success-only filtering keeps tasks the teacher model could already solve, and solvable tasks cluster unevenly across repos, so harder repos get systematically underrepresented or dropped
C. SWE-smith's data generation pipeline only supports 40 repositories at a time
D. The 88 excluded repositories all failed the validity filter due to unreliable verifiers

**H4.** A trajectory successfully solves a SWE-bench-style task overall, but partway through, it makes a syntax error, then makes a second error while trying to fix the first, before eventually recovering and succeeding. According to SWE-Prime's "masking low-quality actions" approach, what should be done when using this trajectory for SFT?
A. Discard the entire trajectory since it contains errors
B. Train on the entire trajectory unmodified, since the final outcome was a success
C. Train only on the higher-quality actions within the trajectory, masking out the erroneous intermediate steps
D. Replace the erroneous actions with actions from a different, unrelated trajectory

## Very Hard

**V1.** A student argues that if compute were truly infinite, the "learnable" filtering step in the lecture's funnel would become unnecessary. Based on the lecture's framing of why learnability matters for RL, what is the strongest counterargument?
A. Infinite compute would let you train on 0/N and N/N tasks until they eventually become learnable
B. A task with 0/N or N/N outcomes provides no gradient signal regardless of compute spent, because the issue is a lack of outcome variance to learn from, not a lack of training steps
C. Infinite compute always converts invalid tasks into valid ones
D. Learnability is only a concern for coding tasks, not for other agent domains

**V2.** LIMI trains separate, smaller specialist models for web-agent and coding-agent tasks rather than one generalist model on a larger mixed pool, and shows this beats a single-model baseline on its benchmark. What caveat does the lecture explicitly attach to this result?
A. LIMI's specialist models cannot be deployed behind a single serving layer
B. The benchmark used has relatively few tasks, and the evaluation may not reflect true general-purpose coding-agent breadth
C. LIMI only works for models under 1 billion parameters
D. The specialist models require more total compute than the generalist model, despite the smaller dataset

**V3.** In the Q&A, a student points out that if a task-generation model in a self-evolving curriculum (like WebRL) can observe the live test-set websites, it could generate "new" training tasks that are thinly disguised copies of test tasks. What does the lecture identify as the correct way to prevent this?
A. Automated monitors always catch this type of contamination without human involvement
B. This is fundamentally a human/practitioner responsibility — maintaining a clean air-gap between test-set and train-set content, since "in distribution" should not come to mean "inspired by the test set"
C. The RL algorithm's reward function automatically penalizes any task resembling the test set
D. This type of contamination is impossible as long as the generation model is smaller than the policy model
