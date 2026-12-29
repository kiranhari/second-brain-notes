---
title: "Lecture 2 - Exercises"
tags: [practice, exercises, cs329z, lecture2]
---

# Lecture 2 — Exercises

No answers here — see [[Lecture 2 - Exercises - Answers]].

1. **Decoding strategy selection.** You're building two agents: one that writes SQL queries from natural language (must be syntactically exact), and one that brainstorms marketing taglines (wants variety). For each, specify a decoding strategy (greedy, low-temperature sampling, high-temperature sampling, or beam search) and justify your choice using the lecture's own tradeoffs (section 3).

2. **Attention architecture tradeoff.** A startup wants to build an agent that processes 500-page legal contracts and must be able to answer "what does clause 14.3 say about termination" with perfect recall of any single clause, regardless of where it sits in the document. Based on section 5's discussion of full softmax attention vs. linear attention, which would you recommend, and what would you tell them to expect if they chose the other option instead?

3. **KV cache cost tracing.** Trace through what happens, step by step, if an agent harness lets a user "pin" a reference document to the *top* of the conversation after 20 turns have already happened. Using section 10 and section 13's reasoning, explain exactly what recomputation this forces and why — be specific about what "attending based on position" means here.

4. **RLHF vs. RLVR for a new agent.** You're training an agent to write code-review comments (not pass/fail checkable) versus an agent to solve LeetCode-style problems (checkable via test cases). For each, would you reach for RLHF or RLVR as the primary post-training signal? What does the lecture's list of RLHF's problems (section 7) suggest you should watch for specifically in the code-review case?

5. **Compaction failure design.** Design one concrete, testable safeguard (not just "be careful") that would have prevented the inbox-deletion failure described in section 13, without simply telling the agent "never delete anything." Your safeguard should account for the fact that compaction can silently discard arbitrary context.

6. **Context density vs. context window size.** Explain, using the first-principles breakdown's distinction between "coverage" and "reliability," why a model with a 10-million-token context window is not automatically a better choice for a long-document QA agent than a model with a 128,000-token window plus good retrieval. What evidence from this lecture (or the note's community-perspective section) would you cite to make this case to a skeptical teammate?
