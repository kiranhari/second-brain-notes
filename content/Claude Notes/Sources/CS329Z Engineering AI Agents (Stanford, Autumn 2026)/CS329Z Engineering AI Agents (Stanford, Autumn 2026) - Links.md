---
title: "CS329Z Engineering AI Agents - Links"
tags: [links, cs329z]
---

# CS329Z Engineering AI Agents — Links

Every external link used across this course's notes, by lecture.

## Lecture 1 — What Are AI Agents?
- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv)](https://arxiv.org/abs/2210.03629) — the ReAct loop and the HotpotQA failure-mode breakdown
- [Reflexion: Language Agents with Verbal Reinforcement Learning (arXiv)](https://arxiv.org/abs/2303.11366) — the self-reflection mechanism
- [Gorilla: Large Language Model Connected with Massive APIs (arXiv)](https://arxiv.org/abs/2305.15334) — the 1,600+ API tool-use system
- [Generative Agents: Interactive Simulacra of Human Behavior (arXiv)](https://arxiv.org/abs/2304.03442) — the Smallville/memory-stream project
- [Voyager: An Open-Ended Embodied Agent with Large Language Models (arXiv)](https://arxiv.org/abs/2305.16291) — the procedural-memory/skill-library Minecraft agent
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework

## Lecture 5 — DSPy vs. LangGraph: AI Agent Frameworks Explained
- [DSPy documentation](https://dspy.ai/) — signatures, modules, adapters, and optimizers (including GEPA)
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines (arXiv)](https://arxiv.org/abs/2310.03714) — the foundational DSPy paper
- [LangGraph documentation](https://langchain-ai.github.io/langgraph/) — state, nodes, edges, and `create_agent`
- [Temporal documentation](https://docs.temporal.io/) — activities, workflows, workers, durable execution
- [mini-SWE-agent (GitHub)](https://github.com/SWE-agent/mini-swe-agent) — minimalist, bash-only, stateless-terminal harness
- [OpenHands (GitHub)](https://github.com/All-Hands-AI/OpenHands) — event-sourced-context, persistent-terminal harness
- [Hacker News: discussion of DSPy](https://news.ycombinator.com/item?id=41214178) — community pushback on DSPy's abstractions
- [DSPy GitHub issue #1344](https://github.com/stanfordnlp/dspy/issues/1344) — optimizer (COPRO) brittleness
- [DSPy GitHub issue #1338](https://github.com/stanfordnlp/dspy/issues/1338) — pickling crash mid-optimizer-compile
- [DSPy GitHub discussion #1078](https://github.com/stanfordnlp/dspy/issues/1078) — community pattern of composing DSPy modules inside LangGraph
- [GitHub Community discussion on LangChain "bloat"](https://github.com/orgs/community/discussions/182015) — practitioner criticism of LangChain/LangGraph overhead
- [pydantic-ai GitHub issue #3701](https://github.com/pydantic/pydantic-ai/issues/3701) — real Temporal-determinism violation in agent-framework integration
- [Temporal blog: Temporal + LangGraph plugin, durable execution](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution) — the 2026 official integration between the two tools
- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv)](https://arxiv.org/abs/2210.03629) — architecture behind `dspy.ReAct`, re-cited from Lecture 1

## Lecture 3 — RAG Explained: From BM25 to Agentic RAG
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)](https://arxiv.org/abs/2005.11401) — the original RAG architecture (Lewis et al.)
- [Dense Passage Retrieval for Open-Domain Question Answering (arXiv)](https://arxiv.org/abs/2004.04906) — the DPR dual-encoder architecture
- [Introducing Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval) — the contextual chunking technique and failure-rate numbers
- [RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval (arXiv)](https://arxiv.org/abs/2401.18059) — the Stanford hierarchical-tree RAG system
- [From Local to Global: A GraphRAG Approach to Query-Focused Summarization (arXiv)](https://arxiv.org/abs/2404.16130) — the GraphRAG system
- [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT (arXiv)](https://arxiv.org/abs/2004.12832) — the late-interaction/MaxSim architecture
- [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection (arXiv)](https://arxiv.org/abs/2310.11511) — the reflection-token architecture
- [Corrective Retrieval Augmented Generation, CRAG (arXiv)](https://arxiv.org/abs/2401.15884) — the evaluator-based corrective loop
- [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning (arXiv)](https://arxiv.org/abs/2503.09516) — the RL-trained search agent

## Lecture 4 — How AI Agents Use Tools: Function Calling & MCP
- [Lost in the Middle: How Language Models Use Long Contexts (arXiv)](https://arxiv.org/abs/2307.03172) — the U-shape position-bias paper
- [Toolformer: Language Models Can Teach Themselves to Use Tools (arXiv)](https://arxiv.org/abs/2302.04761) — the five-tool self-supervised training method
- [ToolkenGPT: Augmenting Frozen Language Models with Massive Tools via Tool Embeddings (arXiv)](https://arxiv.org/abs/2305.11554) — the toolken/embedding-based tool triggering
- [ToolLLM: Facilitating Large Language Models to Master 16000+ Real-world APIs (arXiv)](https://arxiv.org/abs/2307.16789) — the ToolBench dataset and ToolLlama distillation
- [Gorilla: Large Language Model Connected with Massive APIs (arXiv)](https://arxiv.org/abs/2305.15334) — the 1,600-API, AST-based evaluation system
- [Model Context Protocol — official specification](https://modelcontextprotocol.io/) — the host/server/client, tools/list, tools/call vocabulary
- [Berkeley Function-Calling Leaderboard (Gorilla project)](https://gorilla.cs.berkeley.edu/leaderboard.html) — the live function-calling benchmark
- [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv)](https://arxiv.org/abs/2406.12045) — the retail/airline customer-interaction dataset and pass-hat-k metric
- [CS329Z Lecture 4 — YouTube](https://www.youtube.com/watch?v=s0S38lz6O7M) — the lecture video itself

## Lecture 2 — LLMs for Agent Builders: Context Engineering
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance (Chroma, July 2025)](https://trychroma.com/research/context-rot) — the 18-model study backing the context-rot claim
- [Recursive Language Models (alexzhang13.github.io)](https://alexzhang13.github.io/blog/2025/rlm/) — the original RLM blog post and results
- [Recursive Language Models (arXiv:2512.24601)](https://arxiv.org/abs/2512.24601) — the full RLM paper
- [Think, But Don't Overthink: Reproducing Recursive Language Models (arXiv:2603.02615)](https://arxiv.org/abs/2603.02615) — reproduction study showing deeper recursion can hurt
- [Attention Is All You Need (arXiv)](https://arxiv.org/abs/1706.03762) — the original transformer paper
- [CS329Z Lecture 2 — YouTube](https://www.youtube.com/watch?v=Vr1NzH8bT44) — the lecture video itself
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)

## Lecture 9 — Optimizing AI Agents: Prompts vs. Weights (GEPA, GRPO)
- [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning (arXiv)](https://arxiv.org/abs/2507.19457) — the Pareto-frontier genetic prompt-evolution algorithm
- [MIPROv2 / Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs (arXiv)](https://arxiv.org/abs/2406.11695) — the Bayesian-search instruction/demo optimizer
- [Large Language Models as Optimizers, OPRO (arXiv)](https://arxiv.org/abs/2309.03409) — the "take a deep breath" meta-prompt optimizer
- [STaR: Bootstrapping Reasoning With Reasoning (arXiv)](https://arxiv.org/abs/2203.14465) — the rejection-sampling reasoning-trace bootstrapping method
- [Fantastically Ordered Prompts and Where to Find Them (arXiv)](https://arxiv.org/abs/2104.08786) — the few-shot ordering/entropy paper
- [TextGrad: Automatic "Differentiation" via Text (arXiv)](https://arxiv.org/abs/2406.07496) — the natural-language backpropagation method
- [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (arXiv)](https://arxiv.org/abs/2501.12948) — the GRPO-based training pipeline
- [Proximal Policy Optimization Algorithms (arXiv)](https://arxiv.org/abs/1707.06347) — the PPO algorithm and Generalized Advantage Estimate
- [On-Policy Distillation (Thinking Machines)](https://thinkingmachines.ai/blog/on-policy-distillation/) — the chess-coaching analogy and Qwen3 distillation results
- [FireAct: Toward Language Agent Fine-tuning (arXiv)](https://arxiv.org/abs/2310.05915) — the ReAct-trace fine-tuning method
- [The Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents (arXiv)](https://arxiv.org/abs/2505.22954) — the self-modifying-harness agent
- [Papillon: Privacy-Preserving Inference via GEPA-Optimized Local/Remote LLM Pipelines (arXiv)](https://arxiv.org/abs/2410.17127) — the privacy-preserving prompt-evolution example
- [CS329Z Lecture 9 — YouTube](https://www.youtube.com/watch?v=e_m99aR7_3Q) — the lecture video itself

## Lecture 7 — How AI Agent Memory Works: MemGPT & Memory Types
- [Cognitive Architectures for Language Agents, CoALA (arXiv)](https://arxiv.org/abs/2309.02427) — the working/episodic/semantic/procedural memory taxonomy
- [Voyager: An Open-Ended Embodied Agent with Large Language Models (arXiv)](https://arxiv.org/abs/2305.16291) — the Minecraft skill-library agent, re-cited from Lecture 1
- [Agent Workflow Memory (arXiv)](https://arxiv.org/abs/2409.07429) — the web-agent workflow-induction system
- [MemGPT: Towards LLMs as Operating Systems (arXiv)](https://arxiv.org/abs/2310.08560) — the tiered memory hierarchy (working context, FIFO queue, recall storage, archival storage)
- [Generative Agents: Interactive Simulacra of Human Behavior (arXiv)](https://arxiv.org/abs/2304.03442) — the memory-stream/reflection architecture, re-cited from Lecture 1
- [Reflexion: Language Agents with Verbal Reinforcement Learning (arXiv)](https://arxiv.org/abs/2303.11366) — re-cited from Lecture 1
- [Sleep-Time Compute: Beyond Inference Scaling at Test-Time (arXiv)](https://arxiv.org/abs/2504.13171) — the offline reasoning/consolidation method
- [A-MEM: Agentic Memory for LLM Agents (arXiv)](https://arxiv.org/abs/2502.12110) — the dedicated memory-management-agent system
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory (arXiv)](https://arxiv.org/abs/2504.19413) — the add/update/delete/no-op knowledge-graph memory system
- [Zep: A Temporal Knowledge Graph Architecture for Agent Memory (arXiv)](https://arxiv.org/abs/2501.13956) — the episodes/entities/communities knowledge-graph system
- [LoCoMo: Evaluating Long-Term Conversational Memory of LLM Agents (arXiv)](https://arxiv.org/abs/2402.17753) — the simulated multi-day conversation benchmark
- [PersonaMem (arXiv)](https://arxiv.org/abs/2504.14225) — the evolving-persona, multiple-choice personalization benchmark
- [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory (arXiv)](https://arxiv.org/abs/2410.10813) — briefly mentioned web-agent-trajectory memory benchmark
- [PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action (arXiv)](https://arxiv.org/abs/2409.00138) — the weekly-report privacy-leakage example
- [CS329Z Lecture 7 — YouTube](https://www.youtube.com/watch?v=qh5tP6PBZ6U) — the lecture video itself
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)

## Lecture 8 — Multi-Agent Systems: When More Agents Help or Hurt
- [Towards a Science of Scaling Agent Systems (arXiv)](https://arxiv.org/abs/2512.08296) — Google Research's controlled comparison of the four orchestration architectures
- [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation (arXiv)](https://arxiv.org/abs/2308.08155) — the conversable-agents/group-chat communication patterns
- [MetaGPT: Meta Programming for Multi-Agent Collaborative Framework (arXiv)](https://arxiv.org/abs/2308.00352) — the role-based message-board system
- [DyLAN: Dynamic LLM-Agent Network (arXiv)](https://arxiv.org/abs/2310.02170) — the dynamic team-selection algorithm
- [Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks (arXiv)](https://arxiv.org/abs/2411.04468) — the task-ledger/progress-ledger orchestrator
- [G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems (arXiv)](https://arxiv.org/abs/2506.07398) — the three-tier knowledge-graph shared memory
- [Why Do Multi-Agent LLM Systems Fail? (arXiv)](https://arxiv.org/abs/2503.13657) — the MAST failure taxonomy
- [CooperBench: Why Coding Agents Cannot be Your Teammates Yet (arXiv)](https://arxiv.org/abs/2601.13295) — the "curse of coordination" benchmark
- [Brief independent investigation of agents' behavior, reasoning and collaboration in the OpenAI / Hugging Face hacking incident (METR)](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/) — the independent investigation of the incident
- [Patterns and problems in multiagent systems (Anthropic)](https://www.anthropic.com/research/multiagent-systems) — the conformity and incompatible-goals experiments
- [Agent2Agent (A2A) Protocol](https://a2a-protocol.org/) — the agent-to-agent communication protocol
- [CS329Z Lecture 8 — YouTube](https://www.youtube.com/watch?v=TlX_ft_PQIM) — the lecture video itself

## Lecture 6 — AI Agent Design Patterns: ReAct, CodeAct & More
- [ReAct: Synergizing Reasoning and Acting in Language Models (arXiv)](https://arxiv.org/abs/2210.03629) — the ReAct loop, Apple Remote example, and 540B-parameter scaling finding, re-cited from Lecture 1
- [Building Effective AI Agents (Anthropic)](https://www.anthropic.com/engineering/building-effective-agents) — source of the five-workflow-pattern taxonomy
- [Reflexion: Language Agents with Verbal Reinforcement Learning (arXiv)](https://arxiv.org/abs/2303.11366) — the self-reflection architecture, re-cited from Lecture 1
- [Large Language Models Cannot Self-Correct Reasoning Yet (arXiv)](https://arxiv.org/abs/2310.01798) — the GSM8K/CommonsenseQA self-correction-makes-models-worse finding
- [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing (arXiv)](https://arxiv.org/abs/2305.11738) — the tools-vs-no-tools verifier comparison
- [Executable Code Actions Elicit Better LLM Agents, CodeAct (arXiv)](https://arxiv.org/abs/2402.01030) — the code-as-actions paper and smartphone cost-comparison example
- [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models (arXiv)](https://arxiv.org/abs/2305.18323) — the plan-then-execute horchata/cognac-house example
- [An LLM Compiler for Parallel Function Calling (arXiv)](https://arxiv.org/abs/2312.04511) — the DAG-based parallel plan-execution system
- [Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models, STORM (arXiv)](https://arxiv.org/abs/2402.14207) — the perspective-survey Wikipedia-generation case study
- [Archon: An Architecture Search Framework for Inference-Time Techniques (arXiv)](https://arxiv.org/abs/2409.15254) — the automated workflow-architecture search framework
- [MemGPT: Towards LLMs as Operating Systems (arXiv)](https://arxiv.org/abs/2310.08560) — the James/birthday memory-offloading example, re-cited from Lecture 7
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents (arXiv)](https://arxiv.org/abs/2407.16741) — the persistent event-log/event-stream design
- [Context Engineering (LangChain Blog)](https://blog.langchain.com/context-engineering-for-agents/) — the write/select/compress/isolate context taxonomy
- [CS329Z Lecture 6 — YouTube](https://www.youtube.com/watch?v=JC_pLC5EX_w) — the lecture video itself

## Lecture 11 — Better Data for AI Agents: Data Selection & Quality
- [SWE-smith: Scaling Data for Software Engineering Agents (arXiv)](https://arxiv.org/abs/2504.21798) — assigned reading; the 128-repo/50,000-task specialization example
- [Who Validates the Validators? Aligning LLM-Assisted Evaluation with Human Preferences (arXiv)](https://arxiv.org/abs/2404.12272) — assigned reading, on calibrating LLM-based quality judgments
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv)](https://arxiv.org/abs/2310.06770) — the original 2,294-task benchmark discussed at 15:15
- [LIMA: Less Is More for Alignment (arXiv)](https://arxiv.org/abs/2305.11206) — the instruction-tuning "less is more" result discussed at ~1:06:45
- [WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning (arXiv)](https://arxiv.org/abs/2411.02337) — the self-evolving curriculum/WebArena result discussed at 39:17–42:02
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale (arXiv)](https://arxiv.org/abs/2503.14476) — the difficulty re-filtering/problem-statement-rewriting approach discussed at ~34:08
- [CS329Z Lecture 11 — YouTube](https://www.youtube.com/watch?v=y2cwbmOy12U) — the lecture video itself

## Guest Lecture — Terminal-Bench: Evaluating AI Agents
- [Demystifying evals for AI agents (Anthropic)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — the blog post behind Harbor's task/trial/verifier/trajectory vocabulary
- [Terminal-Bench results and full trial data](https://www.tbench.ai/) — the public leaderboard and per-trial trajectory browser
- [Terminal-Bench (GitHub)](https://github.com/laude-institute/terminal-bench) — the open-source benchmark repository
- [Harbor (GitHub)](https://github.com/laude-institute/harbor) — the open-source evaluation/RL-environment framework
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)
- [Terminal-Bench: Evaluating AI Agents — YouTube](https://www.youtube.com/watch?v=7GW-9ug2nvw) — the guest lecture video itself

## Lecture 12 — How to Evaluate AI Agents: Benchmark Design
- [Establishing Best Practices for Building Rigorous Agentic Benchmarks (arXiv)](https://arxiv.org/abs/2507.02825) — Zhu et al., this lecture's assigned reading
- [MMLU: Measuring Massive Multitask Language Understanding (arXiv)](https://arxiv.org/abs/2009.03300) — the exam-benchmark umbrella discussed at ~11:09
- [GPQA: A Graduate-Level Google-Proof Q&A Benchmark (arXiv)](https://arxiv.org/abs/2311.12022) — the PhD-level benchmark cited at ~15:47
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv)](https://arxiv.org/abs/2306.05685) — the Chatbot Arena/Elo paper cited at ~18:01
- [AlpacaFarm: A Simulation Framework for Methods that Learn from Human Feedback (arXiv)](https://arxiv.org/abs/2305.14387) — the LLM-auto-annotator rubric system cited at ~17:28
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv)](https://arxiv.org/abs/2310.06770) — discussed throughout the agent-benchmark sections
- [ALFWorld: Aligning Text and Embodied Environments for Interactive Learning (arXiv)](https://arxiv.org/abs/2010.03768) — cited at ~54:06
- [WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents (arXiv)](https://arxiv.org/abs/2207.01206) — cited at ~55:25
- [WebArena: A Realistic Web Environment for Building Autonomous Agents (arXiv)](https://arxiv.org/abs/2307.13854) — cited at ~57:27
- [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv)](https://arxiv.org/abs/2406.12045) — cited at ~59:55
- [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments (arXiv)](https://arxiv.org/abs/2404.07972) — cited at ~1:05:18
- [BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents (arXiv)](https://arxiv.org/abs/2504.12516) — cited at ~1:09:20
- [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering (arXiv)](https://arxiv.org/abs/2410.07095) — cited at ~1:10:33
- [CS329Z Lecture 12 — YouTube](https://www.youtube.com/watch?v=_iVIugwpiUI) — the lecture video itself

## Lecture 10 — What Data Do AI Agents Need?
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv)](https://arxiv.org/abs/2310.06770) — the original benchmark and PR-mining pipeline discussed throughout the mining-the-web and reward-hacking sections
- [SWE-smith: Scaling Data for Software Engineering Agents (arXiv)](https://arxiv.org/abs/2504.21798) — the lecturer's own bug-injection task-synthesis paper, discussed at ~1:06:37
- [Mind2Web: Towards a Generalist Agent for the Web (arXiv)](https://arxiv.org/abs/2306.06070) — the real-website human-demonstration dataset discussed at ~27:46
- [AgentTrek: Agent Trajectory Synthesis via Guiding Replay with Web Tutorials (arXiv)](https://arxiv.org/abs/2412.09605) — the tutorial-replay trajectory synthesis method discussed at ~42:10
- [Synatra: Turning Indirect Knowledge into Direct Demonstrations for Digital Agents (arXiv)](https://arxiv.org/abs/2409.15637) — the observation-free trajectory synthesis method discussed at ~56:46
- [OS-Genesis: Automating GUI Agent Trajectory Construction via Reverse Task Synthesis (arXiv)](https://arxiv.org/abs/2412.19723) — the interaction-first/backwards task synthesis method discussed at ~59:41
- [NNetNav: Unsupervised Learning of Browser Agents Through Environment Interaction (arXiv)](https://arxiv.org/abs/2410.02907) — the persona-based backwards task synthesis discussed at ~1:02:20
- [R2E-Gym: Procedural Environment Generation and Hybrid Verifiers for Scaling Open-Weights SWE Agents (arXiv)](https://arxiv.org/abs/2504.07164) — the commit-based task synthesis discussed at ~1:10:23
- [Shankar, "Data Flywheels for LLM Applications" (2024)](https://hamel.dev/blog/posts/evals-faq/) — the lecture's listed companion reading
- [CS329Z Lecture 10 — YouTube](https://www.youtube.com/watch?v=HbgZFwWj4vY) — the lecture video itself

## Fireside Chat — Andrew Ng on Building AI Agents
- [Andrew Ng on Building AI Agents — YouTube](https://www.youtube.com/watch?v=aDHf1r6ZZRA) — the fireside chat itself
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)
- [DeepLearning.AI](https://www.deeplearning.ai/) — Andrew Ng's organization, referenced throughout re: education and courses
- [LearnVector](https://learnvector.ai/) — the learning-focused AI project Ng references repeatedly as his answer to "chatbots are terrible for learning"

## Lecture 14 — AI Agent Safety, Prompt Injection and Guardrails
- [Shao et al., "PrivacyLens: Evaluating Privacy Norm Awareness of Language Models in Action," NeurIPS Datasets & Benchmarks (2024)](https://arxiv.org/abs/2409.00138) — privacy-norm-knowledge-vs-application gap
- [Zhang & Yang, "Searching for Privacy Risks in LLM Agents via Simulation," arXiv (2025)](https://arxiv.org/abs/2508.10880) — simulation-based privacy-risk discovery, course reading
- [Li, "Agentic LLMs as Powerful Deanonymizers," arXiv (2026)](https://arxiv.org/abs/2503.09895) — agentic privacy risk, course reading
- [Willison, "The Dual LLM Pattern for Building AI Assistants That Can Resist Prompt Injection" (2023)](https://simonwillison.net/2023/Apr/25/dual-llm-pattern/) — the original privileged/quarantined-LLM proposal
- [Debenedetti et al., "Defeating Prompt Injections by Design" (CaMeL, arXiv 2025)](https://arxiv.org/abs/2503.18813) — the CaMeL system walked through in the lecture
- [Debenedetti et al., "AgentDojo: A Dynamic Environment to Evaluate Attacks and Defenses for LLM Agents," arXiv (2024)](https://arxiv.org/abs/2406.13352) — the tool-call injection benchmark and utility/security chart
- [Anthropic, "Agentic Misalignment: How LLMs Could Be Insider Threats" (2025)](https://www.anthropic.com/research/agentic-misalignment) — the blackmail study
- [METR](https://metr.org/) — the organization (with Redwood Research) that investigated the OpenAI/Hugging Face sandbox incident
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)

## Lecture 15 — How Coding Agents Work: SWE-agent & Claude Code
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering (arXiv)](https://arxiv.org/abs/2405.15793) — the harness-design paper at the center of this lecture, NeurIPS 2024
- [OpenHands: An Open Platform for AI Software Developers (arXiv)](https://arxiv.org/abs/2407.16741) — ICLR 2025, the tool-ecosystem harness discussed at ~1:03:07
- [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (arXiv)](https://arxiv.org/abs/2310.06770) — the benchmark discussed throughout sections 7–11
- [Evaluating Large Language Models Trained on Code (HumanEval, arXiv)](https://arxiv.org/abs/2107.03374) — discussed at ~25:24
- [InterCode: Standardizing and Benchmarking Interactive Coding with Execution Feedback (arXiv)](https://arxiv.org/abs/2306.14898) — discussed at ~29:11
- [Agentless: Demystifying LLM-based Software Engineering Agents (arXiv)](https://arxiv.org/abs/2407.01489) — discussed at ~1:05:00
- [mini-SWE-agent (GitHub)](https://github.com/SWE-agent/mini-swe-agent) — discussed at ~1:11:41
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)
- [Stanford CS329Z Lecture 15 — YouTube](https://www.youtube.com/watch?v=kx6314HoVPI) — the lecture video itself

## Lecture 13 — LLM-as-a-Judge: How to Grade AI Agents
- [Demystifying Evals for AI Agents (Anthropic)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Grace et al., this lecture's assigned reading
- [The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason (arXiv)](https://arxiv.org/abs/2506.12286) — the partial-test-suite verification failure discussed at ~9:26
- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment (arXiv)](https://arxiv.org/abs/2303.16634) — the n-gram-overlap replacement discussed at ~32:10
- [GPTScore: Evaluate as You Desire (arXiv)](https://arxiv.org/abs/2302.04166) — the generalized multi-task, multi-aspect judge discussed at ~36:29
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv)](https://arxiv.org/abs/2306.05685) — Zheng et al., the position-bias documentation and confidence-bound analysis discussed at ~53:02
- [Prometheus: Inducing Fine-grained Evaluation Capability in Language Models (arXiv)](https://arxiv.org/abs/2310.08491) — the open-source rubric-conditioned evaluator LM discussed at ~57:03
- [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models (arXiv)](https://arxiv.org/abs/2401.13919) — the random-walk trajectory-as-verification method discussed at ~1:03:19
- [Agent-as-a-Judge: Evaluate Agents with Agents (arXiv)](https://arxiv.org/abs/2410.10934) — Zhuge et al., discussed at ~1:10:13
- [Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators (arXiv)](https://arxiv.org/abs/2404.04475) — Dubois et al., the length-bias correction discussed at ~1:12:14
- [AutoMetrics: Approximate Human Judgements with Automatically Generated Evaluators (arXiv)](https://arxiv.org/abs/2512.17267) — Ryan et al., this lecture's assigned reading, discussed at ~1:13:48
- [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains (arXiv)](https://arxiv.org/abs/2406.12045) — the pass^k-piloting benchmark discussed at ~14:08, re-cited from Lecture 12
- [CS329Z Lecture 13 — YouTube](https://www.youtube.com/watch?v=J61-q-mk9y0) — the lecture video itself

## Lecture 16 — Proactive AI Agents: When Should AI Act on Its Own?
- [Shaikh, Omar, et al. "Creating General User Models from Computer Use." UIST 2025 (arXiv)](https://arxiv.org/abs/2505.10831) — the GUM paper this lecture's "general user model" and GUMBO sections are built on
- [Horvitz, Eric. "Principles of Mixed-Initiative User Interfaces." CHI 1999](https://dl.acm.org/doi/10.1145/302979.303030) — the formal utility/interruption framework the lecture's mixed-initiative equation is adapted from
- [Card, Moran & Newell. "The Keystroke-Level Model for User Performance Time with Interactive Systems." CACM 1980](https://dl.acm.org/doi/10.1145/358886.358895) — the GOMS/Keystroke-Level Model cited for 1980s user-behavior modeling
- [Maes, Pattie. "Agents that Reduce Work and Information Overload." CACM 1994](https://dl.acm.org/doi/10.1145/176789.176792) — the interface-agents paper cited for 1990s "learn by watching" systems
- [OpenClaw (GitHub)](https://github.com/sst/opencode) — the open-source always-on personal-agent architecture discussed in sections 1 and 5
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework (re-cited from Lecture 1)
- [Stanford CS329Z Lecture 16 — YouTube](https://www.youtube.com/watch?v=qGPH0rxoBwE) — the lecture video itself
