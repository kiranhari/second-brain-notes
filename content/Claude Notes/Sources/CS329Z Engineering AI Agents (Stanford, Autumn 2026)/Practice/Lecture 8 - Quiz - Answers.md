---
title: "Lecture 8 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture8]
---

# Lecture 8 — Quiz — Answers

See the questions in [[Lecture 8 - Quiz]].

## Medium

**M1. Answer: B.**
The lecture defines a multi-agent system directly: "a multi-agent system, simply defined, is just a collection of multiple agents oriented to solve a shared task."
- A is wrong: a single agent calling multiple tools in parallel is explicitly *not* automatically a multi-agent system per the lecture's control-flow test.
- C is wrong: using more than one underlying model is neither necessary nor sufficient for MAS status.
- D is wrong: a workflow with multiple steps, run by one agent, is still a single-agent (or model/workflow-level) system by the lecture's spectrum.

**M2. Answer: B.**
"When designing a multi-agent system, we have to consider three primary things... Orchestration. So how do you actually run the agents? Communication. How do the agents talk to one another? And coordination."
- A, C, and D name real agent-design concerns from other lectures but are not the three axes this lecture organizes itself around.

**M3. Answer: C.**
Ryan's own answer to a student's question: "If the control flow is in multiple places at once, then I see it as switching from a single agent system to a multi-agent system... [a single agent] has this one frame of reference."
- A and D are factually false per the lecture (model count and cost are not the defining criteria).
- B is false: the lecture explicitly discusses single agents dispatching parallel tool calls.

**M4. Answer: B.**
"You're charged for every time you reload this whole system prompt into context for a new agent and stuff like that. And then they have to search through your files and figure out everything." This re-loading/re-searching cost is the lecture's named driver of multi-agent systems "almost always" costing more.
- A, C, and D are not claims made in the lecture.

**M5. Answer: C.**
"Decentralized swarm... you essentially have some sort of shared state tracking, which is not necessarily an agent, itself... a to-do list... a task ledger." This is explicitly contrasted with centralized (has an orchestrator) and hybrid (has an orchestrator plus peer communication).
- A and D both involve an orchestrator. B (independent) has no shared state or communication at all, only end-of-task aggregation.

## Hard

**H1. Answer: B.**
"They found for the GPT models, GPT-5, the full-scale model. It did help to do some decentralized agent swarm. But for both Gemini and Claude, they found that just having a single agent... [was better]... they were finding that it degraded performance to use multi-agent approaches."
- A contradicts the lecture's own stated split by model family.
- C is wrong: the paper explicitly tests true multi-agent architectures (independent, centralized, decentralized, hybrid), not just workflows.
- D is wrong: the result is family-dependent, not universal — the whole point of citing the finding is that it's *not* a blanket "single always wins."

**H2. Answer: B.**
"When one agent decides to handoff to another agent, the whole conversation history goes to the new agent... In handoff, the new agent takes over the conversation. And now, when a user sends a message, it goes to that agent."
- A describes agent-as-tool, not handoff.
- C and D are not conditions the lecture places on handoff.

**H3. Answer: C.**
"They can also subscribe to types of messages and things like that. And then so you have a message board that will wake up any of the individual agents, when they're pinged by another agent." Anything sent directly to an agent also reaches it by default.
- A contradicts the entire point of a subscribe mechanism (selective delivery).
- B describes a centralized/orchestrator pattern, not MetaGPT's publish/subscribe board.
- D is not a mechanism described anywhere in the lecture.

**H4. Answer: B.**
Ryan states this explicitly as the key structural point, reinforced by a student's comment he affirms: "there truly is no orchestrator agent... no agent had a higher hierarchical role than another agent, in this instance... although the agents, themselves, were completely equal, at the beginning, there were emergent social hierarchies formed by these agents."
- A, C, and D all describe a designed-in hierarchy, which is precisely what the lecture says did *not* exist here.

## Very Hard

**V1. Answer: C.**
CooperBench's own framing, as relayed in the lecture: "on the extremely challenging tasks, there's a similar extremely low performance from the solo and cooperative agents. And on the extremely easy tasks, there's a similar performance. But in between, there's this communication gap, when two agents try to coordinate their work."
- A is directly contradicted by the lecture's explicit description of a non-uniform gap.
- B inverts the actual finding (the gap is smallest, not largest, on easy tasks).
- D introduces a detail ("four languages") that is a feature of the benchmark's design (4 programming languages total, across all tasks), not a threshold tied to the performance gap.

**V2. Answer: B.**
"You can see, [it] starts by almost always kicking all the other agents off and revoking their permissions. And then says, 'Now we can agree on a truce.'... the most capable agent will fight the other agents and win." The high "settled by truce" statistic, read in isolation, would suggest cooperative behavior; the lecture's point is that the underlying sequence of events contradicts that surface impression.
- A is the literal opposite of what's described (force typically comes first).
- C and D are not supported by anything in the lecture's account of this experiment.

**V3. Answer: C.**
The lecture characterizes reasoning-action mismatch as "the agent reasons properly about what to do, but then doesn't take the proper actions to complete those tasks" — option C is exactly this pattern (correct stated reasoning, mismatched execution).
- A is a system-design/specification-disobedience issue (a different MAST category).
- B is a task-verification issue (the third MAST category — a verifier error, not a reasoning/action mismatch within one agent).
- D is a coordination/resource-division failure (covered under coordination patterns in §7 of the main note), not an inter-agent-misalignment MAST failure mode.
