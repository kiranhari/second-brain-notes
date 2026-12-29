---
title: "Lecture 7 - Quiz"
tags: [practice, quiz, cs329z, lecture7]
---

# Lecture 7 — Quiz

No answers here — see [[Lecture 7 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is "working memory," specifically?
A. A separate vector database the agent queries on demand
B. Essentially the context window itself — what the agent currently sees and reasons/acts over
C. A fine-tuned module trained to hold recent facts
D. The same thing as long-term memory, just renamed

**M2.** Which memory type does the lecture associate with raw, verbatim logs of past behaviors and trajectories?
A. Semantic memory
B. Procedural memory
C. Episodic memory
D. Working memory

**M3.** In MemGPT, what happens to a message once it is evicted from the FIFO conversation queue?
A. It is permanently deleted
B. It moves to recall storage, searchable by exact string match
C. It is immediately summarized and discarded
D. It moves to working context, where it can be edited

**M4.** What does the lecture say about the relationship between RAG and memory?
A. RAG and memory are competing, mutually exclusive approaches
B. RAG is irrelevant to agent memory
C. RAG is often the underlying retrieval mechanism that memory systems use
D. Memory always replaces the need for RAG

**M5.** Which storage substrate does the lecture describe as having built-in hierarchy "for free," navigable with ordinary bash commands like `ls` and `grep`?
A. Vector database
B. Knowledge graph
C. SQLite
D. File system

## Hard

**H1.** Voyager's skill library avoids exact duplicate skill names, but Ryan notes a remaining issue in Q&A. What is it?
A. Skills can still be semantically near-duplicate under different names, since only exact-name duplicates are blocked
B. The skill library has no size limit and will eventually crash the game
C. Skills cannot be embedded, so retrieval is always a linear scan
D. Skills are deleted automatically after one use

**H2.** In LoCoMo, what did the researchers find when they increased the number of retrieved observations (improving recall)?
A. Accuracy always improved proportionally with recall
B. Accuracy sometimes decreased, because the model struggled to use the larger retrieved context effectively
C. Recall and accuracy are unrelated metrics in this benchmark
D. The benchmark does not measure recall at all

**H3.** A student asks what happens when parametric memory and context memory conflict. What is Ryan's stated general rule, including its stated exception?
A. Parametric memory always wins; context memory is advisory only
B. Context generally overrides parametric memory, unless something is very deeply fine-tuned into the model
C. The two never conflict because they store disjoint information
D. Whichever was added most recently always wins, regardless of depth of fine-tuning

**H4.** According to the lecture, what is the key difference between MemGPT and MemoryOS in how memory gets promoted between tiers?
A. MemGPT uses three tiers and MemoryOS uses two
B. MemGPT has no tiering at all; MemoryOS invented the concept
C. In MemGPT, the LLM itself decides via its own tool calls; in MemoryOS, a separate background system analyzes usage patterns to decide
D. MemoryOS only works with knowledge graphs, while MemGPT only works with files

## Very Hard

**V1.** MemoryArena found that dedicated memory-agent systems scored *worst* among long-context, memory-agent, and RAG categories on its open-ended group-travel-planning task. Combine this with the lecture's explicit caution about attributing causes — what is the most defensible interpretation?
A. Memory systems are conclusively worse than long context and should never be used
B. The result cannot be fully attributed to memory design alone, since other things can fail in the task, but it signals real, substantial headroom still left in memory system design
C. The benchmark is invalid because memory agents scored worst
D. RAG systems are proven superior to all memory architectures in every setting

**V2.** A commenter on this lecture's video argues the opposite of Ryan's parametric-vs-context override rule — that parametric memory often silently overrides context in practice. Using the first-principles distinction between an empirical rule of thumb and a proven architectural property, how should this disagreement change how you treat Ryan's rule?
A. It shouldn't change anything; Ryan is the instructor and is therefore correct by default
B. It confirms the rule is false and should be discarded entirely
C. It should be treated as a live, unresolved empirical question — the rule is a current working heuristic Ryan himself hedges, not a settled guarantee, so safety-relevant systems should verify the override behavior directly rather than assume it
D. It is irrelevant because YouTube comments are never a valid source of information

**V3.** The lecture gives three closing open problems: what to forget, trust/privacy, and over-personalization. The "small wins" example (civic question answered with a therapy-context non-sequitur) is used to illustrate which specific failure, distinct from a pure retrieval failure?
A. The agent failed to retrieve any memory about the user at all
B. The agent retrieved a true, correctly-stored memory, but used it inappropriately — demonstrating that successful retrieval does not guarantee relevant or appropriate use
C. The agent fabricated a false memory about the user
D. The agent's memory was poisoned by an external attacker
