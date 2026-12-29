---
title: "Lecture 1 - First-Principles Assignments - Answers"
tags: [practice, first-principles, answers, cs329z, lecture1]
---

# Lecture 1 — First-Principles Assignments — Answers

## 1. "Agents need memory because context windows are too small to hold everything."
- **Restate**: a multi-hour agent task generates more data than fits in the model's input window, so you need an external store.
- **Assumption challenged**: that the *only* problem is raw storage capacity. If context windows became effectively infinite tomorrow, would the claim still hold?
- **Ground truths**: (1) attention over a very long context has real computational and accuracy costs even when the context technically "fits" — finding the one relevant fact in a huge context is a search problem, not just a storage problem; (2) an agent reasoning from an undifferentiated raw log pays a real cost in both compute and error rate compared to reasoning from a synthesized summary.
- **Rebuild**: memory exists to solve two separable problems — fitting the data at all, and surfacing the *right* part of it efficiently and reliably. Storage capacity alone solves only the first.
- **Boundary**: even with unlimited context length, an agent would still benefit from semantic memory (summarization) and procedural memory (reusable skills) — this is exactly why the lecture names three memory types rather than just "a bigger buffer," and it's the model-side assumption (Claude's own first-principles breakdown in the note) this assignment is checking you found independently.

## 2. "The most powerful agent is the most reliable agent."
- **Restate**: higher benchmark capability implies more consistent, robust, predictable behavior in deployment.
- **Assumption challenged**: that capability benchmarks and reliability metrics measure the same underlying property just at different scales.
- **Ground truths**: capability benchmarks typically measure best-case or single-run performance; reliability (consistency, robustness, predictability) is a statistical property across repetitions and perturbations. These are different statistical objects (central tendency vs. variance/robustness) with no logical dependency between them.
- **Rebuild**: being able to solve a problem once, under favorable conditions, says nothing about whether the same system solves it the same way every time or degrades gracefully under small changes.
- **Boundary**: this breaks down specifically at deployment, repeated-use scenarios (customer support bots, autonomous overnight coding runs) — exactly where the lecture's Princeton-study citation found no consistent trend between capability and reliability. A single capability leaderboard number is therefore an incomplete basis for a deployment decision.

## 3. "ReAct eliminates hallucination because it grounds reasoning in real observations."
- **Restate**: inserting an observe step after every action prevents the model from fabricating facts.
- **Assumption challenged**: that grounding automatically equals correctness, and that "eliminates" is the right word rather than "substantially reduces."
- **Ground truths**: ReAct's 0% hallucination figure is reported for one specific benchmark (HotpotQA) under one specific evaluation setup — grounding reduces hallucination by replacing "guess a fact" with "look up a fact," but the *looked-up* fact can itself be wrong, irrelevant, or misinterpreted (the lecture's own breakdown shows ReAct still has nonzero reasoning-error and search-result-error rates).
- **Rebuild**: ReAct doesn't eliminate the possibility of being wrong — it changes the *failure mode* from "confidently fabricated fact" to "misread or misapplied real fact," which is a real improvement (especially for auditability) but not a guarantee of correctness.
- **Boundary**: on tasks where retrieval itself is unreliable (a noisy search engine, an adversarial or poisoned source), ReAct's grounding mechanism could ground an agent's reasoning in a *wrong* observation just as confidently as CoT would fabricate one — the 0% figure is domain- and benchmark-specific, not a universal property of the ReAct architecture.

## 4. "A workflow is always less capable than a fully autonomous agent, because it gives the model less freedom."
- **Restate**: removing the model's ability to choose its own next step necessarily caps how well the system can perform.
- **Assumption challenged**: that more decision-making freedom for the model always translates into better outcomes.
- **Ground truths**: a fixed workflow encodes a human-designed strategy that is already known to be good for a specific task shape; an autonomous agent has to *discover* a good strategy at run time, which introduces its own error surface (poor stopping decisions, wasted exploration, inconsistent strategies run to run).
- **Rebuild**: freedom to decide the next step is valuable exactly when the optimal strategy is unknown or highly task-dependent; it's a liability when the optimal strategy is already known and fixed, because then the model's freedom only adds a new way to deviate from what already works.
- **Boundary**: the lecture's own AlphaCode2 example (workflow-style, generate-then-rank) reaching ~87% of human competitive-programming performance directly falsifies the blanket claim — for tasks where a fixed generate-and-filter strategy is near-optimal, a workflow can outperform a less constrained agent, because the workflow removes a source of agent decision error rather than removing capability.
