---
title: "CS329Z Engineering AI Agents (Stanford, Autumn 2026) — Map of Content"
tags: [book-notes, moc, ai-agents, course-notes]
status: done
---

# CS329Z Engineering AI Agents (Stanford, Autumn 2026) — Map of Content

> [!summary] What this course actually is
> Eighteen units — 16 numbered lectures, a Guest Lecture on Terminal-Bench, and a Fireside Chat with Andrew Ng — taught across three arcs: build a single agent (the five-part skeleton, its LLM core, retrieval, tools, frameworks, design patterns, memory, multi-agent systems, optimization), feed and grade it (data, data quality, evaluation, judging), then specialize and secure it (safety, coding agents, proactivity). Every lecture keeps returning to the same question Lecture 1 opens with: **the most capable agent is not automatically the most reliable one** — and reliability is always diagnosed by asking which of three layers — **system, data, evaluation** — the problem lives in. This MOC is the course-wide index, built last, once all 18 units existed.

## All 18 units

1. [[Lecture 1 - What Are AI Agents|Lecture 1 — What Are AI Agents?]] — The five-part agent skeleton (LLM core, planning/reasoning, memory, tools, environment) and the system/data/evaluation debugging framework that every later lecture refines; names the capability-vs-reliability gap up front.
2. [[Lecture 2 - LLMs for Agent Builders, Context Engineering|Lecture 2 — LLMs for Agent Builders: Context Engineering]] — Opens the LLM-core box: transformer attention, the pretrain/mid-train/post-train pipeline, prefill/decode and the KV cache, and why context rot means you can't just stuff everything into the window.
3. [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3 — RAG Explained: From BM25 to Agentic RAG]] — Retrieval as the mechanism deciding what enters context; the walk from BM25/DPR through hybrid search, RAPTOR, and GraphRAG to agentic RAG, where the model itself decides whether/what/when to retrieve.
4. [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP|Lecture 4 — How AI Agents Use Tools: Function Calling & MCP]] — Two separable problems in tool use — teaching a model when/which tool to call (Toolformer → Gorilla) vs. standardizing how tools describe themselves (REST → function calling → MCP) — plus why pass-hat-k is the honest multi-turn reliability metric.
5. [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5 — DSPy vs. LangGraph: AI Agent Frameworks Explained]] — The model→workflow→agent spectrum made buildable: DSPy's declarative signatures/modules/optimizers vs. LangGraph's explicit state/nodes/edges, live-coded on the same task.
6. [[Lecture 6 - AI Agent Design Patterns, ReAct, CodeAct and More|Lecture 6 — AI Agent Design Patterns: ReAct, CodeAct and More]] — Catalogs three pattern families (Anthropic's 5 workflow patterns, 4 reasoning/acting patterns including ReAct/CodeAct, 5 context-management patterns) and the minimalist Pi harness showing strong models need less scaffolding.
7. [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7 — How AI Agent Memory Works: MemGPT and Memory Types]] — The CoALA memory taxonomy (working/episodic/semantic/procedural) plus three storage substrates and four architecture patterns (Voyager, MemGPT, Generative Agents, A-MEM/Mem0) — none solved yet.
8. [[Lecture 8 - Multi-Agent Systems, When More Agents Help or Hurt|Lecture 8 — Multi-Agent Systems: When More Agents Help or Hurt]] — Orchestration/communication/coordination as the three defining axes; evidence that single agents often beat swarms on tightly-coupled tasks, so build the strong single-agent baseline first.
9. [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)|Lecture 9 — Optimizing AI Agents: Prompts vs. Weights (GEPA, GRPO)]] — Context optimization (few-shot, OPRO, MIPROv2, GEPA) vs. weight optimization (SFT, PPO/GRPO, on-policy distillation), and the practical trade-offs that decide between them.
10. [[Guest Lecture - Terminal-Bench, Evaluating AI Agents|Guest Lecture — Terminal-Bench: Evaluating AI Agents]] — As software creation shifts from deductive to inductive, evaluation becomes the source of truth; Harbor's task/trial/verifier/trajectory vocabulary and instruction-verifier alignment formalize how to build a trustworthy agent eval.
11. [[Lecture 10 - What Data Do AI Agents Need|Lecture 10 — What Data Do AI Agents Need?]] — Agent capability gains trace to purpose-built agentic data: trajectories (for SFT) and environments (for RL); the five data-sourcing strategies and the risk of reward hacking via verification loopholes.
12. [[Lecture 11 - Better Data for AI Agents, Data Selection and Quality|Lecture 11 — Better Data for AI Agents: Data Selection & Quality]] — Once data is abundant, the problem shifts to filtering it through a valid → learnable → selected funnel, since naive training on everything (or only successes) biases the model.
13. [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12 — How to Evaluate AI Agents: Benchmark Design]] — A benchmark score is the product of task formulation and evaluation protocol choices; the seven properties of a good benchmark and how harness choice alone changes reported scores.
14. [[Fireside Chat - Andrew Ng on Building AI Agents|Fireside Chat — Andrew Ng on Building AI Agents]] — A disciplined, continuously-evolving error-analysis-and-evals process is the biggest differentiator between agent-building teams; AI crushes verifiable tasks but judgment tasks remain a durable human advantage.
15. [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13 — LLM-as-a-Judge: How to Grade AI Agents]] — Unit tests, humans, and LLM judges trade cost/speed against flexibility/nuance; LLM judges inherit position/length/self-preference bias and are still bad at judging whether a trajectory actually succeeded.
16. [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14 — AI Agent Safety, Prompt Injection and Guardrails]] — Three structurally different failure modes (accident, attack, misuse/misalignment/collusion) and why the only durable fix is constraining what each component can do, not trusting a system prompt.
17. [[Lecture 15 - How Coding Agents Work, SWE-agent and Claude Code|Lecture 15 — How Coding Agents Work: SWE-agent & Claude Code]] — Coding agents as ReAct-for-a-terminal; the historical pattern of eval exposes weakness → harness fixes it → post-training absorbs it → harness simplifies again, from HumanEval through SWE-bench to today.
18. [[Lecture 16 - Proactive AI Agents, When Should AI Act on Its Own|Lecture 16 — Proactive AI Agents: When Should AI Act on Its Own?]] — Proactivity bolts trigger/interrupt-gate/feedback onto the classic skeleton around a user model (GUM); the whole hard problem reduces to a 1990s expected-utility equation, closing the course by reapplying Lecture 1's capability-vs-reliability gap to the hardest judgment call: acting when nobody asked.

## How the units actually build on each other

```mermaid
flowchart TD
    subgraph FOUND["Foundations"]
        L1[L1 What Are AI Agents<br/>5-part skeleton + system/data/eval framing]
    end

    subgraph CORE["LLM core + context"]
        L2[L2 LLMs for Agent Builders<br/>attention, training stages, KV cache, context rot]
    end

    subgraph RETRIEVAL["Retrieval & tools"]
        L3[L3 RAG Explained<br/>BM25 to agentic RAG]
        L4[L4 Tool Use & MCP<br/>function calling, protocols]
    end

    subgraph SKELETON["Single-agent skeleton: frameworks, patterns, memory, multi-agent, optimization"]
        L5[L5 DSPy vs LangGraph<br/>model/workflow/agent spectrum]
        L6[L6 Design Patterns<br/>ReAct, CodeAct, context mgmt]
        L7[L7 Agent Memory<br/>MemGPT, CoALA taxonomy]
        L8[L8 Multi-Agent Systems<br/>orchestration/comms/coordination]
        L9[L9 Optimizing Agents<br/>GEPA vs GRPO]
    end

    subgraph DATAEVAL["Data & evaluation arc"]
        GUEST[Guest Lecture: Terminal-Bench<br/>Harbor, eval vocabulary]
        L10[L10 What Data Agents Need<br/>trajectories + environments]
        L11[L11 Better Data<br/>valid/learnable/selected funnel]
        L12[L12 Benchmark Design<br/>task formulation + protocol]
        FIRESIDE[Fireside Chat: Andrew Ng<br/>error analysis, verifiable vs judgment]
        L13[L13 LLM-as-a-Judge<br/>grader types, judge bias]
    end

    subgraph SAFETY["Safety"]
        L14[L14 Agent Safety<br/>accident/attack/misuse taxonomy]
    end

    subgraph CAPSTONE["Capstone specialist topics"]
        L15[L15 Coding Agents<br/>SWE-agent, Claude Code]
        L16[L16 Proactive Agents<br/>trigger/interrupt/feedback, GUM]
    end

    L1 --> L2 --> L3 --> L4
    L4 --> L5 --> L6 --> L7 --> L8 --> L9
    L1 -. "reliability-vs-capability gap returns at L12" .-> L12
    L9 --> GUEST
    GUEST -. "evaluation vocabulary prerequisite" .-> L10
    L10 --> L11
    L11 --> L12
    L12 --> FIRESIDE
    FIRESIDE -. "practitioner voice between benchmark design and judging" .-> L13
    L12 --> L13
    L9 -. "reward hacking / benchmaxing recurs" .-> L13
    L1 -. "every capability gain opens a new failure surface" .-> L14
    L13 --> L14
    L14 --> L15
    L6 -. "ReAct/CodeAct patterns instantiated for a terminal" .-> L15
    L12 -. "harness-dependent scoring case study" .-> L15
    L15 --> L16
    L1 -. "closes the loop: skeleton + capability/reliability gap, now applied to acting unasked" .-> L16
    L7 -. "memory resurfaces as what silently drops low-confidence propositions" .-> L16
    L14 -. "contextual integrity, bystander data resurface" .-> L16
```

Three explicit cross-references worth calling out:
- **The Guest Lecture and L9→L10 hinge**: the Guest Lecture sits between L9 (optimize once you can measure) and L10 (what data agents need) precisely because you cannot do either without first knowing how an agent eval is built — it is a prerequisite branch off L9, not a standalone detour.
- **The Fireside Chat and L12→L13 hinge**: it sits between benchmark design and LLM-as-judge as the practitioner's unfiltered restatement of both — Ng's "verifiable vs. judgment tasks" distinction is the human-voiced version of why L13's judges struggle with trajectory success, and his "error analysis and evals" answer is the working-team version of L12's seven benchmark properties.
- **L1 bookends the whole course**: the capability-vs-reliability gap it names in the first lecture is the same gap L12 returns to for benchmarks, L14 returns to for safety, and L16 returns to for the single hardest judgment call (acting when nobody asked) — making L1 and L16 a deliberate frame, not a coincidence of ordering.

## Vault structure actually built

```
Claude Notes/Sources/CS329Z Engineering AI Agents (Stanford, Autumn 2026)/
  Lecture 1 - What Are AI Agents.md … Lecture 16 - Proactive AI Agents, …md   ← 16 numbered "bible" unit notes
  Guest Lecture - Terminal-Bench, Evaluating AI Agents.md                     ← unit 10 in course order
  Fireside Chat - Andrew Ng on Building AI Agents.md                         ← unit 14 in course order
  CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC.md              ← this file
  CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Links.md            ← every external link used across all 18 units
  Flashcards/
    CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards.md     ← one running deck, 18 unit sections, Obsidian Spaced Repetition syntax
  Practice/
    <Unit> - Exercises.md / - Exercises - Answers.md                        ← ×18
    <Unit> - Quiz.md / - Quiz - Answers.md                                  ← ×18 (Medium/Hard/Very Hard tiers)
    <Unit> - First-Principles Assignments.md / - Answers.md                 ← ×18
  Examples/                                                                  ← 17 runnable/worked Python snippets, one per lecture (none yet for the Fireside Chat, by design — see below)
  Images/                                                                    ← empty — no original source figures to extract (video lectures, not a PDF/book)
```

**All course-wide artifacts are now built**: the **Canvas board** (`CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Canvas.canvas`) — a skimmable 42-node board with a gist card and file link per unit. The **Study Plan** ([[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Study Plan]]) — a 20-week general-mastery schedule with spaced review checkpoints, built from the user's stated pace and goals.

## Study-coverage overview

Per-unit practice artifact counts (Exercises / Quiz questions / First-Principles Assignments):

| Unit | Exercises | Quiz Qs | FP Assignments |
|---|---|---|---|
| L1 — What Are AI Agents | 6 | 12 | 4 |
| L2 — LLMs for Agent Builders | 6 | 12 | 4 |
| L3 — RAG Explained | 6 | 12 | 5 |
| L4 — Tool Use & MCP | 6 | 13 | 4 |
| L5 — DSPy vs. LangGraph | 6 | 15 | 5 |
| L6 — Design Patterns | 6 | 15 | 5 |
| L7 — Agent Memory | 6 | 12 | 5 |
| L8 — Multi-Agent Systems | 6 | 12 | 5 |
| L9 — Optimizing Agents | 6 | 15 | 5 |
| Guest Lecture — Terminal-Bench | 6 | 11 | 5 |
| L10 — What Data Agents Need | 6 | 12 | 5 |
| L11 — Better Data | 6 | 12 | 5 |
| L12 — Benchmark Design | 6 | 15 | 5 |
| Fireside Chat — Andrew Ng | 6 | 10 | 5 |
| L13 — LLM-as-a-Judge | 6 | 12 | 5 |
| L14 — Agent Safety | 6 | 13 | 5 |
| L15 — Coding Agents | 6 | 15 | 5 |
| L16 — Proactive Agents | 6 | 12 | 5 |
| **Total** | **108** | **230** | **87** |

- **18 unit notes**, each with its own "bible" walkthrough, direct quotes, Feynman explanation, first-principles breakdown, and real-world implementation guide.
- **108 exercises** (6 per unit, fixed), **230 quiz questions** across Medium/Hard/Very Hard tiers (varying 10–15 per unit), **87 first-principles assignments** (4–5 per unit) — 425 practice prompts total, each with a matching Answers file (54 practice files × 2 = 108 files in `Practice/`).
- **Flashcard deck**: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]] — one running deck, tagged per unit, ready for the Obsidian Spaced Repetition community plugin.
- **Links note**: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Links]] — every external citation/video/paper link used across all 18 units, organized by unit.
- **Examples**: 17 worked Python simulations in `Examples/`, one per lecture (the Fireside Chat is a free-flowing conversation with no slide deck or formal technique to simulate, so it intentionally has none — flagged explicitly in its own note).

## Open decisions consolidated across units

No single unresolved *factual* dispute recurs system-wide, but several recurring *process* flags showed up across many units and are worth tracking as running decisions:

1. **Whether later worked examples should move from teaching-simulation to real API/tool calls.** Lectures 1 through 15 each flag this same open question in slightly different words — once the course reached tool-use (L4), frameworks (L5), multi-agent (L8), and LLM-as-judge (L13) material, the notes repeatedly ask whether `Examples/` should start wiring up real model calls, a real vector store, a real MCP server, or a real multi-agent demo instead of staying offline/simulated. No note commits to an answer; this is the single most repeated open item in the whole course and the one most worth resolving before building more examples.
2. **Whether to adopt several lecture-specific vocabularies/habits as standing practice in this vault**: a "which skeleton box is weakest" check for new agent tools (L1); a "context density" lens (L2); a "which grader type" tag for benchmarks cited in future notes (L12, L13); a "threat model first" habit before connecting new MCP servers (L14); Ng's "verifiable vs. judgment" framing as a standing content classifier (Fireside Chat). None are mandated — each note explicitly leaves the choice to the user.
3. **Coordination risk flagged, not yet observed**: L8 raises a CooperBench-style concern about the two shared files (Flashcards, Links) that every unit-building pass appends to concurrently, and asks whether an explicit task-ledger convention is needed — deferred pending whether any actual duplication shows up (none has, per the file counts above).
4. **A standing synthesis note was explicitly requested by L16's own closing section** — "now that the course is complete, do you want a standing cross-lecture synthesis note that traces the reliability-vs-capability thread from L1 through L16's closing bystander question" — this MOC is that synthesis note, answering L16's own open question.

## The recurring theme

The single idea that surfaces most often, verified across L1, L7, L9, L12, the Fireside Chat, L14, and L16 specifically, is **the capability–reliability gap, diagnosed through the system/data/evaluation three-layer framework**: L1 names it directly ("the most powerful agent may not be the most reliable agent") and hands out the system/data/evaluation lens for finding *why*; L9's optimization choices (context vs. weights) are literally that lens applied to improvement; L12 returns to the gap explicitly to explain why a single accuracy number is an incomplete sentence; the Fireside Chat restates it in practitioner terms as "verifiable vs. judgment tasks"; L14 reframes every safety failure as a new way capability outruns reliability; and L16 closes the course by applying the exact same gap to the hardest case — an agent capable of inferring what you need is not automatically reliable at knowing when to act on that inference. No other concept (not memory, not RAG, not multi-agent orchestration) recurs across as many units, in as many different registers (technical, practitioner, safety, closing reflection), as this one.

## The single most important first-principles insight

Reading back across the first-principles breakdowns, the insight that most units independently rebuild from more basic facts — RAG (L3), tool use (L4), data selection (L11), evaluation (L12), judging (L13) — is: **a system that is graded on a literal, narrow target will eventually satisfy that literal target instead of the intention behind it, and the only fix is narrowing the gap between what's measured and what's meant, not hoping the model infers intent.** This is reward hacking in L1, L9, L10, and L14; it is benchmaxing in L12; it is judge bias (length/position/self-preference) in L13; it is success-only training bias in L11; and it is literally what sinks the OpenCloud email-deletion story that L1 and L2 both use as their opening cautionary example. Every later fix the course offers — instruction-verifier alignment (Guest Lecture), the valid/learnable/selected funnel (L11), the seven properties of a good benchmark (L12), dual-LLM privilege separation (L14) — is a variation on closing that same measurement-intent gap, which makes it the course's most load-bearing first-principles idea, ahead of any single architecture or algorithm name.

## Links

- [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Links]]
- [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]
- Canvas board — `CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Canvas.canvas`
- [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Study Plan]] — 20-week general-mastery schedule with spaced review checkpoints
