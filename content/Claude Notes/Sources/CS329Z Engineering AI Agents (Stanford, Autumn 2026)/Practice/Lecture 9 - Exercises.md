---
title: "Lecture 9 - Exercises"
tags: [practice, exercises, cs329z, lecture9]
---

# Lecture 9 — Exercises

No answers here — see [[Lecture 9 - Exercises - Answers]].

1. You're building an email-triage agent (recall the extraction task from [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]]) on top of a frontier API-only model with no fine-tuning access, and you need to re-tune the system roughly every week as new edge cases get reported. Using the lecture's closing decision framework (section 14), argue for context vs. weight optimization here, citing at least two specific reasons from the lecture (not just "it feels right").

2. Walk through GEPA's Pareto-frontier filtering (section 9) on this toy pass/fail matrix: P1 solves {A, B}; P2 solves {A, B, C}; P3 solves {D}; P4 solves {A}. Which prompts survive the Pareto frontier and which get discarded? Explain your reasoning for each one, including why a prompt that solves fewer total tasks than another can still survive.

3. Explain, in your own words, why GRPO does not need a separate value model the way PPO does. What specific piece of information does PPO's value model provide, and what mechanism replaces it in GRPO?

4. The lecture's on-policy distillation section argues that watching a grandmaster's chess games (SFT-style) teaches you less than playing your own games and getting coached (on-policy distillation). Apply this same analogy to a concrete non-chess example of your own choosing (e.g., learning to write code, cook, or give presentations), and explain what the "teacher's log-probability score on your own token" would correspond to in your example.

5. A team builds a metric for a customer-support agent that scores 1.0 whenever the agent's reply contains the word "sorry" and 0.0 otherwise, intending this as a proxy for "the agent was appropriately empathetic." Using the lecture's own reward-hacking caveat (and the first-principles breakdown in the main note), explain exactly how optimizing against this metric with GEPA or OPRO could produce a worse agent despite a rising score.

6. The lecture names three algorithms as all, in some sense, doing "run many variants, score them, keep what works": the probing-set entropy method (section 4), OPRO (section 6), and GEPA (section 9). Identify one concrete way each of these three methods differs from the other two in *what* varies or *how* scoring works, beyond "GEPA is newer."
</content>
