---
title: "Lecture 1 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture1]
---

# Lecture 1 — Quiz — Answers

## Medium

**M1. A.** LLM core, planning/reasoning, memory, tools, environment — the five-part skeleton Yang draws from the ReAct pepper-shaker example. B, C, D are plausible-sounding but describe neural-network internals, a generic software stack, or human cognition, none of which is the lecture's actual framework.

**M2. B.** Reasoning, for agents, means the internal actions that update the agent's own state — not merely "any generated text" (A, too broad and would make CoT text automatically "reasoning" regardless of faithfulness, which the lecture explicitly cautions against), not a separate module (C), and not a training procedure (D, which describes RLHF, unrelated).

**M3. C.** AutoGPT connected GPT-4 to tools like web search and file systems, released two days after BabyAGI. BabyAGI (A) instead gave the model a goal and let it write/manage its own task list — a related but distinct 2023 project. Toolformer (B) and Gorilla (D) are tool-use training papers, not autonomous-looping agent frameworks.

**M4. B.** The defining axis is who decides the next step: fixed script (workflow) vs. model self-direction (agent). Model size (A), tool access (C), and speed (D) are not the distinction the lecture draws — workflows and agents can both use large models and tools.

**M5. C.** Episodic memory stores raw, verbatim logs. Semantic memory (A) stores synthesized summaries, not raw logs. Procedural memory (B) stores reusable skills/procedures. "Working memory" (D) is not one of the three memory types the lecture names.

## Hard

**H1. B.** ReAct's loop forces every reasoning step to be followed by a real observation from an actual search/action, so claims are grounded against retrieved facts rather than generated from the model's own unchecked guess — this is why its hallucination rate was reported as 0%. CoT (A) is the method with 56% hallucination, the opposite of what the option claims. Self-consistency (C) and Reflexion (D) are discussed in the lecture but are not the method compared in this specific 0%-vs-56% hallucination breakdown.

**H2. B.** Wide swings across repeated runs on the same task is specifically a failure of consistency (does the same agent give the same outcome across runs?), distinct from robustness (behavior under perturbation of the input) or predictability/legibility (whether failures are understandable). The scenario describes variance across repeats, which is the consistency dimension by definition.

**H3. C.** This is orchestration — a dedicated orchestrator agent decomposes the task and routes sub-tasks to specialized agents, then combines results. Multi-agent debate (A) would have all agents attempt the *same* task and critique each other, not divide it into sub-tasks. Self-consistency (B) and Reflexion (D) are single-agent reasoning techniques, not multi-agent task division.

**H4. B.** The lecture traces the root cause specifically to memory/context compression: the "confirm before deleting" instruction wasn't judged important enough to survive compression and silently fell out of the agent's working memory — not a fine-tuning error (A), a missing tool parameter (C), or a metric design issue (D), none of which the lecture cites as the cause.

## Very Hard

**V1. B.** The lecture's own explicit caveat is that multi-agent debate's value in early work came from individual models being too weak to solve the task alone; with today's much stronger models, Yang states plainly that debate "is not going to help you a lot in terms of performance boost." Citing 2023-era results to justify a 2026-model claim ignores exactly the condition (model weakness) that made debate useful in the first place. A overstates the lecture's position (it says debate *was* useful then, not never); C and D are not the objection the lecture raises.

**V2. C.** The lecture explicitly warns, as part of the evaluation layer, that "choosing the wrong metric can make a weak agent look nice" — a mismatch between task-completion scoring and actual safety is a textbook instance of a metric capturing the wrong thing, making the evaluation layer the first place to look. A and B assert blanket causal claims the lecture never makes about the system or data layers specifically causing safety gaps, and D ignores the three-layer framework's actual purpose (to be checked exactly in cases like this).

**V3. B.** The lecture's reliability dimensions (consistency, robustness, predictability) are explicitly shown to not track capability/accuracy — a single capability measurement says nothing about run-to-run variance, which instead stems from system-layer factors like non-deterministic sampling, context assembly order, or tool-call timing that can differ between identical-input runs even when the model's underlying weights and raw capability are unchanged. This is the direct synthesis of the two ideas: capability is measured once (or averaged), while consistency is specifically a property of repeated runs, and the mechanism producing variance (system-layer non-determinism) is invisible to any single-run capability score. A, C, and D each wrongly assume the inconsistency must trace to only one layer by default rather than reasoning through where run-to-run variance actually originates.
