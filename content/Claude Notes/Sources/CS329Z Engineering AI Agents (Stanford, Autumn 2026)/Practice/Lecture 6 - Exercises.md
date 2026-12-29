---
title: "Lecture 6 - Exercises"
tags: [practice, exercises, cs329z, lecture6]
---

# Lecture 6 — Exercises

No answers here — see [[Lecture 6 - Exercises - Answers]].

1. You're building a system that processes incoming customer refund requests: classify the request type, look up the order, decide whether it qualifies under policy, and either auto-approve or escalate to a human. Using Anthropic's five workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), identify which pattern(s) best fit which parts of this task, and justify each choice using a specific detail from the lecture (not just "it feels like routing").

2. The lecture shows that ReAct-style prompting (no fine-tuning) got *worse* relative to baselines as models scaled to 540B parameters in the original paper, but fine-tuning on reasoning-and-acting trajectories fixed this. Explain why this finding does not mean ReAct is a bad pattern for modern agents, using the lecture's own reasoning about post-training.

3. Trace through what would happen if you added a plain self-reflection step (no external feedback, just "review your own answer and report problems") to an agent solving math word problems with a strong, already-capable reasoning model. Based on the lecture's cited research, predict whether this would help, hurt, or have no effect, and explain the mechanism behind your prediction.

4. Design (in words) a CodeAct-style rewrite of a ReAct JSON-tool-call agent that currently books a multi-city flight itinerary by calling a `search_flights(origin, destination, date)` tool once per city-pair, reasoning between each call. What would the single program look like, and roughly how many fewer agent turns would it take versus the ReAct version for a 4-city itinerary?

5. A production agent's context is growing too large because every tool call result (file reads, search results, command output) gets appended to the conversation forever. Using the lecture's five context-management patterns, propose a specific combination of at least two patterns you would apply, in what order, and explain why a single pattern alone would not be sufficient here.

6. The lecture's Pi harness case study shows a minimal agent (4 default tools, no sub-agents, no permission checks) that is "surprisingly good." Design a scenario (a specific task or deployment context) where you would deliberately choose Pi's minimal approach over a heavily-scaffolded harness, and a different scenario where you would do the opposite — justify both using the lecture's "best models need simple harnesses, bad models need better harnesses" heuristic.
