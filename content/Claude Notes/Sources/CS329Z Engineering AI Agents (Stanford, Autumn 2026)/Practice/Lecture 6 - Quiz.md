---
title: "Lecture 6 - Quiz"
tags: [practice, quiz, cs329z, lecture6]
---

# Lecture 6 — Quiz

No answers here — see [[Lecture 6 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the key difference between the "routing" and "parallelization" (sectioning) workflow patterns?
A. Routing always uses a larger model than parallelization
B. In routing, an LLM decides which single downstream path to take; in sectioning, the control flow itself always branches into multiple predetermined parallel paths
C. Parallelization can only be used for math problems
D. Routing requires no LLM calls at all, while parallelization requires at least two

**M2.** What is the defining mechanism of the orchestrator-workers pattern, as distinguished from parallelization?
A. The orchestrator always uses exactly two workers, never more or fewer
B. An LLM dynamically decides how many subtasks/workers are needed, rather than the number being fixed in the program
C. Orchestrator-workers never involves an LLM in the dispatching step
D. Workers in this pattern cannot report results back to the orchestrator

**M3.** In the ReAct pattern, what is the key insight described in the lecture?
A. Taking more actions always beats taking fewer actions, regardless of reasoning
B. Adding reasoning before taking actions, combining chain-of-thought with tool use
C. ReAct eliminates the need for any tool calls entirely
D. ReAct only works on math benchmarks, not question-answering tasks

**M4.** What does the CodeAct paper argue is a better form factor for agent actions than JSON or text tool calls?
A. Natural-language-only instructions with no structure
B. Code — writing a program that calls tools as functions, with native loops and logic
C. A fixed-size binary protocol
D. Voice commands

**M5.** What is the core function of a "persistent event log," as demonstrated via OpenHands in the lecture?
A. It deletes old actions permanently once they are rendered to the LLM
B. It is an append-only log of all actions/observations, from which the LLM's input context is rebuilt fresh on every call
C. It only stores the final answer, discarding all intermediate steps
D. It replaces the need for any tool calls

## Hard

**H1.** The lecture's STORM case study generates perspectives (e.g., seismologist, geologist, politician) before researching an article. Why is this step specifically labeled "orchestrator-workers" rather than "parallelization," according to the lecture?
A. Because the perspectives are never actually used after being generated
B. Because the LLM itself decides how many perspectives to generate, rather than a fixed number being hardcoded in the program
C. Because orchestrator-workers requires internet access and parallelization does not
D. Because STORM uses no LLM calls at all in this step

**H2.** According to the lecture, what did the original ReAct paper find about scaling model size to 540B parameters using in-context (non-fine-tuned) ReAct prompting?
A. ReAct-style prompting became strictly better than all baselines at every scale tested
B. ReAct-style prompting performed worse than relying on the model's parametric knowledge at that scale, though fine-tuning on reasoning-and-acting trajectories later made the model much better at the task
C. The paper found no effect of model scale on ReAct at all
D. The paper only tested models under 1B parameters

**H3.** The lecture cites a paper showing that self-correction prompting (no external feedback) made capable models worse on GSM8K and CommonsenseQA. How does the lecture reconcile this with Reflexion's own positive results?
A. Reflexion's positive results only held for models smaller than those in the self-correction study
B. Reflexion's positive results specifically relied on external environment feedback (e.g., running unit tests), unlike the self-correction study's pure self-judgment setup
C. There is no reconciliation — the lecture presents them as a flat contradiction with no explanation
D. Reflexion does not actually use any feedback mechanism, so the comparison is irrelevant

**H4.** What is the distinction the lecture draws between compaction and observation masking as context-management strategies?
A. Compaction deletes everything; observation masking keeps everything forever
B. Compaction uses an LLM to summarize older context into a condensed form; observation masking programmatically truncates/removes old tool observations without an LLM call
C. Observation masking can only be used with LangGraph, while compaction only works with DSPy
D. They are identical techniques with different names

**H5.** Per the lecture's Q&A, what is the stated difference between a "skill" and a "tool" in agent context management?
A. Tools and skills are the same thing, just named differently by different vendors
B. Tools take action on the environment; skills add instructional content into the agent's context (working memory) when needed, after which the agent still has to call tools to act
C. Skills can only be used by sub-agents, never by the main agent
D. Tools are always more expensive to call than skills

## Very Hard

**V1.** A team adds a self-reflection step to an agent powered by a strong, modern reasoning model, expecting a performance boost, but observes no improvement (or a slight regression). Based on the lecture's discussion of reasoning models and self-correction, what is the most likely explanation?
A. Reasoning models are incapable of running any reflection step at all
B. Modern reasoning models already perform self-correction within their own internal reasoning trace, making an additional explicit reflection step potentially redundant or counterproductive
C. The team must have implemented the reflection step incorrectly — reflection always helps regardless of the base model
D. This only happens with models trained before 2022

**V2.** The lecture notes that ReWOO/LLMCompiler's plan-then-execute pattern has, in a sense, "been superseded by code generation." Based on the lecture's own reasoning, why does code generation subsume the plan-then-execute idea rather than the other way around?
A. Plan-then-execute graphs can express strictly more control-flow patterns than any programming language
B. Code already natively expresses the same "pre-specify dependent steps, store outputs to variables" idea plan-then-execute formalizes, with more general and flexible expressiveness (loops, conditionals, arbitrary logic) than a fixed dependency-graph format
C. Code generation and plan-then-execute solve completely unrelated problems with no overlap
D. ReWOO was discontinued by its original authors, which is why it was "superseded"

**V3.** A student in the lecture asks how skill names become known to the agent without loading full skill contents into context every time. Based on the lecture's answer, which statement is most accurate?
A. The full contents of every skill file are always loaded into context at the start of every conversation
B. Skill names (not full contents) are listed somewhere accessible (e.g., the system prompt), and full skill content loads into context only when the specific skill is actually invoked — and because this list lives in the system prompt, it survives compaction
C. Skills cannot be referenced until the agent has already called every tool at least once
D. Skill names are randomly generated at runtime and cannot be predicted in advance

**V4.** Based on the lecture's closing Q&A about Pi, which statement best captures Ryan's stated reasoning for why a minimal, unsafeguarded harness like Pi can still perform well?
A. Pi performs well specifically because it has more safety checks than other harnesses, not fewer
B. Underlying model capability has increased enough that heavy scaffolding has become less necessary — building the simple thing and adding targeted extensions is itself a good design choice, even though this comes with real safety trade-offs depending on the application
C. Pi's minimalism has no bearing on its performance; it performs identically to heavily scaffolded harnesses in all cases with no trade-offs
D. Pi is only usable with the single weakest model tested, never with frontier models

**V5.** According to the lecture's explicit closing note on context management (~1:09:22), what is the correct way to think about the five patterns (event log, memory offloading, compaction, observation masking, context isolation) in a real production system?
A. Exactly one pattern must be chosen and the others strictly avoided, since they are mutually exclusive
B. They are compatible and typically combined — e.g., an event log underlies the system while observations are also truncated and some facts are also offloaded to memory
C. Only toy/research systems use more than one pattern; production systems always use exactly one
D. The five patterns must always be applied in a single fixed order, with no system-specific variation
