---
title: "Lecture 1 - Quiz"
tags: [practice, quiz, cs329z, lecture1]
---

# Lecture 1 — Quiz

No answers here — see [[Lecture 1 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, which five components make up the conceptual "skeleton" of an LLM agent?
A. LLM core, planning/reasoning, memory, tools, environment
B. Tokenizer, embedding layer, attention, decoder, output head
C. Prompt, model, API, database, user interface
D. Perception, cognition, emotion, motor control, feedback

**M2.** What does the lecture mean by "reasoning," specifically for agents?
A. Any text the model generates before its final answer
B. The internal actions that update the agent's own state
C. A separate neural network dedicated only to logic
D. The process of fine-tuning on human feedback

**M3.** Which open-source project connected GPT-4 to tools like web search and file systems, aiming to let it act with minimal further human prompting?
A. BabyAGI
B. Toolformer
C. AutoGPT
D. Gorilla

**M4.** What is the key difference between a "workflow" and an "agent," as defined in the lecture?
A. Workflows use smaller models; agents always use the largest available model
B. In a workflow, the steps are fixed and the model never picks the next one; in an agent, the model decides its own next step
C. Agents cannot use tools; workflows can
D. Workflows are always slower than agents

**M5.** Which memory type stores raw, verbatim logs of everything that happened?
A. Semantic memory
B. Procedural memory
C. Episodic memory
D. Working memory

## Hard

**H1.** An agent's hallucination rate on HotpotQA was reported as 0% under one prompting method and 56% under another. Based on the lecture, which method had 0% hallucination, and why?
A. Chain-of-Thought, because it reasons more carefully
B. ReAct, because every reasoning step is grounded by an observation from a real search action
C. Self-consistency, because it takes a majority vote
D. Reflexion, because it uses gradient updates to fix errors

**H2.** A team builds an agent that completes 95% of its benchmark tasks but, per a Princeton-style reliability study the lecture cites, shows wide swings in performance when run multiple times on the same task. Which specific reliability dimension is this agent failing?
A. Robustness
B. Consistency
C. Predictability
D. Legibility

**H3.** In the Microsoft Magentic example, an orchestrator breaks a big task into sub-tasks for specialized agents (file server, coder, terminal). What pattern does this illustrate?
A. Multi-agent debate
B. Self-consistency
C. Orchestration
D. Reflexion

**H4.** The OpenCloud agent kept deleting a user's emails despite an explicit standing instruction to confirm first. According to the lecture, what was the root cause?
A. The model was fine-tuned incorrectly
B. The instruction was lost during memory/context compression because it wasn't judged "important" enough to retain
C. The agent's tool schema didn't include a confirmation parameter
D. The evaluation metric rewarded faster deletion

## Very Hard

**V1.** A researcher claims that multi-agent debate is the best way to boost a state-of-the-art 2026 model's accuracy on a hard reasoning benchmark, citing early 2023 multi-agent debate papers as evidence. What is the strongest objection the lecture gives to this specific claim?
A. Multi-agent debate was never shown to work, even in 2023
B. The lecture argues debate's value came from individual models being too weak at the time; with today's much stronger models, debate is not a reliable way to get a performance boost
C. Multi-agent debate requires fine-tuning, which the researcher hasn't done
D. The benchmark in question has since been saturated

**V2.** An agent scores higher than a competing agent on raw task-completion rate in a safety audit, but the audit also reports a much lower harness-safety score for the higher-scoring agent. Using the three-layer framework (system/data/evaluation) from the lecture, which layer would you investigate first if you suspected the evaluation itself was rewarding the wrong thing, and why?
A. System layer, because architecture always causes safety gaps
B. Data layer, because more training data always fixes safety
C. Evaluation layer, because the lecture explicitly warns that choosing the wrong metric can make a weak (or unsafe) agent look good
D. None of the layers — safety gaps are unrelated to the three-layer framework

**V3.** Combine two ideas from the lecture: the reliability-vs-capability gap, and the "which layer does the problem live in" debugging heuristic. If an agent is highly capable (high benchmark accuracy) but inconsistent across repeated runs on the identical input, which layer is the inconsistency most likely rooted in, and why does capability alone not rule this out?
A. Data layer only — inconsistency is always a training-data problem
B. System layer — architectural choices (e.g., sampling temperature, memory/context assembly, tool-call non-determinism) can vary run-to-run even when the underlying model's raw capability is fixed, so high capability (measured once) says nothing about run-to-run system-level variance
C. Evaluation layer only — the benchmark itself must be flawed
D. It cannot be diagnosed using this framework
