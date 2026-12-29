---
title: "Lecture 15 - Exercises"
tags: [practice, exercises, cs329z, lecture15]
---

# Lecture 15 — Exercises

No answers here — see [[Lecture 15 - Exercises - Answers]].

1. Using the lecture's own account of SWE-agent's harness interventions (section 8), pick one of the three interventions (empty-output annotation, line-range editor, linter gate) and design a *different* real-world coding-agent failure mode (not mentioned in the lecture) that the same category of intervention (observation shaping / tool redesign / output validation) could plausibly fix. Explain the mechanism.

2. The lecture distinguishes a capability gap from a training-distribution gap (see the first-principles breakdown in the main note). For each of SWE-agent's three interventions, classify which gap it was patching, and justify your answer using the lecture's own description of *why* each failure happened.

3. The lecture traces harnesses moving from complex (SWE-agent, hundreds of thousands of lines) to minimal (mini-SWE-agent, ~100 lines) to model-synthesized (live-SWE-agent). Explain, in your own words, the underlying mechanism (post-training across many harnesses) that the lecture credits for enabling this simplification, and describe one observable signal you could look for in a model's behavior to tell whether it has "absorbed" a given harness-level fix.

4. Using the lecture's workflow-based vs. agent-based distinction (section 10), classify AutoCodeRover, Agentless, and SWE-agent/Claude Code into the correct category, and explain for each why that scaffold choice made sense given the stated motivation (what models could or couldn't reliably self-direct at the time).

5. The lecture argues that "code similarity doesn't matter" (section 5) using the factorial CodeBLEU example. Construct your own two-candidate example (different domain than factorial) where a textually similar wrong answer would score well on a surface-similarity metric but fail on execution-based grading, and a textually different correct answer would score the reverse.

6. SWE-sweep (section 11) asks a model to find the bug without being told what it is. Using the lecture's own "workhorse you have to keep pointed in the right direction" framing, explain what specifically would have to change in a standard SWE-bench-style harness (problem statement, environment, verification — recall [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]]'s framework) to support this kind of proactive task, and identify one way verification would need to change if there's no longer a single known target bug.
