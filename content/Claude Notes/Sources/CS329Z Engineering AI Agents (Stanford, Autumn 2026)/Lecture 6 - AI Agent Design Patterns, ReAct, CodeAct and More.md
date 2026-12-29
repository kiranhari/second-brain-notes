---
title: "Lecture 6 — AI Agent Design Patterns: ReAct, CodeAct & More"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 6
tags: [book-notes, ai-agents, agentic-systems, design-patterns, context-engineering, course-notes]
status: done
---

# Lecture 6 — AI Agent Design Patterns: ReAct, CodeAct & More

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 6: "AI Agent Design Patterns: ReAct, CodeAct & More." Instructor: Michael Ryan (CS PhD student, Stanford; DSPy contributor). Video: [Stanford CS329Z Lecture 6 — YouTube](https://www.youtube.com/watch?v=JC_pLC5EX_w), recorded 12 Oct 2026, published 15 Nov 2026, runtime 1:16:51. Course site: https://cs329z.stanford.edu/. Fetched (full transcript extracted via YouTube's transcript panel, in two passes synced to different timestamps) 2026-12-29. This note is built from the lecture's full transcript and expanded video description, not a secondhand summary.

> [!summary] One-line takeaway
> Design patterns — five workflow patterns from Anthropic, four agent reasoning-and-acting patterns (ReAct, Reflexion, CodeAct, plan-then-execute), and five context-management patterns (event logs, memory offloading, compaction, observation masking, context isolation) — are reusable but "half-baked" building blocks for engineering agent systems, and the minimalist Pi harness shows that today's strongest models increasingly need less scaffolding, not more.

## Why this matters
This is Lecture 6 of 18. [[Lecture 1 - What Are AI Agents|Lecture 1]] introduced the workflow-vs-agent spectrum and the five-part agent skeleton; [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]] showed how DSPy and LangGraph implement that spectrum in code. This lecture is the first to systematically catalog *design patterns* — the reusable shapes those implementations take — across three layers: how to structure workflows, how to make agents reason and act, and how to manage an agent's context window. It directly sets up [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]]'s deep dive on memory (previewed here only briefly) and next Monday's multi-agent systems lecture (also previewed briefly).

## Direct quotes from the source
> [!quote] On the nature of design patterns
> "Patterns are half-baked, meaning you always have to finish them yourself and adapt them to your own environment... So while patterns are going to be useful ways of thinking about how we build agents and can guide your thought, make sure that you're not reliant on these patterns."

> [!quote] On the key insight of ReAct
> "The key insight of ReAct is adding reasoning before taking actions, which I think in hindsight is somewhat an obvious thing, but some of the best ideas are."

> [!quote] On the limits of self-correction
> "On both GSM8K... and CommonsenseQA... they find that with capable models and when you set your baselines correctly, both cases, it made the models actually worse when you did this self-reflection."

> [!quote] On why CodeAct beats JSON/text tool calls
> "Our argument in this CodeAct paper is a better way is to just generate code as your actions and set your tools as functions that you can call in the environment... code as action has a higher success rate and accomplishes in fewer turns."

> [!quote] On context engineering's purpose
> "We have so much possible context to give to the model, so many different docs that we can provide, tools, instructions, domain knowledge, all of these things. And we need to snip it down and fit it in the context window so that we can have the agent operate on that context... even the best models will still do better if you do good context engineering."

> [!quote] On why the minimal Pi harness works
> "The reason that Pi is surprisingly as good as it is, I think, is the underlying models have gotten so good that building all of these fancy things around them has started to become unnecessary... building the simple thing and building the extensions for just what you need is actually a good design pattern."

## The chapter in full (so you never need to go back to the source)

### 1. Introduction: design patterns for agents (0:00–3:29)
Ryan opens with a software-engineering analogy: the classic *Design Patterns: Elements of Reusable Object-Oriented Software* (the "Gang of Four" textbook, used in his own undergrad course) lists roughly 22–23 canonical software design patterns (he shows the Singleton pattern as an example). Agent systems can have design patterns too, but he frames the whole lecture around a motivating quote: **"Patterns are half-baked, meaning you always have to finish them yourself and adapt them to your own environment."** Patterns guide thought but should not be relied on wholesale — be creative and build on top of them.

Learning objectives for the day: (1) define common design patterns for both workflows and agents, (2) compare and contrast context-management design patterns for agents, and (3) analyze the design decisions present in a production agent harness (Pi), chosen because it is minimal and extensible, so many open-source agents build on top of it. Lecture structure: ~5 min review of workflows vs. agents, ~15 min workflow design patterns, ~20 min agent reasoning/acting patterns, ~20 min agent context-management patterns, ~10 min Pi case study.

In Q&A, a student asks whether there are design decisions that *never* need customizing. Ryan's answer: agents are a novel enough area that most things are still being ironed out, but two things he expects to persist are the ReAct reasoning pattern (covered later this lecture) and MCP as a standardizing way to structure tools (covered in [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP|Lecture 4]]).

### 2. Review: workflows vs. agents (3:29–6:45)
Quick recap of [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]]'s spectrum: models (left) → workflows (middle, control flow lives in your program code) → agents (right, control flow is the AI model's responsibility). A sketched plot shows predictability (y-axis) against agency (x-axis): workflows are more predictable because the program logic specifically defines what happens; agents are more adaptable/flexible because control flow lives in the LLM, but that also makes them harder to evaluate and optimize. The calendar-email example from Lecture 5 (extract events → pick emoji → add to calendar) is a workflow; an agent instead calls tools repeatedly, observes results, and decides for itself when it's done.

A summary table: control flow (code vs. LLM), adaptation (fixed branching/looping vs. choosing actions based on observations, so the control-flow graph differs every run), and best fit (clear repeatable structure vs. exploration/flexible decisions). Worked contrast: an IT support system that classifies a ticket, retrieves a policy, and drafts an automatic reply is a workflow; a system that must actually *investigate and resolve* the ticket using tools needs to be an agent.

### 3. Anthropic's 5 workflow patterns (6:45–14:54)
Drawn from Anthropic's "Building Effective AI Agents" post (Schluntz & Zhang, 2024). Five patterns, each explained with trade-offs for when to use it:

- **Prompt chaining** — decompose a task into a series of LLM calls, optionally with a gate/branch (if-else) between them. Example: instead of one call that extracts events, picks an emoji, *and* adds to the calendar, split into separate calls (extract, then pick emoji). Trade-off: you're trading latency for accuracy/simplicity, since two LLM calls is usually slower than one (unless the single call would otherwise need much more reasoning). Most useful when a task is complicated enough to benefit from decomposition.
- **Routing** — an LLM classifies the input and dispatches it to different downstream models/prompts/workflows, like a switch statement. Useful when inputs fall into several categories that should be handled differently, and useful for cost/time savings: e.g., route easy math problems to a small 3B model and frontier-difficulty problems to a much larger model.
- **Parallelization** — two variants. *Sectioning*: split independent subtasks to run in parallel (e.g., a safety classifier runs alongside response generation in a chatbot, so an unsafe response is simply never shown; or splitting 10 rubric items of an LLM-as-judge evaluation across parallel calls). *Voting*: run the same input multiple times and aggregate (e.g., solve a math problem 5 times, take the majority answer). The key difference from routing is that *the control flow itself* (not the LLM) decides the branching always happens — it's baked into the program.
- **Orchestrator-workers** — an LLM dynamically decides how many subtasks exist and delegates each to a worker. Differs from parallelization in that the *number* of workers is decided dynamically by the LLM rather than fixed in the program. Useful when it's hard to anticipate in advance how many/what subtasks a problem needs (e.g., "build Photoshop from scratch" → the LLM decides it needs a UI subtask, a color-picker subtask, etc.).
- **Evaluator-optimizer** — one LLM generates an output; another LLM (the evaluator) reviews it and gives feedback; the loop repeats until accepted. Two preconditions for this to make sense: (1) there must be *clear, articulable feedback* about what's good/bad, and (2) the LLM must actually be capable of judging that kind of feedback (human-preference-style feedback the LLM can't reliably assess may need a human-in-the-loop instead, or an external verifier).

### 4. Composing patterns: STORM case study (14:54–25:37)
Real systems are compositions of these five basic patterns, not single instances. Ryan walks through **STORM** (a 2023–2024 research system) which takes a user topic (e.g., "the 2024 Hualien City earthquake") and generates a full Wikipedia-style article with citations. STORM's outline-generation pipeline: from the topic, it (a) surveys related articles and identifies diverse **perspectives** (e.g., seismologist, geologist, politician, resident) — an LLM decides how many perspectives to generate, up to a hyperparameter-set maximum; (b) each perspective asks questions in a loop, an "expert" searches and answers, and the conversation continues until the LLM itself decides to stop (the prompt instructs it to say "thank you" when done, which the system detects to break the loop, or a max-length hyperparameter cuts it off); (c) in parallel, the system also generates a draft outline directly from the topic (no survey); (d) both branches combine into a final outline, from which the article is written using the collected references.

Labeled against the taxonomy: the perspective-generation step is **orchestrator-workers** (the LLM decides how many perspectives, not a fixed number); the question-asking/answering loop is similar to **evaluator-optimizer** (output → feedback → next output, in conversational form); the topic → survey → outline sequence is **prompt chaining**; and the overall two-branch structure (direct-outline branch plus survey-conversation branch running concurrently) is **parallelization**. Results: STORM's generated articles score closer to human-written articles (by similarity metric) than direct generation or standard RAG, and score higher on an LLM rubric (interest, organization, relevance, coverage) — the extra steps exist specifically to induce diversity of perspective, which the paper shows produces better articles than directly jumping to an outline.

Q&A covered: STORM has internet access (it searches live); the system did not use a supervisor/bigger-model to judge when a perspective's conversation was "good enough" — that's a design choice tied to the evaluator-optimizer pattern that STORM's authors chose not to add (likely for cost reasons), though Ryan notes you *could* add such a loop; and benchmarking multi-agent systems against each other is hard and gets its own treatment the following Monday (multi-agent lecture) — the practical heuristic is to define what you care about (e.g., cost vs. accuracy Pareto curves) before comparing.

### 5. Archon: automated workflow search (25:37–33:40)
**Archon** is an architecture-search framework for inference-time techniques that ties the workflow taxonomy together by automatically *discovering* workflow architectures. Inputs: target benchmarks to optimize for, an inference budget, and a pool of available LLMs. It generates candidate architectures, evaluates them on the benchmark, and uses a Bayesian search to iterate toward better architectures.

Building blocks ("inference-time techniques") Archon composes from: **generator** (query → response, the basic unit); **fuser** (LLM that merges multiple candidate responses into one); **critic** (generates strengths/weaknesses per candidate, in the evaluator-optimizer spirit); **ranker** (orders candidates by likelihood of correctness); **verifier** (two-call pattern: reason about correctness, then regenerate if wrong); **unit-test generator** (especially for math/code — generates pass/fail evaluation criteria, e.g., "must be concise," rather than literal executable tests). All are off-the-shelf LLMs simply prompted to perform these roles, not separately trained.

Worked example (math-solving architecture Archon's search discovered): generate 5 samples each from 4 different LLMs (GPT-4o, Llama 3.1, Qwen 2.5, Wizard) → Claude critiques all 20 candidates → re-rank with Claude 3.5 Sonnet → fuse into grouped answers → GPT-4o verifies and corrects → one final fuser produces a single output. Ryan flags that this paper's evaluation domain (math/code) is arguably a worse fit for this technique than more clearly-defined workflow tasks, since diverse generator models are essential (if generators don't disagree, the whole pipeline collapses) and reasoning models that don't converge to an answer are implicitly discarded (the system assumes an eventual answer). Results: scaling the token budget lets the search discover architectures that outperformed o1 (then the frontier reasoning model) on math — but only once a sufficiently large inference budget is allowed.

Workflow section recap: workflows are simpler to reproduce and debug than agents; the five patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) are the basic vocabulary; real systems are larger compositions of these.

### 6. Agent patterns: ReAct (33:40–37:41)
Pivoting to agents: an LLM call interacts with the environment, gets feedback, and the LLM itself decides when to stop — the design question becomes *how the LLM reasons and interacts with the environment*.

**ReAct** (reintroduced briefly, having first appeared in [[Lecture 1 - What Are AI Agents|Lecture 1]]) is framed as "chain of thought for agents." Worked example (the Apple Remote HotpotQA-style question): direct prompting answers incorrectly (iPod); CoT reasoning alone is also incorrect; actions-only (search tool calls with no reasoning) also fails to reach the answer; **ReAct** — interleaving thought → search → reason about the result → search again → answer — succeeds, because the model can notice its first search result ("Front Row" media center software) is ambiguous, search again more precisely ("Front Row software"), and recover. The key insight: adding reasoning *before* taking actions, which in hindsight looks obvious but wasn't at the time.

**A counterintuitive finding from the original ReAct paper**: ReAct-style prompting (in-context, no fine-tuning) actually performed *worse* than baselines as models scaled up to 540B parameters — larger models' parametric knowledge alone beat prompted reasoning-and-acting on that benchmark. However, *fine-tuning* a model specifically on reasoning-and-acting trajectories made it substantially better at the task than prompting alone. Ryan's takeaway for today: post-training models specifically to be agentic is now very common practice, so modern models should be expected to handle ReAct-style prompting well by default — this is a historical nuance of the 2022 paper, not a reason to avoid ReAct today. A supporting figure shows reasoning-then-acting beats acting-without-reasoning on accuracy, and including explicit "thoughts" before actions remains standard practice today.

### 7. Reflexion, CRITIC & limits of self-correction (37:41–45:25)
**Reflexion** (briefly covered previously in [[Lecture 1 - What Are AI Agents|Lecture 1]]) is about learning from long-term experience via self-reflection. Mechanism: an **actor LLM** takes actions in the environment, producing a **trajectory**; an **evaluator LLM** judges the trajectory (correct/incorrect, what went well/poorly); a **self-reflection LLM** turns that judgment into a reflection; both the raw trajectory and the reflection become long-term memory the actor can draw on for future trajectories.

Worked example (a classic coding problem — validating balanced parentheses): the agent's first solution only checks the *total count* of open/close parens, not that they *match* in order; unit tests fail; the reflection step correctly diagnoses this specific bug; the next trajectory fixes it. Across six trials, accuracy improves — and critically, an ablation (EPM = episodic memory) shows that having past trajectories alone (light purple line) helps less than having past trajectories *plus* LLM-generated reflections on them (dark purple line) — the reflection itself is what helps, not just raw memory.

**Important limitation, covered via the paper "Large Language Models Cannot Self-Correct Reasoning Yet"**: when models are prompted to self-correct with no external feedback (just "review your answer and report problems," looped until the model says it's correct), on both GSM8K (math) and CommonsenseQA, this made capable models' answers actively *worse*, when baselines were set correctly. Ryan's synthesis: Reflexion avoids this specific trap by using *external* environment feedback (unit tests, search results) rather than pure self-judgment; and this finding predates today's more intensive reasoning models, which can successfully self-correct within their own reasoning trace. Practical lesson: self-reflection *seems* like an obviously good idea but should be benchmarked, not assumed — and a sufficiently strong reasoning model may already do self-correction internally, making an extra explicit reflection step redundant.

Q&A covered: Reflexion-era papers had very unsophisticated harnesses (no sandboxing — reflection was purely a second prompt asking the model to look at its own trajectory and write a reflection); navigating design decisions baked into the model (e.g., reasoning) vs. decisions you control is partly solved by choosing which model to use, and by systematically benchmarking ablations (coding agents make 100-variant experimentation cheap today) rather than reasoning about it a priori.

**CRITIC** (a follow-up paper to Reflexion) makes the verifier itself more agentic by giving it tools (search, interaction), rather than pure self-prompted reflection. Results show CRITIC-without-tools performs similarly poorly to plain reflection, while CRITIC-with-tools (external verification ability) performs much better — closer to an "Oracle" baseline that already knows the correct answer. Lesson: an external verifier with real tool access beats a model simply being asked to reflect on itself.

### 8. CodeAct: code as actions (45:25–49:09)
**CodeAct's** key insight: code is a better form factor for agent actions than JSON or text tool calls. Worked example (find the cheapest country — USA, Japan, Germany, India — to buy a smartphone, given tools: lookup rates, convert currency, apply tax, estimate final price, lookup phone price, estimate shipping): a standard ReAct agent using JSON/text tool calls must make a separate reasoning-and-tool-call step for every country, every currency lookup, every tax calculation — many sequential LLM turns. A CodeAct-style agent instead *writes one program* that loops over all four countries, calls each tool as a function within the program, and uses a plain Python `min()` to pick the cheapest — correctly returning "Japan, $904" in far fewer agent turns, since the looping/selection logic lives in code rather than requiring the LLM to reason through it step by step.

Empirical results (from the CodeAct paper): code-as-action has a *higher success rate* than JSON or text tool calls across every model tested, and *usually* (not universally — one model/format combination was an exception) requires *fewer turns* to reach a solution — both more accurate and more efficient. In Q&A, a student raises the risk of exposing too many tools at once (confusing the model); Ryan previews that this is addressed later via **progressive disclosure** (covered in the context-management section) — only disclosing which tools are available when they're actually needed.

### 9. Plan-then-execute: ReWOO & LLMCompiler (49:09–55:43)
The last reasoning-and-acting pattern: **planning enables agent action execution to be turned back into a workflow.** **ReWOO** ("Reasoning WithOut Observation") is the first example, demoed on a deliberately obscure trivia chain (find the cognac house that makes the main ingredient of horchata — Ryan admits he'd be lost on this question himself). Instead of ReAct's interleaved tool-call → observe → reason → tool-call loop, ReWOO *pre-generates the entire plan up front*: search Wikipedia for X, extract the main ingredient from that page (an LLM call that references the plan's own prior step by a variable name, without yet having executed it), search Wikipedia for that ingredient, extract the cognac house — all specified as a dependency graph *before any tool actually runs*. A worker then executes this pre-built plan step by step (variable substitution, no further LLM calls needed until a final answer-generation step over the whole completed trajectory). Conceptually similar to CodeAct, since writing code also naturally expresses "store this output to a variable, use it later." Results: fewer tokens used than ReAct, and higher accuracy.

**LLMCompiler** applies the same idea (e.g., "how much does Microsoft's market cap need to increase to exceed Apple's?" → search both companies' market caps in parallel → do math on the outputs → one final LLM call) as a directed acyclic graph (DAG) that can execute steps in parallel, with dynamic replanning if an external verifier determines the task wasn't accomplished (a simple retry loop, not shown in detail in the paper's figure). Result: reduced latency while preserving accuracy, since independent steps run concurrently rather than sequentially.

Ryan's explicit caveat: plan-then-execute has, in a sense, been **superseded by code generation** — since generating a full program gives even more flexibility than pre-building a static dependency graph — but the underlying idea (planning within agents, orchestration) remains relevant, especially for sub-agent orchestration.

**Section recap (reasoning and acting)**: ReAct → reason before acting (chain-of-thought for agents); Reflexion → self-reflection helps, but today this is mostly subsumed into the reasoning process of modern reasoning models themselves, which self-correct internally; CodeAct → code is a better action form factor; ReWOO/LLMCompiler → actions can be compiled into a DAG and executed, which today shows up as code generation and parallel tool calling in modern agents (and sub-agent workflows, e.g., Claude Code's dynamic sub-agent workflows).

### 10. Context engineering principles (55:43–59:09)
Returning to the agent loop diagram: it doesn't show *how the LLM call itself gets built* — that's context management's job. Ryan revisits the prompt-engineering-vs-context-engineering distinction from [[Lecture 2 - LLMs for Agent Builders, Context Engineering|Lecture 2]]: prompt engineering (2022–2023-era, crafting a single ideal prompt) has given way to context engineering, because agents must now fit many possible context sources (documents, tools, instructions, domain knowledge) into a finite window. The "needle in a haystack" finding (revisited from an earlier lecture) is cited again: once a fact sits past a certain depth/length threshold in a long context, retrieval accuracy drops sharply even in capable models — so good context engineering continues to matter even as raw context windows grow.

Two stated principles: **(1) keep it focused** — only what's needed for the task at hand; excess history/observations is bloat that degrades performance. **(2) preserve continuity** — manipulating context must not lose the system's requirements, goals, constraints, and progress, or the agent will behave unpredictably; practically, this also means preserving the KV cache, since reordering/removing content earlier in the context invalidates the cache and slows inference (as covered in [[Lecture 2 - LLMs for Agent Builders, Context Engineering|Lecture 2]]).

Five context-management patterns previewed: persistent event log, memory offloading, compaction, observation masking, context isolation.

### 11. Event logs & memory offloading (59:09–1:03:20)
**Persistent event log** (demonstrated via **OpenHands**, a CMU/startup project led by Graham Neubig): every interaction — user messages, agent actions, tool observations — is written as a tagged object (source, contents, rendering details) to an append-only event stream. When the LLM needs to act again, the *input context is rebuilt from the event stream every time*, rather than being mutated directly. OpenHands' pipeline: take the full event list → filter to LLM-convertible events → group actions → convert to messages → feed to the LLM. Benefits: (1) **everything is preserved exactly as it happened**, even when the *rendered* input to the LLM is changed (e.g., via compaction) — only the rendering changes, not the underlying log; (2) the input is reconstructed fresh from the log on every call; (3) it enables **hooks** for external observers (dispatch side-effects once a response arrives, monitor the system, etc.), since everything flows through one central log.

**Memory offloading** (previewed briefly; full treatment in [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]]): store facts to memory/files so they can be removed from the active context without being lost. Worked example from **MemGPT**: a conversation mentions the user's boyfriend James baked them a birthday cake on February 7th; the agent stores this; in a later conversation on February 7th, the agent can proactively recall and ask about it. One implementation path: tool calls that let the model search/retrieve memory (via RAG or other retrieval), so facts about the user don't have to live in the context window at all times.

### 12. Compaction vs. observation masking (1:03:20–1:07:30)
**Compaction**: when a ReAct-style reason→act→observe loop grows too long, compress it. The simplest implementation: cap the usable context length below the model's real maximum, and once exceeded, have the model summarize the excess into a condensed summary. A more sophisticated (and more expensive/higher-latency) version makes the compaction step itself agentic — using tool calls to search for and selectively retain the most relevant context rather than blindly summarizing everything. Trade-off: simple compaction is cheap but crude; agentic compaction is more accurate but means the user has to "sit there" while it runs.

**Observation masking**, an alternative argued for in a paper Ryan calls **"The Complexity Trap"**: compaction is more complex than necessary. The key empirical observation motivating it — for many real agent tasks (coding especially), the *observations* (search results, file contents, command output dumped into context) are the dominant driver of context bloat, not the reasoning/action text itself, which stays comparatively small. So instead of summarizing, you can simply **truncate or delete old observations** once the agent has already acted on the information it needed from them. This integrates naturally with the event-log pattern, since observations are already tagged objects in the log — a renderer can simply drop observations older than N turns. Caveat: this still invalidates the KV cache every time context changes, so in practice masking should be batched (e.g., every 5 or 10 turns) rather than done continuously, trading off cache efficiency against context bloat. Results reported: plotting cost (x-axis) against solve rate (y-axis), LLM-summarization (compaction) and observation masking perform similarly, with masking sometimes slightly ahead — but the real advantage of masking is that it is **simpler, faster, and purely programmatic** (no extra LLM call, no extra latency), whereas compaction requires an LLM call to generate the summary.

### 13. Context isolation: subagents & skills (1:07:30–1:12:05)
**Context isolation**, the last context-management pattern, has two forms:

1. **Sub-agents** — when a task involves heavy searching/reasoning that would otherwise blow up the main context, dispatch a sub-agent with its own isolated context window to do that work, and have it report back only a brief summary to the orchestrating agent.
2. **Progressive disclosure**, implemented in practice via **skill files** — rather than loading every possible capability into context up front, a model can call upon a skill file (e.g., "how to process a PDF") only when the situation actually requires it, adding that skill's detailed instructions to context at the moment of need rather than permanently.

Q&A clarified the **skills vs. tools** distinction directly: tools take *action* on the environment (you call a tool, it does something); skills instead *add context* — calling a skill loads instructional content into the agent's working memory/context window, after which the agent still has to go call actual tools to act on that information. In practice, the list of *available skill names* (not their full content) typically lives in the system prompt or a discoverable location, so the agent knows what exists without having every skill's full content preloaded; full content loads only on demand. Because the skill-names list lives in the system prompt, it survives compaction (system prompts are typically preserved verbatim across compaction cycles).

**One final, explicitly stated note about context management**: all five patterns are *compatible*, not mutually exclusive — you can offload to memory, then also compact the remaining context; you can use an event log and *also* truncate observations within it. **Real agentic systems are combinations of multiple of these patterns together**, not a single pattern in isolation.

Ryan also connects to a **LangChain blog taxonomy** (cited in the readings) with four categories: **write context** and **select context** (retrieval/memory — covered more in [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]]), **compress context** (compaction, observation masking), and **isolate context** (progressive disclosure, sub-agents) — mapping directly onto the patterns just covered.

### 14. Pi harness case study & Q&A (1:12:05–1:16:51)
In the lecture's final minutes, Ryan walks through **Pi**, described as a deliberately **minimalist agent harness** whose design philosophy is explicitly: *you adapt Pi to your workflows, not your workflows to Pi*. What Pi deliberately lacks: no sub-agents, no permission checks, no plan mode, no to-do lists, no running bash in the background — everything executes synchronously in the working session.

**Tools**: Pi's built-in tool list includes read, write, bash, PowerShell, edit, grep, find, ls — but **only four are enabled by default: read, bash, edit, and write.** Because bash can itself execute arbitrary scripts, a single bash tool call can effectively behave like a CodeAct-style action (writing and running a whole script in one call), even though Pi's formal agent loop is plain **ReAct** (reasoning before JSON tool calls).

**Context management in Pi**: context is stored as a **tree** (not a flat list), which lets the system roll back the conversation to a prior point and branch off from there — conceptually an event-log pattern, generalized to a tree rather than a linear sequence. Pi also implements **progressive disclosure via skill files** and standard **compaction**: a "first kept entry ID" marks a cutoff; everything after that ID is kept verbatim, everything before it is sent to an LLM to be summarized, and future calls use (system prompt + summary + verbatim recent turns).

**Safety**: Pi has **no built-in safeguards** — no permission prompts for dangerous commands, no auto/manual mode distinction. It runs at the same OS-level permissions as the process that launched it, with no pop-ups, which Ryan describes as "basically always on auto mode."

**Closing Q&A**: Asked why Pi works well despite being so minimal and unsafeguarded, Ryan's answer is that **underlying models have become capable enough that heavy scaffolding is increasingly unnecessary** — building the simple thing and adding only the extensions you actually need is itself a good design pattern, though he explicitly flags the lack of safety guardrails as a real weakness depending on the application. A follow-up asks whether a cheaper/open-source model plus a *better* (more scaffolded) harness could substitute for a strong model plus a minimal harness like Pi; Ryan's answer: yes, this is a real trade-off — **the best models need only a simple harness, while weaker models need a better (more scaffolded) harness to compensate.**

The lecture closes with a recap (workflows vs. agents → five workflow patterns → two families of agent design patterns [reasoning/acting, context management] → Pi case study) and a pointer to Wednesday's lecture on agent memory.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Anthropic's 5 workflow patterns | Prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer | Framework/orchestration lectures |
| ReAct | Reason → act → observe → reason loop; chain-of-thought for agents | Already seeded in [[Lecture 1 - What Are AI Agents\|Lecture 1]]; underlies most later agent harnesses |
| Reflexion / CRITIC | Self-reflection on a trajectory, strongest with *external* feedback (unit tests, tool-based verification) | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types\|Lecture 7]] |
| CodeAct | Write code (not JSON/text) as the action format — higher success rate, fewer turns | Multi-agent and coding-agent lectures |
| ReWOO / LLMCompiler | Pre-plan the full tool-call DAG before executing, to save tokens/latency | Superseded in practice by code generation |
| Persistent event log | Append-only log of all actions/observations; context rebuilt from it every call | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types\|Lecture 7]] |
| Compaction vs. observation masking | LLM-summarize old context vs. programmatically truncate old tool observations | Production agent-harness design |
| Context isolation (sub-agents, skills) | Dispatch isolated sub-contexts, or progressively disclose skill files only when needed | Multi-agent systems lecture (next Monday) |
| Pi harness | Minimalist agent harness (4 default tools, tree context, no safeguards) proving strong models need less scaffolding | [[Lecture 15 - How Coding Agents Work|coding-agent lectures]] (referenced on the course playlist) |

## Explain it simply (the Feynman test)
Imagine you're teaching someone to cook, but instead of one big recipe, you give them a toolbox of small, reusable cooking *tricks*: "chain steps in order" (prompt chaining), "send different dishes to different cooks based on difficulty" (routing), "have three people chop vegetables at once" (parallelization), "let the head chef decide on the fly how many helpers today's dish needs" (orchestrator-workers), and "have a taste-tester give feedback and send the dish back to be redone" (evaluator-optimizer). None of these tricks is "the" recipe — they're building blocks you combine depending on the dish.

**ReAct** is the difference between blindly guessing an answer, thinking hard but never checking a source, and actually thinking *and* checking a source as you go, adjusting your plan each time you learn something new — the checking is what catches your mistakes before they become the final answer.

**CodeAct** is the difference between a cook who has to ask the kitchen "what's the price in Germany?" one country at a time, waiting for each answer before asking about the next country, versus a cook who writes down a simple recipe ("for each country, look up the price, then pick the cheapest") and lets the recipe run itself — the second way is faster and makes fewer mistakes because the looping logic doesn't have to be re-explained every single time.

**Context management** is like packing a suitcase for a long trip when you only have one small bag. You can't bring everything you own (that's "keep it focused"). You can write down a packing list so you don't forget your passport even after you've repacked five times (that's "preserve continuity"). You can mail some things ahead to your destination instead of carrying them (that's "memory offloading"). You can roll your clothes tighter once the bag gets full (that's "compaction"). You can throw away the ticket stub from a flight you already took, since you don't need it anymore (that's "observation masking"). And you can hire someone else to go buy souvenirs and just bring you the one thing you actually wanted, instead of dragging you through every shop (that's a "sub-agent").

## First-principles breakdown

**Claim examined**: "Self-reflection (Reflexion-style) reliably improves agent performance."

1. **Plain restatement**: having an LLM look back at its own trajectory, judge it, and write a lesson for next time should make the agent better over repeated attempts at a task.
2. **Decomposition into ground truths**: an LLM's "judgment" of its own correctness is itself a sample from the same underlying model that produced the original (possibly wrong) answer — it has no independent access to ground truth unless something *external* (a unit test passing/failing, a search result, a verifier with tools) supplies that signal. A self-judgment with no external anchor is reasoning about reasoning, not verification.
3. **Empirical vs. narrative**: this is not merely a plausible-sounding mechanism — the lecture cites a specific, falsifying empirical result ("Large Language Models Cannot Self-Correct Reasoning Yet," tested on GSM8K and CommonsenseQA with correctly-set baselines) showing *self*-correction with no external feedback made capable models measurably *worse*. Meanwhile Reflexion's own original positive result specifically depended on external feedback (unit tests for the parentheses-validation task), and CRITIC's ablation (with tools vs. without tools) shows the "without tools" condition performing much closer to plain reflection's weaker baseline. The pattern across three separate papers is consistent, not anecdotal.
4. **Rebuilt plainly**: self-reflection helps precisely to the degree that it is backed by an external, independently-verifiable signal (a test, a search result, a tool-based check) — not because an LLM "thinking about its own thinking" is inherently informative. The reflection step is really a *distillation/compression* mechanism for converting verified feedback into a reusable lesson, not a verification mechanism in itself.
5. **Boundary this reveals**: the practical implication is that adding a reflection step to any agent system is only likely to help if you also have (or can cheaply construct) an external verifier for the task — pure introspective self-correction without one is a measurable liability, not a free win, and should be benchmarked rather than assumed. This also explains why the lecture notes that modern reasoning models increasingly "self-correct within the reasoning trace" — their internal chain-of-thought likely already incorporates some of what Reflexion was trying to bolt on externally, which is part of why Ryan says an explicit extra reflection step is often now unnecessary.

**Claim examined #2**: "Code is simply a better action format than JSON/text tool calls."

- **Ground truth**: JSON/text tool calling requires the LLM to re-derive, in natural language or structured text, control-flow logic (loops, conditionals, intermediate variable storage) that a programming language already has native, unambiguous syntax for. Every loop iteration in a JSON-tool-call agent costs a full LLM turn (reasoning + tool call + observation), whereas a `for` loop in code costs zero additional LLM turns once written.
- **Chain**: this is a *mechanical* efficiency argument, not a capability one — the CodeAct paper's empirical results (higher success rate *and* fewer turns across every model tested) are the predicted consequence of removing a turn-per-iteration cost, not evidence that models reason "better" in code per se. The same underlying model, given the same tools, simply expresses multi-step control flow more compactly and correctly in code than in a sequence of independently-reasoned natural-language tool calls.
- **Boundary this reveals**: the lecture's own observation that ReWOO/LLMCompiler's plan-then-execute pattern has "kind of been superseded by code generation" follows directly from this: once an LLM can express a full, fully-specified DAG-equivalent control-flow graph as actual code (loops, conditionals, parallel calls, variable passing), a separately-engineered plan-representation format (ReWOO's explicit dependency graph) becomes redundant — code is already a more expressive and more general representation of the same underlying "pre-specify the steps" idea. This predicts that any future tool-calling format competing with raw code generation would need to either match code's native control-flow expressiveness, or offer some other advantage (e.g., stricter sandboxing/safety guarantees) that pure code execution doesn't.

## Visual representation

### Three layers of design patterns covered in this lecture
```mermaid
flowchart TD
    A[Workflow design patterns] -->|"control flow in your code"| A1[Prompt chaining]
    A --> A2[Routing]
    A --> A3[Parallelization]
    A --> A4[Orchestrator-workers]
    A --> A5[Evaluator-optimizer]
    B[Agent reasoning/acting patterns] -->|"control flow in the model"| B1[ReAct: reason before act]
    B --> B2[Reflexion/CRITIC: reflect with external feedback]
    B --> B3[CodeAct: code as actions]
    B --> B4[ReWOO/LLMCompiler: plan then execute]
    C[Context management patterns] -->|"what goes into the LLM call"| C1[Persistent event log]
    C --> C2[Memory offloading]
    C --> C3[Compaction]
    C --> C4[Observation masking]
    C --> C5[Context isolation: subagents, skills]
```

### ReAct vs. CodeAct action loops
```mermaid
flowchart LR
    subgraph ReAct["ReAct: one tool call per turn"]
        direction LR
        R1[Reason] --> R2[Tool call] --> R3[Observe] --> R1
    end
    subgraph CodeAct["CodeAct: one program per turn"]
        direction LR
        P1[Reason] --> P2["Write program\n(loops, conditionals,\nmultiple tool calls inside)"] --> P3[Execute once] --> P4[Observe result]
    end
```

### Context management decision flow (all patterns are compatible — combine, don't choose one)
```mermaid
flowchart TD
    START[Agent context growing too large] --> Q1{Need to recall facts\nlater, across sessions?}
    Q1 -- Yes --> MEM[Memory offloading:\nstore to files/memory]
    Q1 -- No --> Q2{Observations (tool output)\ndominating the context?}
    Q2 -- Yes --> MASK[Observation masking:\ntruncate old observations]
    Q2 -- No --> Q3{Whole trajectory\ntoo long overall?}
    Q3 -- Yes --> COMPACT[Compaction:\nsummarize older turns]
    Q3 -- No --> Q4{Subtask would blow up\nmain context if done inline?}
    Q4 -- Yes --> ISO[Context isolation:\nsub-agent or skill file]
    MEM --> LOG[(Everything still flows through\na persistent event log)]
    MASK --> LOG
    COMPACT --> LOG
    ISO --> LOG
```

## Worked example — built directly in your vault
Built `Examples/Lecture6-codeact-vs-react-tools.py`: a dependency-free, deterministic simulation contrasting the lecture's own CodeAct worked example (the cheapest-country smartphone problem) implemented two ways, without calling any real LLM API — matching the teaching-simulation pattern of [[Lecture 1 - What Are AI Agents|Lecture 1]] and [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]].

1. **A `react_agent()` function** that simulates a ReAct-style agent: for each of 4 countries, it performs a separate "turn" (reason → tool call → observe), counting turns explicitly, exactly mirroring the lecture's description of a JSON/text-tool-calling agent needing one reasoning+tool-call step per country per sub-task.
2. **A `codeact_agent()` function** that simulates the CodeAct approach: one "turn" writes a small program (here, literally executed as a Python loop calling the same underlying tool functions) that loops over all countries and picks the minimum price with `min()`, then returns in a single turn.
3. Both agents call the *same* underlying tool functions (`lookup_rate`, `lookup_phone_price`, `estimate_shipping`, `convert_and_tax`) so the comparison isolates only the *action-format* difference the lecture argues matters, not the underlying tools or model. The script prints each agent's turn count and final answer, and asserts both reach the same correct answer (Japan) while CodeAct uses strictly fewer turns — concretely demonstrating the lecture's empirical claim ("higher success rate... in fewer turns") in code you can read end to end.

Run with `python3 -I Examples/Lecture6-codeact-vs-react-tools.py` — verified to run cleanly end to end (see Verification below).

## Real-world implementation guide
This lecture's three pattern families are directly applicable to any agent-building work:
1. Before building any multi-step system, map it against the workflow taxonomy *first* (Section 3) — many tasks that feel like they need an "agent" are actually well-served by prompt chaining, routing, parallelization, orchestrator-workers, or evaluator-optimizer, which are more debuggable and predictable than a free-roaming agent.
2. If you do need an agent, default to **ReAct** (reason before every action) unless you have a specific reason not to — it remains the most persistent, well-validated pattern in the lecture's own words ("ReAct has been pretty persistent").
3. Before adding a self-reflection/self-correction step to any agent, ask whether you have genuine *external* feedback (a test, a verifier, a search result) to ground it — per the first-principles breakdown above, reflection without external grounding is a measured liability in the literature the lecture cites, not a safe default addition.
4. If your agent calls more than a couple of tools per task, seriously consider CodeAct-style code-as-actions (e.g., letting the model write and execute a small script against your tool functions) instead of one JSON/text tool call per step — the lecture's cited results show this consistently wins on both success rate and turn count.
5. For context management, don't reach for the most sophisticated pattern by default — observation masking is simpler and faster than full LLM-based compaction and reaches similar solve rates in the paper the lecture cites; reserve agentic/LLM-based compaction for cases where simple truncation demonstrably loses needed information.
6. Treat the five context-management patterns as composable, not exclusive, per the lecture's explicit closing note — a production system (like Pi) typically combines an event log, progressive disclosure, and compaction simultaneously.

Checklist for this week:
- [ ] For one agent system you're building or using, identify which of the five workflow patterns (if any) could replace part of its "agentic" behavior with a more debuggable fixed structure.
- [ ] If the system uses JSON/text tool calls today, sketch (on paper) what a CodeAct-style rewrite of its most tool-call-heavy task would look like, and estimate how many turns it would save.
- [ ] Run `Examples/Lecture6-codeact-vs-react-tools.py` and modify it to add a 5th country, confirming the turn-count gap between the two approaches grows with more items to process (which is exactly why CodeAct's advantage compounds on larger tasks).

## What the source doesn't tell you — community perspective (2024–2026)
- **"The Complexity Trap" paper's claim (observation masking ≈ compaction) has drawn direct scrutiny on the specific batching/KV-cache trade-off the lecture only mentions in passing.** Community discussion of context-engineering benchmarks (e.g., threads referencing LangChain's and Anthropic's own context-engineering writeups) generally agrees masking is operationally simpler, but practitioners report that *how* you batch the masking (every N turns vs. continuously) materially changes both cache-hit rate and end-to-end latency in production — the lecture states the trade-off exists but doesn't quantify it, so teams adopting masking should benchmark their own batching interval rather than assuming any default N works well.
- **CodeAct-style "write a program as the action" has a real, documented security cost the lecture doesn't dwell on.** Running model-authored code (even inside a sandbox) is a materially larger attack surface than validating a fixed JSON schema against a small set of allow-listed tool calls — this is precisely why many production harnesses (Claude Code, OpenHands, and others referenced across this course) pair CodeAct-style execution with sandboxing, resource limits, and sometimes human-in-the-loop approval specifically *because* of this trade-off, something the lecture's accuracy/efficiency framing doesn't foreground.
- **Pi's "no safeguards" design is explicitly controversial even among agent-harness builders, not just a lecture aside.** Public discussion around minimalist coding-agent harnesses (mini-SWE-agent, OpenHands, and Pi-style designs, several of which were surveyed in [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]]) shows a real split: some builders argue, as Ryan does, that strong models increasingly make heavy scaffolding unnecessary; others argue minimal harnesses without permission checks are specifically what enabled high-profile "agent went rogue and deleted/overwrote things" incidents (the OpenCloud email-deletion story from [[Lecture 1 - What Are AI Agents|Lecture 1]] is exactly this failure mode) — the lecture presents Pi's philosophy somewhat approvingly without equally weighing this documented risk class.
- **ReWOO/plan-then-execute being "superseded by code generation," as the lecture states, is a defensible but not universally held view.** Some production orchestration systems (notably workflow-orchestration tools like Temporal, covered in [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]]) still favor explicit, inspectable DAG-style plans over raw LLM-generated code specifically because a DAG is easier to statically validate, retry, and audit than an arbitrary generated program — so "superseded" is more accurate for flexibility/latency than for auditability-sensitive production settings.

## Deeper commentary — how this applies to your setup specifically
Claude Code, which built this very note, is itself a live instance of several patterns from this lecture: it is fundamentally a **ReAct**-style agent (reason, call a tool, observe, reason again); its Read/Edit/Bash/Write tool surface is the minimal core the Pi case study describes (a small set of default tools, heavily overlapping with Pi's own read/bash/edit/write defaults); and the transcript-extraction work in this very task (navigating, scrolling, re-fetching) was itself closer to **ReWOO-style planning** in spirit (deciding up front which timestamps to jump to rather than purely reactively scrolling) once the first attempt revealed the transcript panel's rendering limits. Whether you want to formally track, for your own Claude Code usage, which of this lecture's context-management patterns (event log, compaction, observation masking) best describes how your own long sessions are being managed under the hood is an open, interesting question this lecture doesn't answer for you, since harness internals aren't typically exposed to the end user — flagged below as a genuinely open question rather than assumed.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before reaching for "build an agent," check whether one of the five Anthropic workflow patterns (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) already solves your task more predictably.
- [ ] Default new agent designs to ReAct (reason before every action) unless you have a specific, benchmarked reason to deviate.
- [ ] Never add a self-reflection step to an agent without first confirming you have genuine external feedback (tests, verifiers, search results) to ground it — benchmark before and after adding it.
- [ ] For any agent calling more than ~2-3 tools per task, prototype a CodeAct-style code-as-actions version and compare turn count and success rate against the JSON/text-tool-call baseline.
- [ ] Run `Examples/Lecture6-codeact-vs-react-tools.py` and confirm you can explain, from its printed turn counts alone, why CodeAct's advantage over ReAct-style tool calling grows as the number of items to process grows.

## Questions / things to decide for your own vault
- Whether to adopt a standing habit of explicitly naming, for any future automation you build in this vault, which of the three pattern families (workflow / reasoning-acting / context-management) each piece belongs to — this lecture suggests the vocabulary but doesn't mandate using it.
- Whether the course's own worked examples in this folder should start wiring in Pi-style minimal harness demos (given this lecture's explicit case study) now that the course has reached a lecture centered on a real, named, inspectable production harness — your call, flagged rather than decided here.

## Practice
- Exercises: [[Lecture 6 - Exercises]] · Answers: [[Lecture 6 - Exercises - Answers]]
- Quiz: [[Lecture 6 - Quiz]] · Answers: [[Lecture 6 - Quiz - Answers]]
- First-principles assignments: [[Lecture 6 - First-Principles Assignments]] · Answers: [[Lecture 6 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture6` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv)](https://arxiv.org/abs/2210.03629) — the ReAct loop and Apple Remote/HotpotQA worked example, and the 540B-parameter scaling finding discussed at ~33:40–37:41
- [Building Effective AI Agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) — source of the five-pattern workflow taxonomy (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer), discussed at ~6:45
- [Reflexion: Language Agents with Verbal Reinforcement Learning (arXiv)](https://arxiv.org/abs/2303.11366) — the self-reflection architecture and parentheses-validation example at ~37:47
- [Large Language Models Cannot Self-Correct Reasoning Yet (arXiv)](https://arxiv.org/abs/2310.01798) — the GSM8K/CommonsenseQA self-correction failure finding at ~40:56
- [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing (arXiv)](https://arxiv.org/abs/2305.11738) — the tools-vs-no-tools verifier comparison at ~44:37
- [Executable Code Actions Elicit Better LLM Agents (CodeAct, arXiv)](https://arxiv.org/abs/2402.01030) — the code-as-actions paper and smartphone-price worked example at ~45:25
- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models (arXiv)](https://arxiv.org/abs/2305.18323) — the plan-then-execute horchata/cognac-house example at ~49:25
- [An LLM Compiler for Parallel Function Calling (arXiv)](https://arxiv.org/abs/2312.04511) — the DAG-based parallel plan-execution system at ~52:14
- [Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models (STORM, arXiv)](https://arxiv.org/abs/2402.14207) — the perspective-survey Wikipedia-generation case study at ~14:57
- [Archon: An Architecture Search Framework for Inference-Time Techniques (arXiv)](https://arxiv.org/abs/2409.15254) — the automated workflow-architecture search framework at ~25:37
- [MemGPT: Towards LLMs as Operating Systems (arXiv)](https://arxiv.org/abs/2310.08560) — the birthday/memory-offloading example at ~1:02:09
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents (arXiv)](https://arxiv.org/abs/2407.16741) — the persistent event-log/event-stream context pattern at ~59:11
- [Context Engineering (LangChain Blog)](https://blog.langchain.com/context-engineering-for-agents/) — the write/select/compress/isolate context taxonomy referenced at ~1:11:12

## Footnotes
[^1]: Yao, Shunyu, et al. "ReAct: Synergizing Reasoning and Acting in Language Models." ICLR 2023 — source of the Apple Remote worked example and the 540B-parameter in-context-vs-fine-tuned finding discussed at ~34:33–36:51.
[^2]: Schluntz, Erik, and Barry Zhang. "Building Effective AI Agents." Anthropic Engineering Blog, 2024 — source of the five-workflow-pattern taxonomy (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer) presented at ~6:57.
[^3]: Shinn, Noah, et al. "Reflexion: Language Agents with Verbal Reinforcement Learning." NeurIPS 2023 — source of the self-reflection loop and parentheses-validation example at ~37:51–40:53.
[^4]: Huang, Jie, et al. "Large Language Models Cannot Self-Correct Reasoning Yet." ICLR 2024 — source of the GSM8K/CommonsenseQA self-correction-makes-models-worse finding discussed at ~40:56–41:37.
[^5]: Gou, Zhibin, et al. "CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing." ICLR 2024 — source of the tools-vs-no-tools verifier comparison at ~44:37–45:18.
[^6]: Wang, Xingyao, et al. "Executable Code Actions Elicit Better LLM Agents." ICML 2024 — source of the CodeAct architecture and smartphone cost-comparison example at ~45:32–48:36.
[^7]: Xu, Binfeng, et al. "ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models." arXiv 2023 — source of the horchata/cognac-house plan-then-execute example at ~49:32–52:09.
[^8]: Kim, Sehoon, et al. "An LLM Compiler for Parallel Function Calling." ICML 2024 — source of the market-cap DAG example at ~52:14–53:14.
[^9]: Shao, Yijia, et al. "Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models." NAACL 2024 (STORM) — source of the Hualien City earthquake / perspective-survey case study at ~15:18–25:11.
[^10]: Saad-Falcon, Jon, et al. "Archon: An Architecture Search Framework for Inference-Time Techniques." arXiv 2024 — source of the automated workflow-search case study at ~25:42–33:17.
[^11]: Packer, Charles, et al. "MemGPT: Towards LLMs as Operating Systems." arXiv 2023 — source of the James/birthday memory-offloading example at ~1:02:09–1:02:48.
[^12]: Wang, Xingyao, et al. "OpenHands: An Open Platform for AI Software Developers as Generalist Agents." arXiv 2024 — source of the persistent event-log/event-stream design at ~59:11–1:01:39.

## Claude's pick — what I'd flag as most important
- The explicit, evidence-backed warning against blind self-reflection ("Large Language Models Cannot Self-Correct Reasoning Yet") is the single most under-appreciated point in this lecture — it's a direct counter to the intuitive assumption that "having the model double-check itself" is always a safe addition, and it's backed by a specific, citable benchmark result rather than a vague caveat.
- CodeAct's "code is a better action format" argument, and the related observation that ReWOO/plan-then-execute has effectively been subsumed by code generation, is the most immediately actionable engineering lesson here: if you are building any agent that calls more than a couple of tools per task, prototyping code-as-actions is worth doing before defaulting to JSON tool calls.
- The lecture's closing, almost throwaway line about Pi — "the best models need a very simple harness, but bad models need better harnesses" — is a compact, falsifiable design heuristic worth keeping on hand whenever choosing between a minimal harness and a heavily-scaffolded one for a given model.

## Related
- Previous: [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained]]
- Next: [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types]]
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
