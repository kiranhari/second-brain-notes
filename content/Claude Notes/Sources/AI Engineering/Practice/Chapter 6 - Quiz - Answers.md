---
title: "Chapter 6 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 6 — Quiz — Answers

Quiz: [[Claude Notes/Sources/AI Engineering/Practice/Chapter 6 - Quiz]]

## Medium

**M1. B.** The chapter states directly: "A RAG system has two components: a retriever that retrieves information from external memory sources and a generator that generates a response based on the retrieved information." (A), (C), and (D) describe unrelated architectural components.

**M2. B.** The chapter defines TF-IDF exactly: "an algorithm that combines these two metrics: term frequency (TF) and inverse document frequency (IDF)." (A), (C), and (D) are fabricated distractors.

**M3. B.** The chapter's exact definition: "An agent is anything that can perceive its environment and act upon that environment." (A), (C), and (D) all misrepresent or narrow this definition incorrectly.

**M4. A.** The chapter states: "Actions that allow an agent to perceive the environment are read-only actions, whereas actions that allow an agent to act upon the environment are write actions." (B), (C), and (D) are fabricated and unsupported.

**M5. B.** The chapter explains decoupling prevents "fruitless execution" — "Without oversight, an agent can run those steps for hours, wasting time and money on API calls, before you realize that it's not going anywhere." (A), (C), and (D) are fabricated and unsupported.

**M6. B.** The chapter names these three mechanisms explicitly: "An AI model typically has three main memory mechanisms: Internal knowledge... Short-term memory... Long-term memory." (A), (C), and (D) are fabricated distractors describing unrelated systems.

## Hard

**H1. B.** The chapter explains SPLADE "is grouped together with term-based algorithms" under sparse/dense categorization "even though SPLADE's operations, strengths, and weaknesses are much more similar to those of dense embedding retrieval" — exactly the miscategorization the term-based/embedding-based split avoids. (A), (C), and (D) are false and contradicted by the chapter's actual reasoning.

**H2. B.** The chapter's RRF formula assigns a document a score of `1/(k + rank)` per retriever; since rank 1 yields a larger score than rank 10 (smaller denominator), higher-ranked documents contribute more to the final summed score, matching the chapter's simplified illustration (rank 1 → score 1, rank 2 → score 0.5). (A), (C), and (D) are fabricated and contradict the chapter's explicit formula and worked example.

**H3. B.** The chapter states explicitly: "Context reranking differs from traditional search reranking in that the exact position of items is less critical... as long as a document is included, the impact of its order is less significant compared to search ranking." (A), (C), and (D) are fabricated and contradict this stated distinction.

**H4. B.** The chapter states: "If your model was trained mostly on natural language, it'll likely be better at understanding and generating plans in natural language and less likely to hallucinate" compared to domain-specific function names. (A), (C), and (D) are fabricated or contradicted — the chapter explicitly notes natural-language plans still require a separate translator step.

**H5. A.** The chapter explains that embeddings must be generated "using the same embedding model used during indexing" so that query and stored-data embeddings are comparable — different embedding models produce vectors in different, non-comparable vector spaces, making cross-model similarity comparison meaningless. (B), (C), and (D) are fabricated and unsupported by the chapter's actual explanation.

## Very Hard

**V1. B.** This combines the chapter's compounding-accuracy math (small per-step error rates compound severely across many steps) with its explicit statement that "while reflection isn't strictly necessary for an agent to operate, it's necessary for an agent to succeed," and its emphasis that reflection helps "identify and correct mistakes" before they propagate — without reflection, an early tool-call failure in a 20-step plan has no mechanism to be caught and corrected, letting it silently corrupt all downstream steps. (A), (C), and (D) are fabricated, overconfident, or directly contradicted by the chapter's own risk framing.

**V2. B.** The chapter states plainly that "in today's RAG systems, these two components are often trained separately, and many teams build their RAG systems using off-the-shelf retrievers and models. However, finetuning the whole RAG system end-to-end can improve its performance significantly" — exactly this nuanced tradeoff, not an absolute ranking of one approach over the other. (A), (C), and (D) are fabricated absolutist claims the chapter does not make.

**V3. B.** The chapter states directly: "there's nothing to prevent an FM agent from incorporating RL algorithms to improve its performance. I suspect that in the long run, FM agents and RL agents will merge." (A), (C), and (D) are fabricated and contradicted — the chapter treats both FM and RL agents as sharing environment/action-based characterization, with RL not becoming obsolete.
