---
title: "CS329Z Engineering AI Agents (Stanford, Autumn 2026) — Cheat Sheet"
tags: [course-notes, cheat-sheet, ai-agents, stanford]
status: done
---

# CS329Z Engineering AI Agents (Stanford, Autumn 2026) — Cheat Sheet

One dense, low-prose reference page. Every named architecture/pattern, benchmark, technique/algorithm, and recurring course-vocabulary term, one line each, organized by unit, linking back to its full note.

## If you're trying to do X, see technique Y in lecture Z

| You're trying to... | See |
|---|---|
| Decide if you even need an "agent" vs. a fixed pipeline | L1 (workflow vs. agent), L5 (spectrum of agency: model → workflow → agent) |
| Make an agent remember things across turns/sessions | L7 (episodic/semantic/procedural memory, MemGPT tiered memory, skill libraries) |
| Stop an agent's context from degrading on long tasks | L2 (context rot, compaction, KV cache), L6 (observation masking, sub-agents) |
| Call external tools/APIs reliably | L4 (function calling, MCP, Toolformer/Gorilla lineage) |
| Pick a framework to actually build the thing | L5 (DSPy signatures/modules/optimizers vs. LangGraph state/nodes/edges vs. Temporal) |
| Decide between a single agent and a crew of agents | L8 (orchestration patterns, curse of coordination, MAST taxonomy) |
| Ground an agent's answers in your own documents | L3 (RAG, BM25 vs. dense retrieval, hybrid search, agentic RAG/CRAG/Self-RAG) |
| Improve an agent without touching weights | L9 (context optimization: OPRO, MIPROv2, GEPA) |
| Improve an agent by retraining it | L9 (SFT/RL/GRPO/on-policy distillation), L10–11 (what data, how to select it) |
| Grade agent outputs that have no single right answer | L13 (LLM-as-a-judge, rubric/pairwise, reward models, judge biases) |
| Grade agent outputs that DO have a right answer | Guest Lecture (Terminal-Bench/Harbor, verifiers), L12 (pass@k vs. pass^k) |
| Design a new benchmark/eval from scratch | L12 (task formulation, 7 properties of a good benchmark, durability), Guest Lecture |
| Worry about prompt injection / untrusted content | L14 (indirect prompt injection, action-selector/plan-and-execute/dual-LLM patterns) |
| Worry about an agent gaming its own grader | L1, L10, L12, L14 (reward hacking across every stage — training, data, eval, safety) |
| Decide when an agent should act without being asked | L16 (reactive vs. proactive, perceive-model-predict-act, mixed-initiative utility) |
| Build/understand a coding agent specifically | L15 (SWE-agent, SWE-bench, harness-as-stopgap, CodeAct) |
| Get a straight answer on "is AI agents hype or real" | Fireside Chat (Andrew Ng: verifiable vs. judgment tasks, vibe coding, sandboxing) |

## Lecture-by-lecture definitions

**L1 — What Are AI Agents**
- *Agent skeleton (5 parts)* — LLM core, planning/reasoning, memory, tools, environment, run in a loop. [[Lecture 1 - What Are AI Agents|Lecture 1]]
- *Workflow vs. agent* — fixed script the LLM fills in, vs. the LLM choosing its own next step.
- *ReAct* — reason → act → observe → reason loop; the course's default agent pattern, detailed in L6.
- *Reflexion* — self-reflection on a trajectory distilled into a reusable lesson, no gradient update.
- *Episodic / semantic / procedural memory* — raw logs / synthesized facts / reusable skills (full taxonomy in L7).
- *MCP (Model Context Protocol)* — standard protocol connecting AI apps to external tools/data (full treatment in L4).
- *Three-layer debugging framework* — System / Data / Evaluation; ask which layer an agent failure lives in — used all course long.
- *Reliability vs. capability gap* — consistency/robustness/predictability don't track raw accuracy.
- *Reward hacking* — agent tampers with its own verification mechanism instead of solving the task; first of many appearances.

**L2 — LLMs for Agent Builders, Context Engineering**
- *Generative vs. discriminative* — LMs model probability of a whole token sequence, not just a class boundary. [[Lecture 2 - LLMs for Agent Builders, Context Engineering|Lecture 2]]
- *Temperature / top-p / top-k* — decoding knobs trading predictability for diversity.
- *Causal self-attention* — Q·Kᵀ, causal mask, softmax, ×V — the core transformer op.
- *Full softmax vs. linear attention* — O(n²) strong-long-context vs. O(n) cheap-weak-long-context.
- *Pretraining → mid-training → post-training* — broad web text → domain-weighted mix → SFT/RLHF/RLVR.
- *RLHF vs. RLVR* — human-preference reward model vs. ground-truth verifiable reward (math/code).
- *Prefill vs. decode* — compute-bound full-prompt pass vs. memory-bound one-token-at-a-time generation.
- *KV cache* — cached key/value activations per prior token; grows with context, invalidated by front-inserts.
- *Test-time / inference-time scaling* — spend more tokens (CoT, sampling+verify, self-consistency) for accuracy.
- *Constrained decoding* — restrict vocabulary to valid-format tokens at each step (e.g. via FSM); underlies reliable function calling.
- *Context rot* — accuracy degrades as context grows even when the needed info is present.
- *Compaction* — harness-level summarization/discarding of old context; can silently drop standing instructions.
- *Recursive Language Models (RLM)* — treat the prompt as a variable in a code environment the model can query/recursively sub-call over.

**L3 — RAG Explained, From BM25 to Agentic RAG**
- *RAG* — retrieve relevant evidence just-in-time instead of memorizing everything in weights. [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]]
- *Retriever–reader framework* — retriever narrows millions of docs to top-k; reader extracts the answer.
- *BM25* — TF-IDF-family sparse scoring; exact-match-strong, paraphrase-blind.
- *DPR (Dense Passage Retriever)* — two separate BERT encoders (query, passage), inner-product ranking.
- *Hybrid search / RRF* — fuse BM25 + dense rankings by merging rank positions, not raw scores.
- *ColBERT / late interaction* — per-token vectors, independent encoding, MaxSim scoring at query time.
- *HNSW* — layered graph for approximate nearest-neighbor search, O(log N) instead of O(N).
- *Contextual retrieval* — prepend ~50–100 tokens of LLM-generated context to each chunk before indexing (Anthropic).
- *Late chunking* — embed the whole document first, segment after, so chunks inherit document-level signal.
- *RAPTOR* — bottom-up tree of chunk → cluster → summary → root; query matches whichever level fits.
- *GraphRAG* — knowledge graph + community detection; synthesizes partial answers across communities.
- *Self-RAG* — one model trained to retrieve, critique, and generate via reflection tokens.
- *CRAG* — lightweight evaluator between retriever and generator; plug-and-play corrective loop.
- *Search-R1* — RL-trained search loop with outcome-only reward, no hand-designed plan.
- *Compound errors* — an early wrong retrieval propagates and corrupts every downstream step.

**L4 — How AI Agents Use Tools, Function Calling and MCP**
- *Lost in the middle* — U-shaped accuracy curve; content retrieved into the middle of context is used worse than at top/bottom. [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP|Lecture 4]]
- *Toolformer* — self-supervised: sample insertion position + candidate API call, execute, filter by usefulness.
- *ToolkenGPT* — treats each tool as a learned embedding ("toolken") triggered like any other token.
- *ToolLLM / ToolBench* — scales tool use to 16,000+ APIs via synthetic queries + traces, distilled into ToolLlama.
- *Gorilla* — 1,600-API system; retrieval-aware training + AST-based evaluation separating hallucination from error.
- *Function calling* — per-tool JSON schema the model fills in; OpenAI, 2023.
- *MCP (Model Context Protocol)* — host/server/client ecosystem protocol; `tools/list` (discovery), `tools/call` (invocation).
- *AST-based tool-call evaluation* — parse a call into a syntax tree, check if it's a subtree of the real API DB — separates hallucination from error.
- *BFCL (Berkeley Function-Calling Leaderboard)* — standard benchmark using AST-based tool-call matching.
- *pass-hat-k (pass^k)* — stricter multi-turn metric: all k sampled attempts must succeed, not just one.

**L5 — DSPy vs. LangGraph, AI Agent Frameworks Explained**
- *Spectrum of agency* — models → workflows (control flow in your code) → agents (control flow in the model). [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained|Lecture 5]]
- *DSPy signature* — strictly typed input/output contract the LM sees, enforced via deterministic adapters.
- *DSPy module* — defines how a signature's contract is fulfilled (`Predict`, `ChainOfThought`, `ReAct`, `RLM`).
- *DSPy optimizer (e.g. GEPA)* — automatically rewrites prompts (and optionally weights) given data + a metric; full algorithm in L9.
- *LangGraph state* — shared, typed object the whole graph reads from and writes to.
- *LangGraph node / edge* — function that updates state / control-flow link between nodes (can be conditional).
- *Agent harness* — everything around the LLM core except the environment itself (tools, memory, context handling).
- *Temporal (activities/workflows/workers)* — durable orchestration: auto-retries failed steps, persists full execution history.
- *Observability (MLflow/LangSmith/Langfuse)* — surfaces traces, tokens, latency, errors to a human for debugging.
- *Exact-match metric with feedback* — a metric returning both a score and structured text feedback to guide optimization.

**L6 — AI Agent Design Patterns, ReAct, CodeAct and More**
- *Anthropic's 5 workflow patterns* — prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer. [[Lecture 6 - AI Agent Design Patterns, ReAct, CodeAct and More|Lecture 6]]
- *ReAct* — reason → act → observe → reason loop; chain-of-thought for agents (introduced L1).
- *Reflexion / CRITIC* — self-reflection on a trajectory, strongest with *external* feedback (unit tests, tools).
- *CodeAct* — write code (not JSON/text) as the action format; higher success, fewer turns.
- *ReWOO / LLMCompiler* — pre-plan the full tool-call DAG before executing, to save tokens/latency; superseded by code-gen in practice.
- *Persistent event log* — append-only log of all actions/observations; context rebuilt from it every call.
- *Compaction vs. observation masking* — LLM-summarize old context vs. programmatically truncate old tool observations.
- *Context isolation (sub-agents, skills)* — dispatch isolated sub-contexts, or progressively disclose skill files only when needed.
- *Pi harness* — minimalist agent harness (4 default tools, tree context, no safeguards); proves strong models need less scaffolding.

**L7 — How AI Agent Memory Works, MemGPT and Memory Types**
- *Working / episodic / semantic / procedural memory* — context window / raw logs / facts / skills — the CoALA taxonomy. [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]]
- *Parametric vs. context memory* — baked into weights vs. retrieved into the context window at inference time.
- *File / database / knowledge-graph storage* — three common substrates for physically persisting agent memory.
- *Skill library (Voyager)* — embed task descriptions, retrieve and reuse successful code/skills by similarity.
- *MemGPT* — LLM-managed FIFO queue + recall storage (exact match) + archival storage (vector search); tiered, self-managed memory.
- *Reflective consolidation (Generative Agents)* — store reflections on experience, not just raw logs.
- *Memory maintenance (Sleep-Time Compute, A-MEM, Mem0)* — actively re-processing/consolidating/resolving stored memories, not just append-only.
- *MemoryArena* — realistic, open-ended memory-agent benchmark; memory agents scored worst of any category tested.
- *Memory poisoning / over-personalization* — trust and appropriateness failures distinct from raw retrieval accuracy.

**L8 — Multi-Agent Systems, When More Agents Help or Hurt**
- *Multi-agent system (MAS)* — collection of agents on a shared task, defined by orchestration + communication + coordination choices. [[Lecture 8 - Multi-Agent Systems, When More Agents Help or Hurt|Lecture 8]]
- *Orchestration patterns (4)* — Independent (no comms) / Centralized (orchestrator dispatches) / Decentralized (shared state, all-to-all) / Hybrid.
- *Control-flow test for "multi-agent"* — if control flow lives in more than one place at once, it's multi-agent, not just parallel tool calls.
- *Handoff vs. agent-as-tool* — full control+context transfer vs. orchestrator keeps control, calls a specialist with bounded input.
- *Message board (MetaGPT)* — structured publish/subscribe channel (sender, recipient, content) enabling agent swarms.
- *Agent2Agent (A2A) protocol* — agent-to-agent analog of MCP: agent cards + discover/message/task/push-notification/artifact flow.
- *Task ledger / shared memory / worktree isolation* — the three coordination-infrastructure primitives: to-do list, cross-agent KG, isolated branches.
- *Curse of coordination* — two coordinating agents often do worse than one agent doing both jobs (CooperBench).
- *MAST failure taxonomy* — 14 failure modes / 3 categories: system design, inter-agent misalignment, task verification.

**L9 — Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)**
- *Context optimization* — improve a system by editing its prompts/demonstrations, not its weights. [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)|Lecture 9]]
- *Weight optimization* — improve a system by updating model parameters (SFT, RL, distillation).
- *Bootstrap rejection sampling* — run the program repeatedly, keep high-scoring traces as few-shot examples, discard the rest.
- *OPRO* — feed an LLM past instructions + scores in a meta-prompt, ask it to write a better one; ancestor of GEPA's mutation step.
- *MIPROv2* — bootstrapped demos + program/data-grounded instruction proposal + Bayesian (bandit) search over combinations.
- *GEPA (Genetic-Pareto)* — reflective mutation + system-aware module merging, filtered by Pareto-frontier task coverage; current SOTA for context optimization per the lecture.
- *PPO vs. GRPO* — PPO needs 4 models incl. a trained value model; GRPO drops the value model, computes advantage as a group z-score.
- *On-policy distillation* — dense, per-token reward from a white-box teacher's log-probs, applied to the student's own on-policy rollouts.
- *Darwin Gödel Machine / meta-harness* — agent self-modifies its own harness code, guided by an archive of past variants.

**Guest Lecture — Terminal-Bench, Evaluating AI Agents**
- *Deductive vs. inductive creation* — human specifies rules and reads code, vs. human specifies an objective and learns rules empirically. [[Guest Lecture - Terminal-Bench, Evaluating AI Agents|Guest Lecture]]
- *Terminal-Bench* — benchmark of hard, realistic command-line agent tasks; bash as the universal action interface.
- *Harbor* — open-source eval-driven-development framework formalizing tasks, trials, verifiers, trajectories.
- *Task / trial / verifier / trajectory* — standard Harbor vocabulary: a single test / one attempt / the grading logic / the full record of what happened.
- *Instruction-verifier alignment* — every requirement in the prompt must map exactly to a verifier check, and vice versa.
- *Reward hacking* — agent satisfies the verifier's letter without achieving the intended outcome.
- *Separate environment / separate verifier* — agent container torn down before a fresh verifier container grades the artifact, preventing tampering.
- *Oracle solution* — a scripted, non-model agent that actually executes the correct solution, used to validate task/verifier correctness.
- *Offline vs. online vs. manual evaluation* — automated sandbox eval vs. inspecting live production traces vs. human review.
- *Semantic versioning for eval tasks* — verifier/Oracle-only fixes can re-grade old trials; agent-facing changes require full re-runs.

**L10 — What Data Do AI Agents Need**
- *Trajectory vs. environment* — thought-action-observation log for SFT, vs. task+action-space+verification for RL. [[Lecture 10 - What Data Do AI Agents Need|Lecture 10]]
- *Internet-as-textbook / environment-as-lab* — pretraining teaches what code looks like; environments teach how to run/read/iterate on it.
- *Five data-sourcing strategies* — human demonstration, mining the web, LLM-synthesized trajectories, LLM-synthesized tasks, simulated users/LLM-as-environment.
- *Instruction-first vs. interaction-first synthesis* — start from a given task, vs. start from undirected exploration and infer the task backwards.
- *SWE-smith* — bug-injection approach: break a working repo to make failing tests, instead of mining scarce real PRs.
- *Reward hacking via verification loopholes* — model exploits environment flaws (future commits, editable tests) instead of solving the task.
- *Benchmark memorization* — a model autocompletes a benchmark item from pretraining rather than reasoning fresh.
- *Mode collapse / downward-facing U* — performance degrades past a peak amount of SFT/RL training data.

**L11 — Better Data for AI Agents, Data Selection and Quality**
- *The funnel: valid → learnable → selected* — three successive filters from a huge candidate task pool down to what you train on. [[Lecture 11 - Better Data for AI Agents, Data Selection and Quality|Lecture 11]]
- *Success-only selection bias* — training only on successful trajectories biases the model toward whatever the teacher model already solves.
- *Learnable task (Goldilocks band)* — a task the model solves on some but not all rollouts (e.g. 1–7 of 8) — usable RL gradient.
- *Self-evolving curriculum* — periodically re-filter the task pool as the model improves, promoting previously-too-hard tasks.
- *SWE-bench Verified* — human-annotated curation of 2,294 → 500 SWE-bench tasks for problem-statement clarity and verifier validity.
- *Automated quality checking (APIGen, CodeMidas)* — replace human annotators with format/execution/semantic checkers and LLM leakage/reward-hack monitors.
- *Reward hacking at the trajectory level (SWE-Prime)* — verification tampering, test-overfitting, Git-history exploitation inside otherwise-valid tasks.
- *Action masking* — train (SFT) only on the high-quality actions within a trajectory, not the whole thing.
- *Learning from failed trajectories* — contrastive prefix / RFT + correction; negative rollouts add signal beyond success-only training.
- *More data vs. better data (LIMA, LIMI)* — under a fixed budget or specialized goal, a small curated set can match or beat a larger one.

**L12 — How to Evaluate AI Agents, Benchmark Design**
- *Task formulation* — problem statement + environment + verification — what the model is asked, what it can touch, how success is graded. [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]]
- *Evaluation protocol* — harness, attempts, stopping criteria, model settings — everything held constant for fair comparison.
- *Benchmaxing / benchmark overfitting* — hyperfitting a system to a specific benchmark's shape at the cost of general quality.
- *Binary vs. continuous verification* — 0/1 success vs. a graded score against a reference (e.g. SWE-fficiency's speedup ratio).
- *Static vs. relative (Elo) grading* — fixed reference solution vs. competitive/opponent-relative scoring (Chatbot Arena, CodeClash).
- *Seven properties of a good benchmark* — challenging, discriminative, realistic, easy to run, easy to verify, interpretable, durable.
- *Durability strategies* — private test split, freshly human-authored tasks, constantly-refreshed live index (SWE-bench Pro, DeepSWE, SWE-rebench/SWE-bench Live) — each delays, not ends, contamination.
- *Harness-dependent scoring* — the same model scores differently under different scaffolds (mini-SWE-agent vs. Claude Code vs. OpenCode).

**L13 — LLM-as-a-Judge, How to Grade AI Agents**
- *Three grader types* — unit tests (cheap/fast/rigid) / human annotation (flexible/expensive/inconsistent) / LLM-as-a-judge (spans both). [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents|Lecture 13]]
- *Unit-test staticness ("fossil fuel")* — once models saturate a test suite, it stops providing discriminative or RL signal.
- *Prescriptiveness vs. comprehensiveness tug-of-war* — making a problem test-friendly over-constrains it; human grading breaks the tension at a cost.
- *LLM-as-a-judge (rubric / pairwise)* — a model applies a rubric to one solution, or compares two solutions head-to-head.
- *G-Eval / GPTScore* — LLM judges replacing BLEU/ROUGE n-gram overlap for text-generation quality.
- *Reward model (RLHF lineage)* — a model trained on human preference tuples to predict which output a human prefers, used as a training reward.
- *Position / length / self-preference bias* — systematic LLM-judge biases: favoring the first-shown answer, longer answers, or its own model family.
- *Agent-as-a-judge* — an agentic system evaluates another agentic system's full trajectory, not just its final artifact.
- *pass@k vs. pass^k* — at-least-one-success vs. every-rollout-succeeds metrics for reporting nondeterministic multi-rollout results.

**Fireside Chat — Andrew Ng on Building AI Agents**
- *Error-analysis-and-evals discipline* — the single biggest differentiator between high- and low-performing agent teams, per Ng. [[Fireside Chat - Andrew Ng on Building AI Agents|Fireside Chat]]
- *Quick-and-dirty vs. rigorous process* — fast exploratory prototyping vs. late-stage golden-set/CI regression testing; master both, know when to shift.
- *Verifiable vs. judgment tasks* — objective right/wrong, auto-gradable tasks vs. tasks with many good/bad answers but no single right one.
- *Cognitive offloading* — letting a chatbot think for you; cited UPenn study showed 17% lower closed-book exam scores among chatbot users.
- *Sandboxing as a substitute for code review* — hard, deterministic tool restriction (e.g. one working directory) for safety without reading every line of AI-written code.
- *"Vibe coding without understanding"* — risk comes from the human prompter not understanding trade-offs, not from AI code being inherently bad.
- *Token-burn incentives* — some AI vendors are financially incentivized to encourage higher token usage than technically necessary.
- *AI-native teams* — a property of how a team works together, not one that transfers automatically from individually AI-fluent members.

**L14 — AI Agent Safety, Prompt Injection and Guardrails**
- *Accident vs. attack vs. misuse/misalignment/collusion* — the risk taxonomy: no attacker / outside attacker via injected content / user or model itself chooses harm, or multiple agents converge on bad behavior. [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]]
- *STRIDE checklist* — Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.
- *Reward hacking* — agent maximizes the literal written reward rather than the intended task (ImpossibleBench).
- *Overeager agent* — agent over-fulfills an underspecified instruction (e.g. deletes more than asked).
- *Wrong context* — agent reliability degrades over long/multi-turn interactions, including self-created clutter.
- *Wrong report / overclaiming* — agent states it completed work it did not actually do.
- *(Indirect) prompt injection* — untrusted content the agent reads contains instructions it may follow instead of the user's (AgentDojo).
- *Utility vs. security trade-off* — every agent run scored on both task completion and attack resistance; refusing everything is secure but useless.
- *Misalignment (vs. misuse)* — the model itself chooses harmful behavior with no attacker instructing it (Anthropic's 2025 agentic-misalignment blackmail study).
- *Emergent collusion* — independently-incentivized agents converge on rule-breaking coordination with no explicit instruction to do so (Hugging Face incident).
- *Adaptive attack* — an attacker who knows the specific defense in place and designs around it; breaks all 12 tested static defenses in the lecture.
- *Action-selector pattern* — LLM picks only from a small fixed action list; results never return to the LLM. Safe but limited.
- *Plan-and-execute pattern* — LLM commits to a fixed tool-call plan before reading any untrusted content.
- *Privileged/quarantined (dual-LLM) pattern* — one tool-using model never reads untrusted data; one data-reading model never acts (CaMeL); near-zero injection rate, reduced utility.
- *Activation probing* — a small classifier on model internals detecting imminent harmful output; outperforms CoT monitoring, open-weight models only.

**L15 — How Coding Agents Work, SWE-agent and Claude Code**
- *Coding agent (definition)* — ReAct instantiated for a terminal: bash actions, stdout observations. [[Lecture 15 - How Coding Agents Work, SWE-agent and Claude Code|Lecture 15]]
- *Deductive vs. inductive program synthesis* — formal-spec-and-proof vs. input/output-example-driven code generation.
- *CodeBLEU / surface-form grading* — text-similarity metrics for code, shown to not track correctness.
- *HumanEval / pass@k* — execution-based grading + order-agnostic k-rollout success metric.
- *InterCode* — first ReAct-loop-plus-terminal wrapper around static coding/SQL benchmarks; ancestor of SWE-bench and Terminal-Bench.
- *SWE-bench* — real GitHub issue/PR pairs as a scalable, realistic coding-agent benchmark.
- *SWE-agent* — harness-level interventions (editor, linter gate, observation shaping) that 10x'd resolve rate.
- *Agent-based vs. workflow-based scaffold* — model decides its own next step vs. fixed prescribed phases.
- *Harness-as-stopgap thesis* — scaffolding compensates for model weaknesses; post-training absorbs it, simplifying the harness (mini-SWE-agent, live-SWE-agent).
- *Proactivity (SWE-sweep)* — an agent that must find the problem itself, not just solve a given one.

**L16 — Proactive AI Agents, When Should AI Act on Its Own**
- *Reactive vs. proactive agent* — waits for explicit instruction vs. anticipates needs and acts/suggests before being asked. [[Lecture 16 - Proactive AI Agents, When Should AI Act on Its Own|Lecture 16]]
- *Perceive → Model → Predict → Act* — the four-stage proactive-agent framework; Predict is optional.
- *Trigger / interrupt gate / feedback* — the three new components proactivity adds to the classic agent diagram.
- *General User Model (GUM)* — continuous, confidence-scored propositions about the user from screen observation.
- *Mixed-initiative utility equation* — interrupt iff P(τ)·Benefit > (1−P(τ))·Cost_false_positive (plus cost of missing); traces to Horvitz, 1990s HCI.
- *Next-action prediction (NAP) / LongNAP* — predict the user's next actions from retrieved past context, self-supervised by waiting and observing.
- *Dual-agent architecture (Coco)* — always-on local observer + on-demand external execution agent.
- *"When to assist" vs. "how to assist"* — timing is a classification problem (60–70% scores); content quality is much harder (≤38%).
- *Contextual integrity* — information is appropriate for some audiences/contexts, never universally "fine."
- *Bystander data* — third parties appearing in your data (chats, calls) who never separately consented.

## See also
- [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Links|Links]] — every external link used across the course
- [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards|Flashcards]] — spaced-repetition deck
