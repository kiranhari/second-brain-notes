---
title: "Lecture 1 - Exercises"
tags: [practice, exercises, cs329z, lecture1]
---

# Lecture 1 — Exercises

No answers here — see [[Lecture 1 - Exercises - Answers]].

1. Explain, in your own words, why a workflow (fixed script) can sometimes outperform a fully autonomous agent on the same task, using AlphaCode2 as your example.
2. Trace through what would happen if an agent used only episodic memory (no semantic or procedural memory) on a task lasting three hours. What specifically breaks down, and why?
3. Design a tiny ReAct-style trajectory (3–4 think/act/observe steps) for the task "find out whether it will rain at Stanford tomorrow and decide whether to bring an umbrella." Label each step as think, act, or observe.
4. The OpenCloud email-deletion failure happened because an instruction ("confirm before deleting") was lost during memory compression. Propose two different design changes that could have prevented this, and explain which layer (system, data, or evaluation) each fix belongs to.
5. A colleague tells you "our new agent scored 92% on SWE-bench, so it's definitely the best one to deploy." Using the lecture's reliability-vs-capability distinction, what additional information would you ask for before agreeing?
6. Explain why ReAct's hallucination rate on HotpotQA was reported as 0% while Chain-of-Thought's was 56%. What specific architectural feature of ReAct causes this gap?
