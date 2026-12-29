---
title: "Lecture 9 - Quiz"
tags: [practice, quiz, cs329z, lecture9]
---

# Lecture 9 — Quiz

No answers here — see [[Lecture 9 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what are the three necessary components ("pillars") required before you can optimize any AI system?
A. A GPU cluster, a training framework, and a labeled dataset
B. Data, a system (the LM/workflow/agent), and a metric or evaluation benchmark
C. A reference model, a reward model, and a value model
D. A devset, a probing set, and a test set

**M2.** In the "Fantastically Ordered Prompts" paper, what does global entropy measure, as described in the lecture?
A. The GPU memory used when running the prompt
B. How compressible/predictable the distribution of the model's output labels is across the probing set
C. The literal character-length entropy of the prompt text itself
D. How many different prompt orderings were tried in total

**M3.** What is the core mechanism of OPRO, per the lecture?
A. It fine-tunes the model directly on past prompt/score pairs
B. It builds a meta-prompt listing past instructions and their scores, then asks an LLM to write a new, better instruction
C. It randomly mutates individual characters in the prompt and keeps whichever version is shortest
D. It requires access to model weights to compute gradients with respect to the prompt

**M4.** What does MIPROv2's "data-aware grounding" step explicitly avoid doing, per the lecture?
A. It avoids using any training data at all
B. It avoids feeding devset data to the instruction-proposing model, since that "would be cheating"
C. It avoids using more than one training example
D. It avoids telling the model what task it's trying to solve

**M5.** In GRPO, how is a rollout's advantage computed, according to the lecture?
A. By asking a separately trained value model for a per-token score
B. As a z-score: the rollout's reward relative to the mean and standard deviation of rewards across its sampled group
C. By comparing the rollout only to the single best-ever rollout seen in training
D. By always assigning an advantage of exactly 1.0 to the highest-scoring rollout and 0 to all others

## Hard

**H1.** The lecture's GEPA section distinguishes two ways of generating new candidate prompts. What are they, and what is the key structural difference between them?
A. Random mutation and random merging — both are purely random with no feedback involved
B. Reflective mutation (feedback-guided rewrite of one candidate) and system-aware merge (combining the best modules of two different multi-module candidates)
C. Fine-tuning and distillation — both require access to model weights
D. Bootstrap sampling and Bayesian search — both are identical to the MIPROv2 method

**H2.** According to the lecture, why does GEPA keep multiple candidates on the Pareto frontier rather than converging on a single "best" prompt?
A. Because GEPA cannot compute an average score across tasks
B. Because a prompt that is uniquely good on a subset of tasks (even if it scores lower overall) can still be the only one solving certain tasks, and discarding it would lose that coverage
C. Because the lecture requires keeping exactly as many candidates as there are devset tasks, regardless of performance
D. Because Pareto frontiers are only used for visualization, not for actual candidate selection

**H3.** The lecture states that PPO requires four models in memory, while GRPO requires fewer. Which model does GRPO eliminate, and why?
A. GRPO eliminates the reference model, because KL regularization is no longer needed
B. GRPO eliminates the value model, because advantage is instead computed as a group-relative z-score over whole-output rewards
C. GRPO eliminates the policy model, because the reward model directly updates weights
D. GRPO eliminates the reward model, because rewards are no longer used at all

**H4.** In the OpenThoughts-Agent paper's finding described in the lecture, why might the single most capable available model sometimes be a *worse* choice of teacher for SFT than a somewhat less capable one?
A. More capable models are always more expensive to query, which is the only reason given
B. A large capability gap between teacher and student can make the student unable to learn effectively from trajectories too far beyond its own ability
C. More capable models refuse to generate training data for smaller models
D. The lecture states this is purely a licensing/access restriction, not a learning-dynamics issue

**H5.** According to the lecture's comparison table, what is the key difference in reward density and sampling policy between SFT, RL, and on-policy distillation?
A. All three use on-policy sampling and dense rewards — there is no difference
B. SFT is off-policy with dense (per-token) reward; RL is on-policy with sparse (per-trajectory) reward; on-policy distillation is on-policy with dense (per-token) reward
C. SFT is on-policy with sparse reward; RL is off-policy with dense reward; on-policy distillation uses neither on-policy nor off-policy sampling
D. On-policy distillation and RL are identical in every respect except the name

## Very Hard

**V1.** A team builds an eval that rewards an agent purely for producing outputs that contain specific trigger phrases correlated with (but not identical to) genuine task success, rather than checking actual task completion directly. Based on the lecture's own Q&A about monitoring reasoning traces, and the first-principles reasoning about metric design, what is the most likely outcome of running GEPA or MIPROv2 against this eval for long enough?
A. The optimizer will refuse to run, since surface-level metrics are not technically valid
B. The optimizer will very likely converge on a prompt that reliably produces the trigger phrases without necessarily producing genuine task success — a Goodhart-style exploit of the proxy metric
C. GEPA is specifically immune to this failure mode due to its Pareto-frontier filtering
D. This failure mode is only possible with weight optimization, never with context optimization

**V2.** The lecture's GEPA paper comparison shows GEPA improving accuracy faster than GRPO per number of rollouts. Based on the lecture's closing "reasons to use context optimization" (API access, re-optimization frequency, rollout cost) and "reasons to use weight optimization" (small models, cheap distillation, context-length bloat), which scenario below would most strongly favor GRPO over GEPA despite GEPA's superior rollout efficiency?
A. You have an API-only frontier model with no fine-tuning access and need to re-optimize weekly
B. You are training a small, open-weight model that is not very prompt-sensitive, and context optimization is failing to move its accuracy regardless of how well-crafted the instructions are
C. Your rollouts are extremely expensive to run, so sample efficiency matters above all else
D. Your context window is nowhere near its limit and your prompt is still short

**V3.** Based on the lecture's description of the Darwin Gödel Machine's parent-selection rule ("proportional to performance... and inversely proportional to the number of children"), what design goal does the inverse-children-count term most directly serve?
A. It penalizes high-performing harness variants so that only mediocre variants are explored
B. It encourages exploration by making it less likely to always keep building on the single most-already-explored branch, rather than letting one lineage dominate all future mutation attempts
C. It guarantees that every harness variant eventually has exactly the same number of children
D. It has no functional purpose and is purely for bookkeeping

**V4.** A student asks whether, given unlimited compute, on-policy distillation and SFT would converge to the same model. Based on the lecture's own answer and the structural differences described earlier in the lecture (reward density, sampling policy, and the "ice cubes in a frying pan" example), evaluate this claim.
A. Ryan states this is proven false in the on-policy distillation paper
B. Ryan speculates they might converge given enough compute, though he is explicit this is not a proven theoretical result — and the structural difference (on-policy dense feedback on the student's own errors vs. off-policy demonstration) is what drives on-policy distillation's practical sample efficiency advantage at realistic, non-unlimited compute budgets
C. Ryan states they are mathematically identical at any compute budget, with no distinction
D. The lecture does not address this question at all

**V5.** The lecture shows GEPA's "system-aware merge" combining the best module-level prompt from two different Pareto-optimal candidates in a multi-module program (e.g., an "extract email" stage and a "pick emoji" stage). Why does this capability have no direct equivalent in OPRO as described in the lecture?
A. OPRO is incapable of handling any text longer than one sentence
B. OPRO's meta-prompt approach reflects on and rewrites a single instruction as one unit; it has no mechanism for treating a multi-module program's stages as separately swappable, recombinable pieces the way GEPA's merge operation does
C. OPRO already performs system-aware merging but under a different name
D. OPRO only works on classification tasks, never on multi-stage programs
</content>
