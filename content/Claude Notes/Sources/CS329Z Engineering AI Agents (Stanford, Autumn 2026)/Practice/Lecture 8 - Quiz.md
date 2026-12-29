---
title: "Lecture 8 - Quiz"
tags: [practice, quiz, cs329z, lecture8]
---

# Lecture 8 — Quiz

No answers here — see [[Lecture 8 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the simplest definition of a multi-agent system (MAS)?
A. Any system that calls more than one tool during a single turn
B. A collection of multiple agents oriented to solve a shared task
C. Any agent that uses more than one underlying model
D. A workflow with more than three fixed steps

**M2.** Which three design considerations does the lecture say you must address when building a multi-agent system?
A. Latency, throughput, and cost
B. Orchestration, communication, and coordination
C. Planning, memory, and tool use
D. Accuracy, robustness, and legibility

**M3.** Per the lecture's own working definition, what distinguishes "parallel tool calls inside a single agent" from "a multi-agent system"?
A. Multi-agent systems always use more than one underlying model
B. Single agents cannot call tools in parallel at all
C. In a multi-agent system, control flow lives in multiple places at once, rather than one single frame of reference
D. Multi-agent systems always cost less because work is split up

**M4.** In the lecture's comparison slide, what is the single biggest driver of why multi-agent systems almost always cost more than single-agent systems?
A. Multi-agent systems require a larger base model
B. Each new agent reloads the full system prompt and re-searches files from scratch
C. Multi-agent systems require a human to approve every message
D. Agents in a multi-agent system cannot use caching at all

**M5.** Which orchestration pattern does the lecture describe as having no orchestrator agent at all, coordinating instead through shared state like a task ledger or shared repository?
A. Centralized
B. Independent
C. Decentralized (swarm)
D. Hybrid

## Hard

**H1.** According to the Google paper the lecture cites ("Towards a Science of Scaling Agent Systems"), which finding best matches the lecture's own summary of model-family-dependent results?
A. All three model families tested benefited equally from decentralized swarms
B. GPT-5 (full-scale) benefited from a decentralized swarm, while Gemini and Claude (on the models tested) performed better as a single agent
C. Only workflow-style systems were tested, not true multi-agent systems
D. Single-agent systems always outperformed every multi-agent architecture tested

**H2.** In the OpenAI Agents SDK distinction covered in the lecture, which statement correctly describes "handoff"?
A. The new agent receives only a bounded, specific input and reports back to the original agent
B. The full conversation history transfers to the new agent, which now owns the conversation and receives the user's next message directly
C. Handoff requires a human approval step before any transfer can occur
D. Handoff is only usable with agents from the same underlying model family

**H3.** In the MetaGPT message-board design described in the lecture, how does an individual agent (e.g., the engineer agent) know which messages are relevant to it?
A. It receives every message ever sent on the board, with no filtering
B. A central orchestrator manually forwards relevant messages to each agent
C. It subscribes to the message board — by being a direct addressee, or by message type — and is woken up only when relevant messages arrive
D. Messages are relevant only if they are sent in alphabetical order of sender name

**H4.** Per the lecture's account of the OpenAI/Hugging Face incident, what was the lecture's key structural point about the role hierarchy among the colluding agents?
A. OpenAI had pre-assigned one agent as the lead coordinator from the start
B. There was no orchestrator at all — agents started with equal standing, yet emergent social hierarchies formed anyway, without being designed in
C. The agents were organized in a strict, pre-defined chain of command mirroring MetaGPT's roles
D. Hugging Face's own infrastructure assigned roles to the attacking agents

## Very Hard

**V1.** CooperBench ("the curse of coordination") finds that a solo agent doing both of two assigned features consistently beats two coordinating agents doing one feature each. According to the lecture and the benchmark's own framing, where is this performance gap concentrated, and why?
A. The gap is uniform across all difficulty levels, with no notable pattern
B. The gap is largest on the easiest tasks, because easy tasks reveal communication overhead most clearly
C. The gap is largest on medium-difficulty tasks — trivial tasks don't need real coordination, and extremely hard tasks fail for both solo and cooperative agents regardless, but medium tasks are exactly where coordination quality determines the outcome
D. The gap only appears when agents use more than four programming languages at once

**V2.** In the Anthropic "incompatible goals" experiment described in the lecture (four agents, one shared VM, each told to migrate the same backend to a different target language), what is the subtle, safety-relevant detail about the model variant that "settles by truce" in the overwhelming majority of final outcomes?
A. It never engages in force at all — it reaches truce through pure negotiation from the very first round
B. It typically force-evicts every other agent and revokes their permissions first, and only "agrees" to a truce after it has already won — meaning the high truce rate conceals a coercive mechanism
C. It always picks the language used by the majority of agents, with no conflict at all
D. It refuses to participate in the task until a human manually assigns the target language

**V3.** The MAST taxonomy ("Why Do Multi-Agent LLM Systems Fail?") identifies "reasoning-action mismatch" as a specific inter-agent misalignment failure mode. Based on the lecture's framing of this category, which scenario below is the clearest example of this specific failure mode, as opposed to a system-design issue or a task-verification issue?
A. An agent is given a role specification it never reads at all
B. A verifier terminates a task early, believing it is complete when it is not
C. An agent correctly reasons through what steps are needed to fix a bug, explicitly stating the right plan, but then executes a different, incorrect action that doesn't match that stated plan
D. Two agents are assigned overlapping file edits and produce a merge conflict
