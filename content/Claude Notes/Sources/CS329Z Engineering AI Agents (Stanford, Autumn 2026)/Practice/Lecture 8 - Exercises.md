---
title: "Lecture 8 - Exercises"
tags: [practice, exercises, cs329z, lecture8]
---

# Lecture 8 — Exercises

No answers here — see [[Lecture 8 - Exercises - Answers]].

1. You're building a system that reviews pull requests: it must check style, run tests, and look for security issues in a single, fairly small PR (under 50 changed lines). Using the lecture's guidelines (highly dependent steps vs. parallelizable subtasks), argue for whether this should be a single agent or a multi-agent system, and justify your answer with a specific detail from the lecture rather than intuition alone.

2. The lecture distinguishes "handoff" from "agent-as-tool" in the OpenAI Agents SDK. Design (in words) a two-agent customer-support system — a triage agent and a billing-specialist agent — using **handoff**, then redesign the same system using **agent-as-tool**. What concretely changes about what the user experiences in each version?

3. Re-read the CooperBench "curse of coordination" failure modes (expectation, commitment, communication). Invent a short, concrete two-agent scenario (not from the lecture) where an **expectation** failure occurs specifically because the two agents have isolated worktrees with no way to verify each other's claims.

4. The lecture describes MetaGPT's message board as a publish/subscribe structure (content, sent-from, sent-to, subscriptions). Design a minimal message-board protocol (just the fields you'd need) for a 3-agent swarm doing competitive research: a "web-search" agent, a "fact-checker" agent, and a "writer" agent. What does each agent subscribe to, and why?

5. The lecture reports that a swarm of agents asked to "each build something impressive" converged heavily on ray tracers and self-hosting compilers (a conformity failure). Propose two concrete harness-level interventions that might reduce this kind of conformity, and explain the mechanism by which each one would actually increase diversity (not just "tell them to be different").

6. Using the four orchestration patterns (independent, centralized, decentralized, hybrid), pick the one you think best fits "a swarm of agents independently fuzzing different parts of a large codebase for security vulnerabilities, with no shared state needed until a final report." Justify your choice, and then identify the one drawback of your chosen pattern that the lecture would predict based on its communication-overhead/cost comparisons.
