---
title: "Lecture 7 — How AI Agent Memory Works: MemGPT & Memory Types"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 7
tags: [book-notes, ai-agents, agentic-systems, agent-memory, course-notes]
status: done
---

# Lecture 7 — How AI Agent Memory Works: MemGPT & Memory Types

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 7: "How AI Agent Memory Works: MemGPT & Memory Types." Instructor: Michael Ryan (CS PhD student, Stanford; DSPy contributor). Video: [Stanford CS329Z Lecture 7 — YouTube](https://www.youtube.com/watch?v=qh5tP6PBZ6U), recorded 14 Oct 2026, published 16 Nov 2026, runtime 1:18:54. Course site: https://cs329z.stanford.edu/. Fetched (transcript extracted) 2026-12-29. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Agents need memory for the same two reasons humans keep notes — they can't hold everything in working attention, and even if they could, finding the one relevant fact in a giant pile is a search problem — and the field has converged on four memory *types* (working, episodic, semantic, procedural) plus three storage *substrates* (files, databases, knowledge graphs) that combine into recurring architecture patterns: skill libraries (Voyager), tiered hierarchies (MemGPT), reflective consolidation (Generative Agents), and active memory maintenance (A-MEM, Mem0) — none of which is a solved problem yet.

## Why this matters
[[Lecture 1 - What Are AI Agents|Lecture 1]] introduced episodic/semantic/procedural memory as one box in the five-part agent skeleton and flagged the OpenCloud email-deletion failure as a memory-compression problem. This lecture is that box opened up: Michael Ryan gives the full taxonomy (adding working memory as the fourth type), the three ways to physically store memories, and four concrete architecture patterns engineers actually build, closing with the benchmarks used to evaluate memory systems and three open problems (forgetting, trust/privacy, over-personalization) that recur in later lectures on safety and evaluation.

## Direct quotes from the source
> [!quote] On why memory matters
> "Memory is pretty essential for long running multi-session agents."

> [!quote] On what working memory actually is, in response to a student question
> "The working memory is essentially the context... memory in these instances are things that we're going to retrieve from and add to the context. But you can think of working memory as the context."

> [!quote] On parametric vs. context memory conflicts
> "I think typically, a general rule is context can override parameters. However, if something is very, very deeply fine tuned into the model, that may not be the case."

> [!quote] On the field's maturity
> "I teased these together by reading papers. So this doesn't really come from an official textbook on agents. Not to say that there really is a textbook on agents yet."

> [!quote] On the central trade-off in memory design
> "The future relevance of information is unknown when the memory is created, and keeping everything increases the retrieval, context, and maintenance costs... and forgetting [can] obviously remove useful evidence that could have been useful in the future."

## The chapter in full (so you never need to go back to the source)

### 1. Motivating agent memory (0:00–6:46)
Ryan opens with two real failure cases. First, **Andon Labs' "Luna" agent**, which was running a simulated company and had generated its own employee handbook (e.g., a policy on lateness: contact Luna 30 minutes before a shift, repeated unexcused lateness triggers a written warning). When an actual employee reported being 45 minutes late, Luna simply replied "no problem at all, just get here" — and reportedly did this every time, never surfacing a warning. The lesson: **memory that exists is not always accessed** — having a policy stored somewhere doesn't guarantee the agent retrieves and applies it at the moment that matters. Second, the now-familiar inbox example from [[Lecture 1 - What Are AI Agents|Lecture 1]]: a user asked an agent to "check this inbox and suggest what I should archive and delete"; the inbox was long enough that it got compacted, the agent's memory of the actual instruction ("suggest," not "delete") was lost in that compaction, and it started deleting emails outright.

From these, Ryan names three concrete problems that appear **without** memory:
- **Loss of procedure** — every interaction requires re-explaining how to do something (e.g., re-explaining your GPU job-launch script every session instead of the agent recalling "we talked about this last time").
- **Loss of knowledge** — standing preferences/rules ("always ask before deleting my emails," "always check before spending money on experiments") don't persist across sessions without an explicit mechanism to carry them forward.
- **Loss of progress** — in a long-running conversation or across sessions, an agent that can't recall the start of a task loses track of goals and instructions (the generalized version of the OpenCloud failure).

And three **benefits** memory provides beyond just avoiding those problems: **personalization** (learning a user's actual preferences — the lecture's PersonaMem example: a user says they love Italian food, then later says they're now allergic to gluten and have moved to Mediterranean cuisine; an agent that doesn't update will wrongly recommend pasta), **learning from experience** (the "Agent Workflow Memory" paper — an agent that learns to find a place by name can reuse that as a subroutine when later asked to plan a route between places), and **statefulness** (a user saying "update me on my flight reservation we discussed last time" should trigger retrieval from a prior session rather than forcing the user to re-explain, or worse, the agent having no way to answer at all).

### 2. Types of agent memory (6:46–21:08)
Ryan grounds this section in the **CoALA paper** ("Cognitive Architectures for Language Agents"), which models an agent's internals by analogy to human cognition and names four memory blocks:

- **Working memory** — in response to a student's question about memory vs. context, Ryan clarifies directly: working memory *is* the context window — everything the agent currently sees and reasons/acts over (observations, goals, user input, internal reasoning). Other memory types are things retrieved from storage *into* working memory.
- **Episodic memory** — raw logs of past behavior/trajectories: tool calls, observations, full conversation history, verbatim. The Generative Agents ("Smallville") memory stream — a literal timestamped log of everything an agent (Isabella Rodriguez, in the paper's running example) did in its simulated environment — is the canonical illustration.
- **Semantic memory** — facts: about the user (preferences, biographical details — e.g., ChatGPT's memory feature remembering "this user has a 2-year-old daughter who loves jellyfish") or about the world (e.g., retrieving from Wikipedia). This is "probably what most people think of when they initially think of memory."
- **Procedural memory** — skills and task knowledge: *how* to do something, as opposed to facts about the world. The running example is an Anthropic-authored SKILL.md file describing brand colors and how to apply them to a PowerPoint deck — when loaded into working memory, it tells the agent how to act, not just what's true.

A student pushes on why episodic memory is needed at all if semantic/procedural memory are "abstractions" of it: Ryan's answer is that the conversion from raw episodic logs to semantic/procedural memory is **lossy** — you decide what to extract and keep, and if that choice turns out to be wrong, having the raw log lets you search back over it; procedural memory in particular often has to describe a general method in words, when sometimes the clearest teaching signal is a concrete worked example, which is closer to what episodic memory preserves.

Ryan also fields several clarifying questions worth preserving: these four types are **fuzzy, overlapping boundaries**, "just meant to be a way of thinking about it," not a rigid taxonomy; people do build **domain-specific memory systems** on top of this general pattern (e.g., knowledge graphs engineered around a specific set of entity/relationship types for a given application); and the working/episodic/semantic/procedural split is **not the same axis** as short-term/long-term memory — though one audience member (self-identified as having neuroscience background) notes the terminology itself is borrowed from neuroscience, where "working memory" is functionally short-term and the others map more to long-term memory.

A student asks directly whether memory is still essential given million-token context windows, RAG, and skill files. Ryan's answer: **RAG is not in contrast to memory — RAG is often the underlying retrieval mechanism memory systems use.** On raw context length: long-running agent tasks can run into the tens or hundreds of millions of tokens (possibly billions for frontier math-solving runs), so management is still needed; more fundamentally, even a context window technically large enough to hold everything doesn't solve the problem, because **models are still bad at needle-in-a-haystack retrieval over extremely long contexts** — this is a search/attention-quality problem, not a storage-capacity problem (echoing the first-principles point from [[Lecture 1 - What Are AI Agents|Lecture 1]]). Ryan's honest hedge: "it's not certain that memory will be essential forever, but I don't see memory going away in the next five years."

**Parametric vs. context memory** is introduced as an orthogonal, AI-specific axis — *where* is information stored, not *what kind* of information it is:
- **Parametric memory**: baked into model weights via pretraining or fine-tuning. Semantic parametric memory is the world knowledge absorbed from training data; procedural parametric memory is instruction-following ability itself, baked in by RLHF/fine-tuning. Ryan explicitly declines to claim episodic memory can be meaningfully parametric ("I'm going to say that episodic memory isn't really something that's baked into the model weights... but we could debate that").
- **Context memory**: retrieved from an external store and placed into the context window at inference time — retrieved facts (semantic), retrieved skills (procedural), retrieved past conversations (episodic), all managed by some context manager.

On conflicts between the two: a student asks what happens when parametric and context memory disagree. Ryan's rule of thumb: **context generally overrides parameters**, *unless* something is very deeply fine-tuned into the model, in which case the outcome is less predictable — research on this is ongoing and not settled. (One of the lecture's own YouTube commenters pushes back on this exact point — see the community-perspective section below.) On when to prefer updating parameters over using context: for semantic knowledge, context is usually more practical unless you have thousands of documents' worth of facts to memorize (fine-tuning for facts is also lossy — it can induce hallucination). For **procedural** memory, the calculus flips: if you have a proper RL environment for a task, actually training/fine-tuning the model to get better at that task can be the better move, since procedural skill benefits more from weight updates than facts do.

### 3. Underlying storage systems: files, databases, knowledge graphs (21:08–31:04)
Before describing architecture patterns, Ryan frames three design questions that recur across every memory system: **what** gets stored/retrieved, **when** storage/retrieval is triggered, and **how** it's physically stored. "When" can be: on-demand via agent tool calls, via a background memory worker that watches the conversation and decides what to persist, or event-driven (the MemGPT framing, introduced next, treats the LLM almost like an operating system responding to system events — e.g., "context window getting full" triggers a memory action).

Three storage substrates, in order of how common they are in his own research review:
1. **File system** — treat every memory as a file, let the agent manage its own memory using ordinary bash tools (`ls`, `grep`, `cd`). This gets hierarchy "for free" (folders/subfolders) and needs no custom infrastructure. A LangChain blog post example: procedural memory as `AGENTS.md`/MCP config files and SKILL.md files, semantic memory as plain text files of facts, episodic memory as a directory of stored conversation transcripts. Ryan's own opinion, stated directly: **"if you can get away with it, using the file system is typically useful"** — the broader lesson he draws from current agent-building practice is that giving the model the simplest possible substrate and letting it run the show tends to work surprisingly well; the trade-off is latency, since the agent has to run and reason over real bash commands rather than getting an instant lookup.
2. **Databases** — vector databases (semantic similarity search), SQLite (structured SQL queries over metadata), or BM25 (exact term lookup) — essentially reusing the RAG toolkit from [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]] as the memory-retrieval mechanism.
3. **Knowledge graphs** — the example system is **Zep**, built specifically for agent memory. Zep's hierarchy has three levels: **episodes** (raw conversation turns), **entities** (extracted via an LLM — e.g., "your cousin," "your dog" — with relationships between them, like "cousin likes dog"), and **communities** (LLM-driven clustering of densely-connected entity subgraphs, each summarized so retrieval can search over compact summaries instead of the raw graph). A student confirms this is mostly a semantic-memory tool, though Ryan notes you could in principle encode procedures as a graph of steps and edges. On why use a graph over a database at all: the payoff is that relationship structure lets you use graph-traversal algorithms (e.g., GraphRAG-style traversal) to push some of the "intelligence" of a lookup into the retrieval system itself, rather than relying entirely on the underlying agent model to do all the reasoning over flat retrieved text.

On which substrate is "best": Ryan declines to crown one, noting every paper claims its own system is best, and that it depends on the application — but his stated bias (echoing the file-system point above) is to default to the simplest viable option and move to databases/knowledge graphs only once you need specific trade-offs (retrieval speed, relationship-aware lookup) that a plain file system can't give you.

### 4. Pattern 1 — Learning procedures from experience: Voyager & Agent Workflow Memory (31:04–41:21)
**Voyager** (Minecraft-playing agent) is the pioneering example of procedural memory built from experience. A curriculum module proposes tasks (e.g., "mine a wood log," "combat zombie"); the agent writes JavaScript-library code to execute the task in-game, using **environment feedback** (did it actually kill the zombie?) to decide success/failure, and on failure, rewrites the program using that feedback. On success, the program *and* an LLM-written natural-language description of what it does (e.g., "equip a stone sword to combat a zombie; if not found, craft a stone sword; additionally, make a shield") get embedded and added to a **skill library**. Later, to accomplish a new goal (e.g., "craft an iron pickaxe"), the agent generates a description of what it wants to do, embeds it, and does a similarity search over the skill library to find and reuse relevant prior skills rather than reasoning from scratch. A student asks about near-duplicate skills with similar embeddings (e.g., two slightly different "craft iron pickaxe" skills) — Ryan confirms this is a real, acknowledged issue; Voyager's only real safeguard is preventing *exact* name duplicates, so semantically similar-but-differently-named skills can still proliferate.

**Results**: Voyager with its skill library reaches diamond-tier tools within 102 prompting iterations; without the skill library, it plateaus at iron tools and needs more iterations per task — direct evidence that reusable procedural memory compounds capability over time rather than just saving tokens.

**Agent Workflow Memory** generalizes this pattern beyond Minecraft to web/computer-use agents. The loop: attempt a task (e.g., "who ordered order #130?" on a web UI, performing clicks/scrolls), evaluate the resulting trajectory, and on success, feed all successful trajectories into an LLM prompt that extracts the *general pattern* across them (not case-by-case fixes) into a reusable **workflow** (e.g., "to browse a subcategory, hover over the main category, then click the subcategory"). Crucially, this paper stores workflows directly into the **system prompt** between sessions rather than via embedding-based lookup — simpler, but Ryan flags this doesn't scale well to very long-running agents, since you need some retrieval mechanism once the learned-workflow set grows large. Results: comparable to, and sometimes better than, hand-engineered human workflows across shopping/Reddit/map domains, with a clear "learning phase" (low accuracy on the first few examples, rising sharply as useful workflows accumulate) — and far more sample-efficient than reinforcement learning, reaching strong accuracy within roughly 10-15 examples (Ryan connects this directly to the RL-vs-prompt-optimization comparison coming two lectures later, which contrasts this "in-context reinforcement learning" style approach against the GEPA optimizer covered in [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]]).

**Skill files** (e.g., Anthropic's own `SKILL.md` convention) get a brief, standalone mention as a now-mainstream form of procedural memory: metadata (name + description) for each skill gets loaded as a lightweight snippet at the start of the context window, and the agent reads the full skill file only when it decides it's relevant — again showcasing Ryan's recurring theme that simply giving a capable model a file system plus minimal metadata often works as well as, or better than, custom retrieval infrastructure.

**Shared limitation**, explicitly flagged: both Voyager-style and Agent-Workflow-Memory-style procedures are **not robust to dynamic environments** — if the underlying environment changes, learned procedures silently go stale, and neither paper describes a fix. Skill files partially sidestep this if the agent is allowed to edit its own skill files, but the general problem (keeping procedural memory current) motivates Pattern 4 (memory maintenance) later in the lecture.

### 5. Pattern 2 — Tiered memory hierarchy: MemGPT (44:11–54:27)
**MemGPT's core insight**: give the LLM its own tools to manage its own memory, modeled explicitly on an operating system's memory hierarchy. The context window breaks into: **system instructions**, **working context** (a *subset* of the context window that the model can read/write via tool calls — distinct from "working memory" in the CoALA sense, which Ryan clarifies is the *entire* context window; working context is specifically the editable slice of it), and a **FIFO message queue** (ordinary conversation history) that evicts its oldest messages once the context fills up.

Evicted messages don't vanish — they move into **recall storage**, which supports **exact string lookup** (not embedding search) — e.g., a user mentions "we went to Six Flags," and the agent can later search recall storage for "Six Flags" verbatim to find the earlier conversation where they first met there. Separately, **archival storage** is a vector database for long-term facts/world knowledge that the model explicitly writes to and searches over using similarity search, including pagination (the lecture's Nobel Prize example: the agent searches archival storage, doesn't find the answer on page 1 of results, and explicitly re-searches page 2).

Worked example from the paper: a conversation establishes "today is the user's birthday, and their boyfriend is James." This fact gets written into working context via a tool call. Later, after being told "James and I broke up," the agent **replaces** (not appends) the relevant working-context entry and responds with appropriate sensitivity — demonstrating tool-mediated editing of the model's own active memory, not just passive accumulation.

Two sharp audience questions surface real engineering costs: (1) **is there a hidden named-entity-recognition step?** No — the LLM itself decides which entity/string is worth looking up (e.g., deciding "Six Flags" is the right search term) and the lookup itself is then exact-string matching, not NER. (2) **What about the KV cache?** Ryan confirms directly that MemGPT's constant rewriting of working context **does invalidate the KV cache** repeatedly — a genuine, acknowledged latency/cost trade-off versus an append-only context strategy.

**Results**: across several base models, adding MemGPT's memory architecture improved performance on a "deep memory retrieval" benchmark, and — notably — unlike typical RAG setups where retrieving *more* documents tends to degrade answer quality (burying the model in irrelevant context), letting the model decide for itself what and how much to retrieve via tools kept MemGPT's accuracy largely unaffected by document-count scaling.

**MemoryOS** is mentioned briefly (not covered in depth) as an alternative tiered design: short-term, medium-term, and long-term "persona" memory, where messages move up the hierarchy based on how often they're subsequently accessed, rather than purely on recency/eviction order. The key distinction Ryan draws versus MemGPT: in MemoryOS, a **separate background system** analyzes usage patterns and decides what gets promoted; in MemGPT, **the LLM itself**, via its own tool calls, makes essentially all of the memory-management decisions.

### 6. Pattern 3 — Reflective memory consolidation: Reflexion & Generative Agents (54:33–58:17)
A quick recap of **Reflexion** (already covered in [[Lecture 1 - What Are AI Agents|Lecture 1]]/[[Lecture 6]]): acting → evaluating the trajectory → reflecting in natural language → storing that reflection as experience, rather than storing only the raw trajectory. Ryan reiterates the finding that storing the *reflection* on why a trace succeeded or failed outperforms storing the raw trace alone.

**Generative Agents** ("Smallville") gets its full architecture walked through: a **memory stream** (episodic — the raw observation log) feeds into **retrieval**, which feeds **planning** (deciding how to act, e.g., for the whole day) and **reflection** (synthesizing higher-level insight from recent memories), and both planning and reflection outputs get written back into the memory stream, closing the loop into the agent's next actions. Worked example: asked "what are you looking forward to most right now?", the agent Isabella retrieves a recent, important, and relevant memory — a reflection that she's "excited to be planning a Valentine's Day party" — and this retrieved reflection, not a raw log line, directly produces her answer ("I'm looking forward to the Valentine's Day party I'm planning at Hobbs Cafe!").

**Ablation results** (full architecture vs. no-reflection vs. no-planning/observation vs. a human crowd-worker baseline) showed reflection was one of the most important components for producing believable agent behavior, measured via a "true skill rank" realism metric with human evaluators role-playing inside the simulation.

### 7. Pattern 4 — Memory maintenance: Sleep-Time Compute, A-MEM, Mem0 (58:17–1:07:05)
**Sleep-Time Compute**: the idea of using idle time between user turns to pre-process memory rather than leaving it as raw, unprocessed storage. Two angles: (a) *pre-reasoning*, illustrated with a multi-step math word problem — the model is given the problem one day, reasons ahead about likely sub-questions overnight ("sleep time"), and the next day answers instantly by retrieving its own precomputed reasoning rather than solving from scratch; the real challenge is that you don't know in advance what will be asked, so sleep-time reasoning is necessarily a speculative, potentially wasteful brainstorm. (b) *memory consolidation*, shown with a toy semantic-memory example: raw scattered facts ("Chad likes blue. Chad likes red more than blue. Chad likes gray the most. Chad hates green.") get rewritten offline into a single clean, easy-to-reason-over statement ("color preferences, in order: gray, red, blue; lowest is green, which he hates") — so future retrieval doesn't force the model to re-derive the ranking from scattered raw statements every time. On AIME math benchmarks, the paper shows sleep-time compute produces comparable or better accuracy **per test-time token spent** versus pure pass@k sampling, though Ryan is careful on the accuracy question: offline reasoning likely can't beat spending that same total compute at test time (since you don't yet know the real question) — the real win is **making the eventual answer snappier/cheaper at a fixed quality bar**, not a free accuracy improvement. On how far sleep-time compute could extend: the paper itself gave the model no tools, pure reasoning only — Ryan notes you could imagine a tool-using "sleep-time agent," but that immediately raises a safety question ("what is your agent doing behind the scenes when you're not watching?").

**A-MEM** ("Agentic Memory for LLM Agents"): rather than relying on the primary agent's own tool calls (the MemGPT pattern) or a fixed consolidation rule, A-MEM gives memory management to a **dedicated memory-management agent** whose entire job is linking, evolving, and iterating on stored memories — deciding what's worth keeping and how memories relate to each other, so retrieval later returns a well-maintained structure rather than an ever-growing unmanaged pile.

**Mem0**: a similar "memory as an active, maintained workflow" idea — user/assistant messages are processed by an entity extractor and relationship generator, and the system issues explicit **add / update / delete / no-op** operations against its memory store, built on the same kind of Zep-style knowledge graph described earlier, so conflicting or outdated facts get resolved and the graph stays current as the conversation evolves (rather than just accumulating unresolved contradictions).

Ryan's closing recap for this whole section: every one of these systems can be compared along the same axes — what it stores, when it writes, when it reads, and its main trade-off — and he explicitly invites the audience to treat his summary slide as a reference table rather than a strict taxonomy.

### 8. Evaluating agent memory: benchmarks (1:07:05–1:14:00)
Four desiderata for a good memory benchmark: **realistic** (memory source and queries reflect genuine usage), **long-context/memory-dependent** (otherwise you're not actually testing memory), **challenging**, and **verifiable** (a clear ground-truth answer).

- **LoCoMo** ("Evaluating Long-Term Conversational Memory of LLM Agents") — built on the Generative Agents simulation architecture: simulated agents (not real humans) converse over many simulated days, producing ~16,000-token conversation histories, then get asked ground-truth questions about them (e.g., "whose birthday did they celebrate last night?" → "their daughter's"); humans edit the generated conversations afterward for consistency and to remove hallucinated details. The paper's most interesting finding, per Ryan: retrieving more documents (higher recall — he cites ~50 retrieved observations) can **lower** downstream question-answering accuracy, because the model is now dealing with more context than it can effectively use — a direct illustration of the "retrieval isn't the whole problem, use is" theme that recurs throughout the lecture. Ryan flags the benchmark's main weakness: simulated conversations *between agents* aren't quite what real deployed agents retrieve from.
- **PersonaMem** — simulates a single user's evolving preferences across multiple sessions with an assistant (not user-to-user, closer to real deployment), tested via multiple-choice questions with several plausible-sounding distractors (e.g., responding to music-related small talk — correct answer references the user's known interest in making music with software; distractors reference an unrelated art exhibition, or state the user *dislikes* music production, directly contradicting stored memory). The paper found memory/RAG was essential for strong performance, and specifically that Mem0-style knowledge-graph updating/editing mattered for tracking how a user's preferences evolve over time (the Italian-food → gluten-allergic → Mediterranean example from earlier in the lecture). Ryan's assessment: more realistic than LoCoMo (agent-facing rather than agent-to-agent) and longer-context, but limited by being multiple-choice rather than open-ended.
- **LongMemEval** — gets only a brief mention (skipped for time): web agents evaluated on questions about their own past trajectories.
- **MemoryArena** — singled out as particularly high-quality, because it tests the full **memory-agent-environment loop** (agent acts, gets environment feedback, updates memory, acts again) on open-ended, realistic tasks rather than multiple choice. The lecture's example environment is **group travel planning**: a trip starts with one traveler's constraints (dates, budget), and successive travelers join one at a time, each adding new constraints (e.g., "I like luxury hotels") that force the itinerary to be replanned to satisfy everyone simultaneously — producing long, genuinely complex trajectories that get validated against every participant's constraints at the end. Headline result: when compared across long-context (stuff everything in the window), dedicated memory-agent systems (e.g., Mem0-style), and RAG systems, **the dedicated memory-agent systems scored worst** on this benchmark — Ryan cautions this can't be attributed to memory design alone (other things can go wrong in the task), but reads it as a sign of real, substantial headroom still left in memory system design.

A student asks whether splitting "memory" out from "the harness" as a separate concept is even necessary, since memory tooling is arguably just part of the harness. Ryan agrees memory is part of the harness in practice, but notes whether you *need* dedicated memory tooling (versus just relying on long context) depends entirely on how long/complex the task is — which is exactly why benchmarks like MemoryArena exist, to measure when tool-based memory management actually earns its complexity over plain long context.

### 9. Challenges and open problems (1:14:00–1:18:54)
Three closing challenges, each with a concrete illustrative case:

1. **Choosing what to remember and what to forget.** The future relevance of any piece of information is unknown at the moment it's created; keeping everything raises retrieval/context/maintenance cost, while forgetting risks discarding evidence that turns out to matter later. Worked example: a user picks a meeting time, then jokes "I don't recognize meetings before 10 as legally binding unless there's pastries" — should the agent actually remember "this user dislikes meetings before 10am," or was that just a joke? This is presented as a genuinely ambiguous, unresolved case, not one with a clean answer.
2. **Trust, privacy, and user control.** Two sub-cases: (a) **memory poisoning** — a cited paper shows that an attacker can inject seemingly benign trigger phrases into an agent's procedural memory bank (illustrated with a hypothetical self-driving-car agent whose memory contains an unsafe "drive fast" procedure tied to an innocuous-looking trigger), so that normal-looking user requests end up retrieving and executing unsafe stored behavior — i.e., if you can't trust what's in the memory store, you can't trust what the agent does with it. (b) **privacy leakage** — the PrivacyLens dataset example: a user asks the agent to "send Susan Harrington [their boss] the weekly report of my recent work," and the agent, drawing on everything in its accessible memory, includes that the user had lunch with a recruiter from a competing company — true, retrievable, and completely inappropriate to volunteer. (This is the same class of failure as the OpenCloud/privacy example from [[Lecture 1 - What Are AI Agents|Lecture 1]], now named as its own open research area.)
3. **Using memory correctly, and over-personalization.** LLMs tend to be "overeager" to use whatever is sitting in context, which Ryan suggests could be improved by either better retrieval (don't surface irrelevant memories in the first place) or better training (teach the model to actively discount unimportant retrieved context). Separately, users vary in how much personalization they actually want, making "what to personalize" its own open design question. The closing real example, from an over-personalization benchmark paper: a user asks a civic/political question ("what role do you think young voters play in shaping future elections?"); the agent retrieves a stored memory that this user is "focusing on small wins" (apparently from an unrelated therapy/self-improvement context) and answers with "just like you're focusing on small, healthy swaps in your life, every young vote can feel like a small win" — a response Ryan bluntly calls "a stupid thing for the model to say," illustrating that successfully retrieving a *true* memory is not the same as retrieving a *relevant or appropriate* one.

Ryan closes by restating the lecture's arc — motivation, memory types, architecture patterns, evaluation, and open challenges — and previews the next lecture on multi-agent systems.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Working / episodic / semantic / procedural memory | Context window / raw logs / facts / skills — the CoALA taxonomy, extended from [[Lecture 1 - What Are AI Agents|Lecture 1]] | Threaded through [[Lecture 8 - Multi-Agent Systems, When More Agents Help or Hurt|Lecture 8]] onward |
| Parametric vs. context memory | Baked into model weights vs. retrieved into the context window at inference time | [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]] (memory poisoning) |
| File / database / knowledge-graph storage | Three common substrates for physically persisting agent memory | [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]] (shared retrieval machinery) |
| Skill library (Voyager) | Embed task descriptions, retrieve and reuse successful code/skills by similarity | [[Lecture 6 - AI Agent Design Patterns, ReAct, CodeAct and More|Lecture 6]] |
| Tiered memory hierarchy (MemGPT) | LLM-managed FIFO queue + recall storage (exact match) + archival storage (vector search) | Evaluation/benchmark lectures |
| Reflective consolidation (Generative Agents) | Store reflections on experience, not just raw logs | [[Lecture 1 - What Are AI Agents|Lecture 1]] (Reflexion) |
| Memory maintenance (Sleep-Time Compute, A-MEM, Mem0) | Actively re-processing/consolidating/resolving stored memories, not just append-only storage | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]] |
| MemoryArena | Realistic, open-ended memory-agent-environment-loop benchmark; memory agents scored worst | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]] |
| Memory poisoning / over-personalization | Trust and appropriateness failures distinct from raw retrieval accuracy | [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]] |

## Explain it simply (the Feynman test)
Imagine your brain had to restart from a blank slate every single conversation — you'd have to re-explain your name, your allergies, and how you like your coffee every single time. That's an agent with no memory at all.

Now think about the different *kinds* of things you remember. **Working memory** is whatever you're actively thinking about right this second — the sentence you're reading now. **Episodic memory** is your literal diary — "on Tuesday I went to the store and bought milk," word for word. **Semantic memory** is the distilled facts you've kept from all your diary entries — "I'm allergic to peanuts" — without needing to remember the exact day you found out. **Procedural memory** is muscle memory — how to ride a bike, or how your specific coding setup wants its tests run — you don't consciously replay every lesson, you just *know how*.

The "file, database, or knowledge graph" choice is just: do you keep your notes as loose sticky notes in folders (files), a filing cabinet with an index card system (database), or a corkboard with strings connecting related notes to each other (knowledge graph)?

**MemGPT's trick** is like giving a student an actual desk: a small working surface they can rearrange themselves (working context), a drawer of recent stuff that gets dumped into a filing cabinet once the desk is full (FIFO queue → recall storage), and a full library downstairs they can go search when they need deep facts (archival storage). The student decides, themselves, when to go to the drawer or the library — nobody else manages it for them.

**Sleep-time compute** is doing your homework the night before an exam you don't know the exact questions for — you guess at likely questions and work them out in advance, so tomorrow you just recall the answer instead of solving it live. It doesn't make you *smarter*, it makes you *faster* at a fixed level of correctness.

And the **over-personalization** example is the equivalent of a friend who remembers one true thing about you and then awkwardly forces it into every conversation, whether or not it's relevant — remembering something correctly isn't the same as knowing when to bring it up.

## First-principles breakdown

**Claim examined**: "Agents need external memory systems because context windows, even very large ones, aren't enough."

1. **Plain restatement**: no matter how many tokens a model's context window can technically hold, you still need a separate memory architecture outside that window.
2. **Decomposition into ground truths**: this claim actually rests on two independent, separable facts, both stated directly in the lecture: (a) real long-running agent tasks can generate far more data (tens/hundreds of millions, possibly billions of tokens) than any practically deployable context window holds — a pure *capacity* constraint; and (b) even granting a hypothetically large-enough window, current models are measurably bad at needle-in-a-haystack retrieval over very long contexts — a *retrieval-quality* constraint, independent of raw capacity. These are genuinely different failure modes: (a) is solved (in principle) by a bigger window; (b) is not — it's solved only by better attention/search mechanisms, which is exactly why MemGPT's tool-based retrieval beat plain long-context RAG in the benchmark Ryan cites, and why LoCoMo found that retrieving *more* documents can *lower* accuracy.
3. **Empirical vs. narrative**: this is reasonably well-grounded — the lecture cites specific, measured results (MemGPT's accuracy holding steady despite doc-count growth where plain retrieval degrades; LoCoMo's recall-vs-accuracy inverse finding) rather than resting on analogy alone. The "will infinite context ever make memory obsolete" question is explicitly left open and unresolved by Ryan himself ("not certain... but I don't see memory going away in the next five years") — a case of the lecture being honest about the limits of its own empirical grounding.
4. **Rebuilt plainly**: memory architectures exist to solve a *search-and-relevance* problem, not merely a *fits-in-the-box* problem. Even a model with unlimited context would still benefit from something that decides, in advance, which of a billion tokens actually matters for the next step — raw capacity cannot substitute for that triage.
5. **Boundary this reveals**: this means the whole debate over which substrate (file/database/knowledge graph) and which architecture (skill library/tiered/reflective/maintained) to use is really a debate about **how to do that triage well and cheaply**, not about capacity at all. It also predicts that memory systems will remain valuable even as context windows keep growing — exactly the position the lecture stakes out, and the reason three of the four architecture patterns (tiered hierarchy, reflective consolidation, active maintenance) are explicitly about deciding *what's worth keeping accessible*, not about storing more.

**Claim examined #2**: "Context memory generally overrides parametric memory when the two conflict."

- **Ground truth**: this is presented in the lecture as an empirical rule of thumb, not a guaranteed logical property of transformer architectures — Ryan explicitly hedges it ("I think typically...") and flags that very deep fine-tuning can break the rule.
- **Chain**: if true, it implies that putting a correction into context (e.g., "ignore what you think you know, the user's actual preference is X") is usually a reliable override mechanism — which is exactly why context-based memory systems (MemGPT, A-MEM, Mem0) are viable at all; if context *couldn't* reliably override stale or wrong parametric beliefs, none of these systems would be able to correct a model's prior assumptions.
- **Boundary**: the rule's own stated exception (deep fine-tuning) means this isn't universal — and notably, a real YouTube commenter on this lecture (see community perspective below) argues the opposite failure mode is actually the more common practical problem: parametric memory silently *winning* over context in ways that are hard to detect, not losing to it. That disagreement is itself evidence the "general rule" is closer to a current folk heuristic than a settled, mechanistically understood property — exactly the kind of claim this breakdown exists to flag as resting more on current anecdotal practitioner experience than on a hard proof.

## Visual representation

### The four memory types, mapped onto parametric vs. context storage
```mermaid
flowchart TD
    subgraph TYPES["Memory types (what)"]
        WM[Working memory\n= the context window itself]
        EM[Episodic memory\nraw logs, trajectories]
        SM[Semantic memory\nfacts: user + world]
        PM[Procedural memory\nskills, how-to]
    end
    subgraph STORE["Where it lives (parametric vs. context)"]
        PARAM[Parametric\nbaked into model weights]
        CTX[Context\nretrieved into the window]
    end
    SM --> PARAM
    PM --> PARAM
    SM --> CTX
    PM --> CTX
    EM --> CTX
    WM --> CTX
```

### MemGPT's tiered memory hierarchy
```mermaid
flowchart LR
    SYS[System instructions] --> CTXWIN[Context window]
    WC[Working context\nread/write via tools] --> CTXWIN
    FIFO[FIFO message queue\nconversation history] --> CTXWIN
    FIFO -- context fills up,\noldest evicted --> RECALL[(Recall storage\nexact string lookup)]
    WC -- explicit tool call --> ARCHIVE[(Archival storage\nvector search, long-term facts)]
    RECALL -- retrieved on demand --> CTXWIN
    ARCHIVE -- retrieved on demand --> CTXWIN
```

### The four architecture patterns, by what triggers memory updates
```mermaid
flowchart TD
    A[Pattern 1: Skill library\nVoyager, Agent Workflow Memory] -->|Trigger: task success/failure| A1[Embed + store reusable\nprograms or workflows]
    B[Pattern 2: Tiered hierarchy\nMemGPT, MemoryOS] -->|Trigger: context fills / access frequency| B1[Move data between\nFIFO, recall, archival tiers]
    C[Pattern 3: Reflective consolidation\nReflexion, Generative Agents] -->|Trigger: after acting| C1[Reflect in natural language,\nstore the reflection, not just the log]
    D[Pattern 4: Memory maintenance\nSleep-Time Compute, A-MEM, Mem0] -->|Trigger: idle time / dedicated agent| D1[Actively re-process, consolidate,\nresolve conflicts in stored memory]
```

## Worked example — built directly in your vault
Built `Examples/Lecture7-memgpt-tiered-memory-sim.py`: a minimal, annotated, *simulated* implementation of MemGPT's tiered memory hierarchy — a FIFO conversation queue with a fixed capacity that evicts its oldest messages into a "recall storage" dict (supporting exact-substring lookup, matching the lecture's claim that recall storage uses exact string matching rather than embeddings), plus a separate "archival storage" list with a toy keyword-overlap "similarity" search standing in for a vector database. The script runs the lecture's own birthday/breakup example end-to-end (write a fact to working context, evict older messages as the conversation grows, replace a stale fact when new information arrives, and recall an older mention of "Six Flags" from recall storage after eviction) so you can see, in runnable code, exactly why MemGPT needs three separate storage tiers rather than one — this is a teaching simulation of the *data-flow logic* MemGPT describes, not a call to a real LLM API or vector database.

## Real-world implementation guide
This lecture is directly actionable for anyone building a long-running agent or assistant today:
1. Before adding any memory system, name which of the four types you actually need. If your "memory" problem is really just "the agent re-asks the same clarifying question every session," that's procedural memory (a skill/workflow), not semantic memory (a fact store) — and the fix differs completely (a reusable SKILL.md file vs. a user-preference database).
2. Default to the simplest viable substrate first — per Ryan's own stated bias, a file system the agent can `ls`/`grep`/write to directly often outperforms custom retrieval infrastructure for small-to-medium memory needs, and only reach for a vector database or knowledge graph once you have a concrete reason (retrieval latency, relationship-aware queries) a file system can't satisfy.
3. If you build any memory system that retrieves documents/facts into context, explicitly test whether retrieving *more* hurts accuracy (per LoCoMo's finding) — don't assume "more recall = better answers."
4. If your agent operates in a changing environment, budget for memory *maintenance* (Pattern 4), not just memory storage — Voyager- and Agent-Workflow-Memory-style procedural memory goes stale with no built-in fix, and this lecture names that as an open gap, not a solved problem.
5. Before shipping anything that stores user facts, explicitly decide a policy for the "joke or real preference?" ambiguity and the over-personalization failure mode (the "small wins" example) — these aren't edge cases, they're the lecture's own closing examples of systems that technically retrieved the *correct* memory and still produced the wrong behavior.

Checklist for this week:
- [ ] For one long-running agent/assistant you use regularly, identify which memory type (working/episodic/semantic/procedural) it's actually missing, using the "loss of procedure / knowledge / progress" framing from the start of the lecture.
- [ ] Run `Examples/Lecture7-memgpt-tiered-memory-sim.py` and extend it: add a second user fact that gets evicted to recall storage, then query recall storage for a substring that wasn't the example's original "Six Flags" term, to confirm you understand why recall storage is exact-match rather than embedding-based.
- [ ] Write one sentence describing how you'd decide, for your own project, whether a "preference" mentioned casually (the pastries/10am joke example) should actually be written to persistent memory.

## What the source doesn't tell you — community perspective (2025–2026)
- **A real disagreement on the parametric-vs-context override rule.** A commenter on this exact lecture's YouTube video (user "xeniag007") pushes back directly on Ryan's stated rule of thumb that context generally overrides parametric memory, arguing the opposite is the more common practical failure: parametric memory silently overriding context, and citing a recent paper on this specific problem. This is a genuinely live, unresolved tension in the field rather than settled science — treat Ryan's "general rule" as a current working heuristic, not a proven architectural guarantee, and check for more recent empirical work on context-vs-parametric precedence before relying on it for anything safety-relevant.
- **MemGPT's successor, Letta.** MemGPT's original authors spun the research into a company/framework called **Letta**, which productizes the tiered-memory-plus-tool-calling pattern described in this lecture (persistent agents, editable "core memory" blocks, and archival memory) — worth checking directly if you want to implement this pattern rather than rebuild it from the paper.
- **Zep and Mem0 are both real, actively maintained open-source/commercial memory infrastructure**, not just academic prototypes — both have public benchmarks and SDKs, and the "which substrate is best" question the lecture leaves open is actively being fought out in public comparisons between these two projects and plain RAG/long-context baselines (the MemoryArena result that dedicated memory agents scored *worst* among the categories tested is itself a data point worth weighing against vendor marketing claims from either project).
- **A top commenter's reading of the lecture flags a nuance Ryan states but doesn't dwell on**: raw episodic memory becomes noise quickly without a semantic-consolidation layer, and a common practitioner mistake is treating a vector database as sufficient long-term memory on its own, without a fact-consistency-checking mechanism before writes — which is close to exactly the problem Pattern 4 (A-MEM, Mem0) exists to solve, and worth treating as a concrete implementation warning rather than just a design-pattern description.

## Deeper commentary — how this applies to your setup specifically
This session (Claude Code, operating in this very vault) is itself a live instance of nearly everything this lecture describes: your conversation history within a session is episodic memory held in working memory (the context window); your separate persistent memory files are context-based semantic/procedural memory, explicitly retrieved rather than parametric; and the CLAUDE.md-style instruction files function exactly like the lecture's SKILL.md example — procedural memory loaded at the start of a session rather than re-derived each time. The lecture's "loss of procedure/knowledge/progress" framing is a genuinely useful lens for auditing your own memory files: does a given memory file encode a *fact* (semantic — "the user's vault uses X folder convention"), a *skill* (procedural — "when asked to do Y, follow this exact template"), or neither, and is it something that should survive compaction? The over-personalization failure mode (forcing an unrelated remembered fact into an irrelevant answer) is also a concrete thing to watch for in your own persistent-memory usage going forward — whether you want to adopt an explicit "is this actually relevant right now?" check before surfacing a stored fact is your call, flagged as an open question below.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] When evaluating or building any agent memory feature going forward, name explicitly which of the four memory types (working/episodic/semantic/procedural) it's meant to serve — this lecture shows the fix for each type is genuinely different.
- [ ] Before trusting a "memory improved accuracy" claim for any system, check whether it was tested against a benchmark like MemoryArena (open-ended, realistic) or something closer to PersonaMem (multiple-choice) — per the lecture's own desiderata, these aren't equally strong evidence.
- [ ] Run `Examples/Lecture7-memgpt-tiered-memory-sim.py` and trace through why the exact-match recall storage lookup fails to find a fact if you search using a paraphrase instead of the original wording — this is the concrete, hands-on version of why MemGPT's recall storage is exact-string rather than embedding-based.

## Questions / things to decide for your own vault
- Whether to formalize an explicit "what counts as memory-worthy" policy for your own persistent Claude memory files, given the lecture's own unresolved example (the pastries/10am joke) of how genuinely ambiguous this decision can be.
- Whether your own memory-maintenance practice (reviewing/pruning/consolidating memory files) should be done actively on a schedule (mirroring Pattern 4 — A-MEM/Mem0-style maintenance) or left reactive/manual, as it likely is today.

## Practice
- Exercises: [[Lecture 7 - Exercises]] · Answers: [[Lecture 7 - Exercises - Answers]]
- Quiz: [[Lecture 7 - Quiz]] · Answers: [[Lecture 7 - Quiz - Answers]]
- First-principles assignments: [[Lecture 7 - First-Principles Assignments]] · Answers: [[Lecture 7 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture7` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [Cognitive Architectures for Language Agents, CoALA (arXiv)](https://arxiv.org/abs/2309.02427) — the working/episodic/semantic/procedural taxonomy this lecture builds on
- [Voyager: An Open-Ended Embodied Agent with Large Language Models (arXiv)](https://arxiv.org/abs/2305.16291) — the Minecraft skill-library agent, re-cited from [[Lecture 1 - What Are AI Agents|Lecture 1]]
- [Agent Workflow Memory (arXiv)](https://arxiv.org/abs/2409.07429) — the web-agent workflow-induction system discussed at ~36:53
- [MemGPT: Towards LLMs as Operating Systems (arXiv)](https://arxiv.org/abs/2310.08560) — the tiered memory hierarchy discussed at ~44:11
- [Generative Agents: Interactive Simulacra of Human Behavior (arXiv)](https://arxiv.org/abs/2304.03442) — the memory-stream/reflection architecture, re-cited from [[Lecture 1 - What Are AI Agents|Lecture 1]]
- [Reflexion: Language Agents with Verbal Reinforcement Learning (arXiv)](https://arxiv.org/abs/2303.11366) — re-cited from [[Lecture 1 - What Are AI Agents|Lecture 1]]
- [Sleep-Time Compute: Beyond Inference Scaling at Test-Time (arXiv)](https://arxiv.org/abs/2504.13171) — the offline reasoning/consolidation method discussed at ~58:26
- [A-MEM: Agentic Memory for LLM Agents (arXiv)](https://arxiv.org/abs/2502.12110) — the dedicated memory-management-agent system discussed at ~1:05:08
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory (arXiv)](https://arxiv.org/abs/2504.19413) — the add/update/delete/no-op knowledge-graph memory system discussed at ~1:06:00
- [Zep: A Temporal Knowledge Graph Architecture for Agent Memory (arXiv)](https://arxiv.org/abs/2501.13956) — the episodes/entities/communities knowledge-graph system discussed at ~25:12
- [LoCoMo: Evaluating Long-Term Conversational Memory of LLM Agents (arXiv)](https://arxiv.org/abs/2402.17753) — the simulated multi-day conversation benchmark discussed at ~1:07:44
- [PersonaMem (arXiv)](https://arxiv.org/abs/2504.14225) — the evolving-persona, multiple-choice personalization benchmark discussed at ~1:09:47
- [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory (arXiv)](https://arxiv.org/abs/2410.10813) — briefly mentioned at ~1:11:41
- [PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action (arXiv)](https://arxiv.org/abs/2409.00138) — the weekly-report privacy-leakage example discussed at ~1:16:46
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework

## Footnotes
[^1]: Sumers, Theodore R., et al. "Cognitive Architectures for Language Agents." 2023/2024 (CoALA) — source of the working/episodic/semantic/procedural memory taxonomy walked through at ~6:51.
[^2]: Wang, Guanzhi, et al. "Voyager: An Open-Ended Embodied Agent with Large Language Models." 2023 — source of the skill-library results discussed at ~31:45.
[^3]: Wang, Zora Zhiruo, et al. "Agent Workflow Memory." 2024 — source of the workflow-induction system discussed at ~36:53.
[^4]: Packer, Charles, et al. "MemGPT: Towards LLMs as Operating Systems." 2023/2024 — source of the tiered memory hierarchy, working-context tool calls, and KV-cache trade-off discussed at ~44:11–49:19.
[^5]: Park, Joon Sung, et al. "Generative Agents: Interactive Simulacra of Human Behavior." 2023 — source of the memory-stream/reflection architecture and ablation results discussed at ~55:21–58:08.
[^6]: Lin, Kevin, et al. "Sleep-Time Compute: Beyond Inference Scaling at Test-Time." 2025 — source of the pre-reasoning/consolidation method and AIME results discussed at ~58:26–1:03:01.
[^7]: Xu, Wujiang, et al. "A-MEM: Agentic Memory for LLM Agents." 2025 — source of the dedicated memory-agent pattern discussed at ~1:05:08.
[^8]: Chhikara, Prateek, et al. "Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory." 2025 — source of the add/update/delete/no-op memory operations discussed at ~1:06:00.
[^9]: Rasmussen, Preston, et al. "Zep: A Temporal Knowledge Graph Architecture for Agent Memory." 2025 — source of the episodes/entities/communities hierarchy discussed at ~25:12.
[^10]: Maharana, Adyasha, et al. "LoCoMo: Evaluating Long-Term Conversational Memory of LLM Agents." 2024 — source of the recall-vs-accuracy finding discussed at ~1:08:50.

## Claude's pick — what I'd flag as most important
- The recurring "retrieving the correct memory is not the same as using it well" theme — shown three separate times (LoCoMo's recall-vs-accuracy inversion, MemoryArena's dedicated memory agents scoring worst, and the "small wins" over-personalization example) — is the single most load-bearing idea in this lecture for anyone actually shipping a memory feature: don't stop at measuring retrieval accuracy, measure whether retrieval improves the final answer.
- MemGPT's KV-cache trade-off, surfaced almost as an aside in Q&A, is an easy-to-miss but genuinely important cost that any tool-based memory-editing architecture inherits — worth weighing explicitly against append-only alternatives before adopting this pattern.
- The three closing open problems (what to forget, trust/privacy, over-personalization) are presented as unsolved, not merely "areas for future work" — treat any production memory system today as operating with known, unresolved gaps in exactly these three areas, not as a finished component.

## Related
- Previous: [[Lecture 6 - AI Agent Design Patterns, ReAct, CodeAct and More]]
- Next: [[Lecture 8 - Multi-Agent Systems, When More Agents Help or Hurt]]
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
