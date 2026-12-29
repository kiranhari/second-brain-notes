---
title: "Lecture 5 - Exercises"
tags: [practice, exercises, cs329z, lecture5]
---

# Lecture 5 — Exercises

No answers here — see [[Lecture 5 - Exercises - Answers]].

1. You're asked to build a system that reads a user's bank statement PDF every month and files each transaction into one of 12 fixed budget categories. Using the spectrum of agency (model → workflow → agent), argue for where this task should sit, and justify your placement using at least one specific detail from the lecture (not just "it feels simple").

2. Trace through what would happen if you ran the lecture's `extract_event` signature (fields: `event_name`, `date`, `start_time`, `duration_minutes`) on an email that contains **two** separate events ("Lunch at noon, then a 3pm dentist appointment"). Explain exactly why the signature-based approach fails here, and describe two different ways you could restructure the signature or the surrounding program to handle it.

3. Design (in words, not code) a DSPy-style metric with structured feedback for a *different* task than the lecture's: grading whether a model-generated product description correctly mentions a product's price, in-stock status, and one key feature. What would your feedback string say for a description that gets the price right but omits the feature?

4. The lecture shows LangGraph's conditional-edge routing function deciding "pick_emoji vs. end" based on whether extraction found a complete event. Design a LangGraph graph (describe the nodes and conditional edges) for a slightly harder task: an email triage system that routes an email to one of three nodes (urgent-reply, calendar-add, or archive) based on its content, with a conditional edge that can also loop back to a "needs human review" dead end for ambiguous cases.

5. Ryan says a weird-but-effective optimizer-rewritten prompt is "fine... if your evaluation is hackable, then you might get a bad prompt that isn't doing what you want." Design a concrete exact-match metric for the email-extraction task that would be *hackable* in a way that lets an optimizer "cheat" without actually improving real-world extraction quality. Explain exactly how the optimizer could exploit it.

6. The lecture's four agent harnesses (mini-SWE-agent, OpenHands, Pi Agent, OpenClaw) make different trade-offs on context management (linear list, event log, tree, markdown-file identity) and shell persistence (stateless vs. persistent). If you were building a harness specifically for a long-running, multi-day research-literature-review agent, which of these four designs would you borrow from for context management, which for shell/tool execution, and why?
