---
title: "Chapter 6 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 6 — Quiz

Back to [[Chapter 6 - RAG and Agents]]. Answers: [[Claude Notes/Sources/AI Engineering/Practice/Chapter 6 - Quiz - Answers]]

## Medium

**M1.** What are the two main components of a RAG system?
A. A tokenizer and a detokenizer
B. A retriever and a generator
C. A planner and an executor
D. An encoder and a decoder only

**M2.** What does TF-IDF combine?
A. Token frequency and inference duration
B. Term frequency and inverse document frequency
C. Total frames and image density factor
D. Training fraction and inference delay factor

**M3.** What is an agent, per the chapter's definition?
A. Any model that generates text
B. Anything that can perceive its environment and act upon that environment
C. A model that has been finetuned
D. A retrieval system with no generative component

**M4.** What is the difference between a read action and a write action for an agent's tools?
A. Read actions perceive the environment; write actions change it
B. Read actions are always faster than write actions
C. Write actions can only be performed by humans, never agents
D. There is no meaningful difference

**M5.** Why does the chapter recommend decoupling planning from execution?
A. To make agents slower on purpose
B. To validate a plan before spending time and money executing it, avoiding fruitless or runaway execution
C. Because planning and execution must always use the same model
D. Decoupling is only relevant for image generation agents

**M6.** What are the three memory mechanisms described in the chapter?
A. Cache, RAM, and disk
B. Internal knowledge, short-term memory, and long-term memory
C. Input memory, output memory, and hidden memory
D. Fast memory, slow memory, and medium memory

## Hard

**H1.** Why does the chapter prefer the term-based vs. embedding-based categorization over the more common sparse vs. dense categorization of retrieval algorithms?
A. Sparse vs. dense is a more accurate categorization in all cases
B. The sparse/dense split miscategorizes algorithms like SPLADE, which are technically sparse but behave much more like embedding-based (dense) retrieval
C. Term-based retrieval doesn't actually exist
D. Embedding-based retrieval is always sparse

**H2.** Per the chapter's reciprocal rank fusion (RRF) formula, why does a document ranked first by one retriever contribute more to its final score than a document ranked tenth by that same retriever?
A. RRF ignores rank entirely and only uses raw similarity scores
B. RRF's score formula (1/(k + rank)) decreases as rank number increases, so higher-ranked (lower rank number) documents get a higher score contribution
C. RRF only considers the single best retriever, ignoring all others
D. RRF scores are assigned randomly regardless of rank

**H3.** Why does the chapter argue that context reranking is less sensitive to exact document order than search reranking?
A. Context reranking never considers document order at all
B. As long as a relevant document is included in the context, the model can still use it, whereas in search, the exact displayed rank position (1st vs. 5th) is what the user directly sees and cares about
C. Search reranking is always irrelevant to user experience
D. Context reranking and search reranking are mathematically identical processes

**H4.** Using the chapter's discussion of planning granularity, why might generating plans in natural language (rather than exact function names) reduce hallucination risk?
A. Natural language plans are always shorter than function-name plans
B. Most models are trained predominantly on natural language, so they are likely more robust at generating and understanding it than domain-specific function names, reducing the chance of inventing invalid function calls
C. Natural language plans do not require any translation step
D. Function names are always easier for models to generate correctly than natural language

**H5.** Per the chapter's discussion of multimodal RAG with CLIP, why must the query and the stored data be embedded using the "same" embedding model?
A. Because different embedding models produce vectors in incompatible, non-comparable vector spaces, so similarity comparisons only make sense within one shared embedding space
B. Because CLIP is the only embedding model that exists
C. Because using different models would make indexing faster
D. Because vector databases cannot store embeddings from more than one source

## Very Hard

**V1.** Combining the chapter's compound-mistakes argument with its tool-use failure taxonomy, why would an agent with 20 sequential steps and a 2% chance of an invalid-tool-call per step be especially risky to deploy without reflection and error correction?
A. Reflection and error correction are irrelevant to tool-call failures
B. Even a small per-step tool-call failure rate compounds significantly across many sequential steps, and without reflection to catch and correct errors mid-task, a single early failure can propagate undetected through all subsequent steps, consistent with the chapter's emphasis that reflection is necessary for an agent to succeed, not just operate
C. A 2% failure rate guarantees the agent will succeed regardless of step count
D. Tool-call failures can only occur in the final step of a plan

**V2.** A team builds a RAG system where the retriever is finetuned jointly with the generator, versus a team that uses off-the-shelf retriever and generator components separately. Per the chapter, what is the most defensible tradeoff assessment?
A. Joint finetuning always performs worse and should never be attempted
B. Off-the-shelf separate components are simpler to build and are common practice today, but end-to-end finetuning of the whole RAG system can significantly improve performance, representing a real but more resource-intensive option
C. There is no performance difference between the two approaches under any circumstances
D. Off-the-shelf components cannot be combined with any retrieval optimization techniques

**V3.** Using the chapter's distinction between FM planners and RL planners, why does the chapter predict these two paradigms may eventually converge rather than remain separate?
A. Because RL algorithms are becoming obsolete and will be fully replaced by FM planners
B. Because nothing architecturally prevents an FM agent from incorporating RL algorithms to improve its planning performance, suggesting a hybrid approach is plausible rather than the two remaining mutually exclusive
C. Because FM agents cannot use tools, only RL agents can
D. Because RL planners do not require an environment or actions, unlike FM planners
