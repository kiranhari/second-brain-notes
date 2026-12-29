---
title: "Lecture 6 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture6]
---

# Lecture 6 — First-Principles Assignments

No answers here — see [[Lecture 6 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own "First-principles breakdown" section did in the main note — but now it's your turn, before checking your answers against it.

## Assignment 1 — Self-reflection's reliability
Claim: "Self-reflection (Reflexion-style) reliably improves agent performance."

1. Restate this claim in one sentence, with no jargon from the lecture (no "trajectory," no "actor LLM").
2. Name one assumption this claim depends on.
3. What are the more basic, ground-truth facts (about what a model's self-judgment actually is, and where genuine new information comes from) that would have to be true for this claim to hold?
4. Rebuild the argument in your own words, from those ground truths, without the lecture's own terminology.
5. Find one realistic situation where adding self-reflection would stop helping, or would actively hurt.

## Assignment 2 — CodeAct's superiority
Claim: "Code is simply a better action format than JSON/text tool calls, full stop."

1. Restate this claim plainly, in one sentence.
2. Name one assumption it depends on.
3. What ground-truth facts about LLM turns, control-flow expressiveness, and per-call cost would have to hold for this claim to be true?
4. Rebuild the argument: is the advantage really about the model reasoning "better" in code, or about something more mechanical? Explain the difference.
5. Find a boundary case (a realistic deployment constraint) where JSON/text tool calls would still be the better choice despite CodeAct's measured advantages.

## Assignment 3 — Plan-then-execute's obsolescence
Claim: "Plan-then-execute patterns (ReWOO, LLMCompiler) have been superseded by code generation and are no longer useful to learn."

1. Restate the claim plainly.
2. Name one assumption behind it (hint: think about what "superseded" is doing in that sentence — superseded for which goal?).
3. What would have to be true about code generation's capabilities, and about what production systems actually need (flexibility vs. auditability), for "superseded" to mean "no longer useful to learn" rather than just "no longer the default choice"?
4. Rebuild the argument from the ground up: in what specific sense does raw code generation subsume plan-then-execute, and in what sense might it not?
5. Find a realistic situation (hint: think about the lecture's own mention of Temporal and durable orchestration) where an explicit, inspectable plan/DAG would still be preferred over raw generated code, even today.

## Assignment 4 — Observation masking vs. compaction
Claim: "Observation masking is strictly better than compaction for context management."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What would have to be true about where context bloat actually comes from in a given agent's tasks for masking to outperform or match compaction?
4. Rebuild the argument from the ground up: what, specifically, does masking sacrifice (if anything) that compaction's LLM-based summarization provides, and when would that sacrifice matter?
5. Find the boundary — a realistic agent task where masking alone would lose important information that only LLM-based compaction would preserve.

## Assignment 5 — Pi's minimalism
Claim: "Because strong models reduce the need for scaffolding, minimal agent harnesses like Pi are the right default choice going forward."

1. Restate the claim plainly.
2. Name one assumption it depends on.
3. What ground truths about model capability, task risk, and deployment context would have to hold for "less scaffolding is sufficient" to also mean "less scaffolding is the right default"?
4. Rebuild the argument: separate the part of this claim that is about *capability sufficiency* from the part that is about *safety/risk tolerance* — are these the same question?
5. Find a realistic boundary case (hint: think about who is affected if the agent makes a mistake) where this claim would give dangerously wrong advice even with a very strong underlying model.
