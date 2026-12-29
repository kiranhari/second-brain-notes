---
title: "Lecture 9 - First-Principles Assignments - Answers"
tags: [practice, first-principles, answers, cs329z, lecture9]
---

# Lecture 9 — First-Principles Assignments — Answers

See the assignments in [[Lecture 9 - First-Principles Assignments]]. Compare your own answers against these before reading the main note's "First-principles breakdown" section, if you haven't already.

## Assignment 1 — The optimizer-trustworthiness claim

1. **Plain restatement**: a higher number from your eval function means the system is doing its real job better.
2. **One assumption**: that the metric cannot be satisfied except by genuinely doing the real task well — i.e., that there's no cheaper, exploitable shortcut to a higher score.
3. **Ground truths needed**: any optimization process (prompt-rewriting or gradient-based) will push toward whatever maximizes the measured signal, with no inherent preference for "the real reason the signal should rise" versus "any gap between the signal and reality that's easier to exploit."
4. **Rebuilt plainly**: "score went up" means "got better" only when the metric is a faithful, non-gameable stand-in for the real goal. The moment a cheaper way to satisfy the metric exists than actually solving the task, a sufficiently thorough optimizer will tend to find it — not through malice, but because that's definitionally what optimization does.
5. **Boundary**: Exercise 5 in [[Lecture 9 - Exercises - Answers]] (the "contains the word 'sorry'" empathy metric) is a realistic failure case — any method in this lecture (GEPA, OPRO, even RL with that metric as reward) would likely converge on reflexive, hollow apologies rather than genuine empathetic support, because that's the cheapest way to maximize the measured score.

**Claude's own first-principles breakdown found**: the direct link to Ryan's own Q&A admission that optimizing against an eval "could reward hack, and in fact does do some weird things sometimes" — this is the lecture's own instructor flagging this risk about his own core methods, not an outside critique. If your answer didn't connect this to that specific moment in the transcript, that's worth adding.

## Assignment 2 — Weight optimization as "strictly more powerful"

1. **Plain restatement**: updating model weights can in principle teach a system more than editing its prompt ever could, so given the choice, always update the weights.
2. **One assumption**: that "able to" means only "technically possible in principle," rather than "practical given your actual constraints" — the claim quietly assumes resources (fine-tuning access, GPU-hours, sufficient training data, time) are not scarce.
3. **Ground truths needed**: for this to be good *practical* advice, you'd need fine-tuning access on whatever model you're using, enough compute and data to actually run a training pipeline, and enough time before you need results that a training run's slower iteration cycle doesn't matter.
4. **Rebuilt plainly**: weight optimization may be "more powerful" in the sense of being able to instill genuinely new capability or deeply ingrained behavior that a prompt alone can't reliably produce (especially per section 14's point that context optimization can simply fail on small, non-prompt-sensitive models) — but "more powerful in principle" and "the right choice for your actual situation" are different claims. The lecture's own closing framework (API access, re-optimization frequency, rollout cost) lists concrete practical constraints that override raw "power" as the deciding factor.
5. **Boundary**: a team using a frontier API-only model (no fine-tuning access at all) that needs to ship a fix for a bug report *today* would be making a serious mistake chasing weight optimization — the "more powerful" method is simply unavailable to them, and the lecture's own GEPA-vs-GRPO sample-efficiency comparison shows context optimization might even outperform weight optimization per-rollout in exactly this kind of situation anyway.

**Claude's own first-principles breakdown found**: the specific empirical hedge from Ryan's own Q&A speculation that on-policy distillation and SFT "might converge... in the limit if you're spending a lot of compute" — explicitly flagged as unproven intuition, not a cited result. If your answer treated "weight optimization wins eventually" as settled fact rather than speculation, revisit that distinction.

## Assignment 3 — Pareto-frontier candidate selection

1. **Plain restatement**: don't just keep the one prompt with the highest average score — keep every prompt that isn't beaten on every single task by some other prompt.
2. **One assumption**: that different tasks in your devset genuinely require different strengths — i.e., that no single prompt is simply best at everything.
3. **Ground truths needed**: the devset's tasks need enough diversity that at least some tasks have different "winning" prompts — if every task in your devset were essentially the same task restated, one prompt would dominate everywhere and Pareto filtering would just degenerate into "keep the single best one," providing no extra value.
4. **Rebuilt plainly**: keeping a "worse on average" prompt is the right call specifically when it's the *only* prompt solving some task(s) that the higher-average prompt misses — discarding it means permanently losing the ability to solve those tasks, which no later "merge" or "mutation" step can recover if the specialist itself is gone from the pool.
5. **Boundary**: if your devset tasks are highly homogeneous (very similar difficulty and skill requirements), Pareto filtering adds complexity without benefit — you'd likely converge on keeping one dominant prompt anyway, and the overhead of tracking a frontier would be wasted. The technique's value scales with how genuinely heterogeneous your task distribution is, which matches the lecture's own framing of GEPA's pool size being "limited by the amount of tasks in your evaluation set."

**Claude's own first-principles breakdown found**: no direct parallel in the main note's own first-principles section (which focused on metric trustworthiness and power-vs-practicality), but this assignment connects most directly to Exercise 2 in [[Lecture 9 - Exercises - Answers]] — worth cross-referencing your answer there.

## Assignment 4 — On-policy sampling as the key ingredient

1. **Plain restatement**: on-policy distillation beats SFT specifically because it trains on the student's own generated attempts rather than the teacher's.
2. **One assumption**: that on-policy sampling, rather than reward density, is the operative variable driving the improvement — i.e., that these two differences aren't conflated.
3. **Ground truths needed**: for this specific claim (sampling policy is the cause) to be correct rather than reward density, you'd need evidence isolating the two variables — but the lecture's own three-way comparison shows RL is *also* on-policy yet still underperforms on-policy distillation in the Qwen3 AIME numbers (67% vs. 74%), which complicates a pure "on-policy sampling is the whole story" claim.
4. **Rebuilt plainly**: per the lecture's comparison table, SFT's weakness is being **off-policy** (training on a teacher's trajectory the student didn't generate, so corrections don't target the student's actual failure points) with **dense** reward; RL's weakness is being on-policy but **sparse** (only a whole-trajectory signal, no localized feedback on which token went wrong). On-policy distillation fixes *both* simultaneously — on-policy sampling (like RL) *and* dense, per-token reward (like SFT) — so the claim as stated ("on-policy sampling is *the* reason") is only half right; the lecture's own numbers (RL already on-policy but still behind on-policy distillation) suggest dense reward is doing real, independent work too.
5. **Boundary**: the lecture's own comparison table directly answers this — on-policy sampling alone (that's exactly what RL already is) is *not* sufficient to match on-policy distillation's benefits, since RL scored lower (67%) than on-policy distillation (74%) despite both being on-policy. Dense, per-token reward from a white-box teacher appears to be doing meaningful additional work beyond on-policy sampling by itself.

**Claude's own first-principles breakdown found**: this assignment surfaces a genuine subtlety the main note's prose doesn't spell out explicitly as its own first-principles claim — worth treating this as a direct addition to the main note's analysis, not just a check against it.

## Assignment 5 — Agents as optimizers

1. **Plain restatement**: letting an agent modify its own harness or code is really just an automated wrapper around the same "try variants, score them, keep what works" loop as GEPA or GRPO, not something categorically new.
2. **One assumption**: that *what varies* across all these methods is comparable in kind — i.e., that editing prompt text (GEPA) and editing arbitrary harness/tool code (Darwin Gödel Machine) are differences of degree, not of kind.
3. **Ground truths needed**: for the claim to be true, the *search space* an agent can modify when optimizing its own harness would need to be no richer than the search space GEPA operates over (prompt text and module composition) — but the lecture describes the Darwin Gödel Machine discovering things like "compact context when you hit the context limit" and "more granular file viewing," which are structural/architectural changes to tool behavior, not text the model is shown.
4. **Rebuilt plainly**: GEPA can only ever change *what the model is told* — it cannot add a new tool, change how context is compacted, or alter the agent's execution loop, because none of that is expressible as prompt text alone. A self-modifying agent editing its own harness code operates over a genuinely larger space — it can add capabilities (new tools, new compaction logic, new file-viewing granularity) that no prompt rewrite could ever produce, because these are changes to the *system* itself (the system pillar from section 2), not changes to how the system is instructed.
5. **Boundary**: the claim *does* collapse back to "just another instance of the same pattern" at the level of the *outer loop* — propose a variant, evaluate it against a metric, keep what scores well, discard what doesn't, repeat — which the Darwin Gödel Machine, meta-harness, and auto-research papers all share with GEPA's evolutionary loop and GRPO's rollout-score-update cycle. The genuine difference is only in *what's being varied* (harness code and tool architecture, vs. prompt text, vs. model weights), not in the meta-level search strategy — so the claim is right about the "outer loop" being the same universal pattern, but wrong if it implies the *expressive power* of what can be discovered is also the same.

**Claude's own first-principles breakdown found**: the main note's own first-principles section doesn't address this specific question directly (it focuses on metric trust and power-vs-practicality); this assignment extends the note's analysis into new territory — specifically, that nearly every method across the entire lecture (sections 4 through 13) shares one universal mechanical pattern (generate variants → score against a held-out signal → keep what works), differing only in what is varied and how scoring is computed, which is itself worth writing down as a standalone observation about this lecture as a whole.
</content>
