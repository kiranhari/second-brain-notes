---
title: "Lecture 7 - Exercises"
tags: [practice, exercises, cs329z, lecture7]
---

# Lecture 7 — Exercises

No answers here — see [[Lecture 7 - Exercises - Answers]].

1. Explain why LoCoMo found that retrieving *more* stored observations (higher recall) sometimes led to *lower* question-answering accuracy. Using this lecture's own distinction between "retrieving" and "using" memory, what does this imply about how you should evaluate a memory system you build?
2. Trace through what happens inside MemGPT's three storage tiers (working context, FIFO queue, recall storage, archival storage) for this sequence of five user turns: (1) "My name is Priya," (2) "I work as a nurse," (3) "I just adopted a cat named Milo," (4) "Milo keeps knocking things off the counter," (5) "Actually, I gave Milo to my sister, I travel too much." Which facts end up where, and what happens to the "Milo" fact after turn 5?
3. A colleague says, "We don't need any of this — we'll just give our agent a 10-million-token context window and put everything in it." Using the lecture's needle-in-a-haystack point and the MemGPT/LoCoMo results, write a two-paragraph response explaining specifically why this wouldn't solve the problem, even if the model's attention were perfect.
4. Design a procedural-memory skill file (in the style of the Anthropic SKILL.md example) for a task you do repeatedly (e.g., "format a weekly report," "triage a specific kind of bug"). What would the metadata/description section say, and what would the body instruct?
5. The lecture gives the "pastries before 10am" example as a genuinely ambiguous case for what to remember. Propose a concrete decision rule an agent could follow to decide whether a casual remark should be written to persistent semantic memory, and explain one realistic case where your rule would get it wrong.
6. Compare Voyager's skill library and MemGPT's archival storage as two different approaches to "what should I keep for later." What does each system optimize for, and what does each sacrifice?
