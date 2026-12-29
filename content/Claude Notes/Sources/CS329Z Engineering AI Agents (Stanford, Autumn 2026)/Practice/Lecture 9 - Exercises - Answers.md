---
title: "Lecture 9 - Exercises - Answers"
tags: [practice, exercises, answers, cs329z, lecture9]
---

# Lecture 9 — Exercises — Answers

See the questions in [[Lecture 9 - Exercises]].

## 1. API-only frontier model, weekly re-tuning: context or weight optimization?

This is a clean case for **context optimization**, and the lecture gives two independent reasons that both point the same direction. First, "optimization on API access models" is explicitly named as a reason to prefer context optimization — "some strong models don't provide fine-tuning access. So if you want to use the best models, sometimes you have to do context optimization." A frontier API-only model with no fine-tuning access simply removes weight optimization as an option at all, not just as the worse option. Second, the lecture's "if you need to rerun optimization frequently, like daily [or weekly]... context optimization is a lot faster" point applies directly: a GEPA or MIPROv2 run can complete in a comparatively short iteration cycle, while a weight-optimization run (SFT or RL) requires GPU time, a training pipeline, and typically a slower turnaround — exactly the mismatch you'd hit trying to retrain weekly. Both constraints (no fine-tuning access at all, and a fast required iteration cadence) independently rule out weight optimization here, making this an unusually clean-cut case rather than a close call.

## 2. Pareto frontier on P1={A,B}, P2={A,B,C}, P3={D}, P4={A}

**Survives: P2 and P3. Discarded: P1 and P4.**
- **P4 ({A})** is dominated by P1 ({A,B}), since P1 solves everything P4 solves plus more — discarded.
- **P1 ({A,B})** is dominated by P2 ({A,B,C}), since P2 solves everything P1 solves (A and B) plus C — discarded, even though P1 is not the weakest candidate.
- **P2 ({A,B,C})** is not dominated by anyone — no other prompt solves a strict superset of P2's tasks — survives.
- **P3 ({D})** is not dominated by anyone either: P2 does not solve D, so P2 does not have a superset of P3's task coverage — survives, despite solving only one task total, because it is the *only* prompt that solves D. This is exactly the lecture's point about why Pareto filtering, not simple "highest total score," is used: a narrow specialist that uniquely covers a task is preserved rather than being crowded out by a generalist that happens to score higher overall but misses that one task.

## 3. Why GRPO doesn't need a value model

PPO's value model exists to answer, for every single token in a trajectory: "how useful was outputting this specific token, compared to other tokens that could have been output at this point, toward eventually reaching a good final outcome?" This per-token credit assignment (combined into the Generalized Advantage Estimate) requires training a whole separate model, alongside the policy, to make that per-token prediction — doubling the models you must train and keep in memory.

GRPO sidesteps this by changing *where* the comparison happens: instead of comparing a token against a learned estimate of "the average token at this position," GRPO samples a **group** of complete outputs for the *same* prompt, scores each whole output with the real reward signal, and computes each output's advantage as a **z-score relative to the group's own mean and standard deviation** — i.e., "was this entire rollout better than the other rollouts I actually generated for this same task, in standard-deviation units?" The group itself supplies the baseline that PPO's value model had to separately learn to predict, so GRPO needs no value model and no model is being trained to approximate anything beyond the policy itself (and the frozen reference model used for KL regularization).

## 4. The coaching analogy applied beyond chess

Take learning to write code. Watching a senior engineer live-code a solution on YouTube (SFT-style) shows you *a* correct end-to-end approach, but since you're not the one making the decisions, you don't learn where your own instincts specifically go wrong. On-policy distillation's equivalent: you write your own attempt at the same problem, line by line, and a senior engineer reviews *your actual code*, token by token (statement by statement) — pointing out, right at the line where you reached for a mutable default argument or an off-by-one loop bound, "that specific choice was a mistake, here's why" — rather than only telling you "your program failed the test suite" (RL's sparse, outcome-only signal) or only showing you their own unrelated correct solution (SFT's off-policy teacher trace). The "teacher's log-probability score on your own token" corresponds to the senior engineer's implicit judgment of how likely *they* would have been to write that exact line in that exact spot — a low implied likelihood at your mutable-default line is the dense, localized "this next line was a mistake" feedback that on-policy distillation gives, as opposed to a single pass/fail grade at the very end.

## 5. A hackable "contains the word 'sorry'" empathy metric

This metric is a textbook case of the reward-hacking caveat the main note's first-principles section surfaces directly from Ryan's own Q&A ("it could reward hack, and in fact does do some weird things sometimes"). The metric checks for a superficial lexical marker (the literal string "sorry") rather than the actual underlying property it's meant to proxy for (genuine empathetic, helpful customer support). An optimizer running GEPA or OPRO against this metric will search for whatever instruction maximizes the measured score — and the cheapest way to guarantee the word "sorry" appears in every reply is to have the model open or close every single response with a rote, context-free "I'm sorry" regardless of whether an apology is warranted, relevant, or even appropriate (e.g., apologizing reflexively on a reply where the customer is asking a neutral factual question). The score would rise toward 1.0 on this metric while the actual agent becomes *less* genuinely empathetic — robotic, repetitive, and potentially frustrating to customers who notice the hollow, formulaic apology — which is exactly the gap the first-principles breakdown describes: "score went up" only means "got better" when there's no cheaper way to satisfy the metric than doing the real job well, and here there clearly is a cheaper way.

## 6. What differs between the probing-set entropy method, OPRO, and GEPA

- **The probing-set entropy method** (section 4) varies only the **ordering** of a fixed set of few-shot examples, and its scoring signal is computed **without any ground-truth labels at all** — it scores purely on the compressibility/entropy of the model's own output distribution across the probing set, never checking correctness directly.
- **OPRO** (section 6) varies the **instruction text itself** (not example ordering), and its scoring signal is a **real accuracy score against a labeled eval** — then it feeds the full history of (instruction, score) pairs into a meta-prompt and asks an LLM to generate an entirely new instruction in natural language, rather than doing any statistical search over the existing candidates.
- **GEPA** (section 9) varies **both** full instructions (via reflective mutation, OPRO-like) **and** entire program structure across multiple modules (via system-aware merge, which OPRO has no equivalent of at all, since OPRO optimizes one instruction in isolation) — and crucially, its selection criterion is not "which single candidate has the highest average score" (as in OPRO) but **Pareto-dominance across individual tasks**, explicitly preserving multiple specialist candidates rather than converging toward one global best, which neither the entropy method nor OPRO does.
</content>
