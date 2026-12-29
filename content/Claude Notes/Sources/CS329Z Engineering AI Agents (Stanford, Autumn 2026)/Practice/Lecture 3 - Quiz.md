---
title: "Lecture 3 - Quiz"
tags: [practice, quiz, cs329z, lecture3]
---

# Lecture 3 — Quiz

No answers here — see [[Lecture 3 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what is the core design principle behind RAG?
A. Make the model memorize as much of the world as possible during pretraining
B. Find relevant information just in time, rather than relying on the model to memorize everything
C. Always use the largest available embedding model for every query
D. Replace the generator entirely with a search engine

**M2.** In the classic retriever-reader framework described in the lecture, what role does the reader play?
A. It ranks millions of documents down to a handful of candidates
B. It extracts the final answer from the small set of documents the retriever already narrowed down
C. It trains the retriever's embeddings from scratch
D. It stores the document index offline

**M3.** What is the main weakness of fixed-size chunking without overlap, as described in the lecture?
A. It is too computationally expensive to ever use in practice
B. It can cut across context boundaries, losing shared information between adjacent segments
C. It only works for image data, not text
D. It requires a trained neural network to perform

**M4.** What does BM25's IDF term do, according to the lecture's explanation?
A. It gives a positive score to terms occurring in more than half of all documents
B. It penalizes terms that occur very rarely across the corpus
C. It rewards terms that are relatively rare across the corpus and penalizes extremely common ones
D. It has no effect on the final score, only term frequency matters

**M5.** What is the purpose of Reciprocal Rank Fusion (RRF), as described in the lecture?
A. To retrain BM25 and dense retrievers jointly end-to-end
B. To merge multiple retrievers' rank positions into one combined ranking, without needing to compare raw scores directly
C. To convert a sparse index into a dense index
D. To discard all but the single best retriever automatically

## Hard

**H1.** A chunk from a financial report reads only "the company's revenue grew by three percent over the previous quarter," with no company name, quarter, or year present in the text. Based on the lecture's description of contextual retrieval, what problem does this illustrate, and what is the proposed fix?
A. The chunk is too long; the fix is to make chunks even smaller
B. The chunk lacks identifying context needed to match specific queries; the fix is to prepend LLM-generated situating context to the chunk before indexing
C. The chunk should be translated into a different language before indexing
D. The chunk's embedding model is too old; the fix is to retrain the embedding model

**H2.** Late chunking, according to the lecture, changes the order of two pipeline steps. What is the change, and when does it provide the largest benefit?
A. It chunks the document first, then embeds each chunk; the benefit is largest for very large chunks
B. It embeds the whole document first, then chunks it afterward; the benefit is largest for small chunk sizes
C. It embeds each chunk twice and averages the result; the benefit is constant regardless of chunk size
D. It removes chunking entirely and embeds only single words; the benefit is largest for long documents

**H3.** A student asks whether a cheap, non-state-of-the-art LLM can be used to generate the entity/relationship summaries in a GraphRAG pipeline. What does the lecture say about this tradeoff?
A. Only frontier, state-of-the-art models can be used, or the entire graph becomes useless
B. The LLM needs to be somewhat capable but does not need to be state of the art; this is a Pareto tradeoff between retrieval quality and LLM cost/speed
C. The choice of LLM has no measurable effect on retrieval quality at all
D. Smaller models always outperform larger models for this specific task

**H4.** In HNSW, why does search start at the top layer of the hierarchy rather than at layer 0?
A. Layer 0 is reserved only for query vectors, never document vectors
B. The top layer has far fewer vectors, so a coarse, fast initial search there can quickly navigate toward the right region before descending to denser layers for finer-grained search
C. Starting at layer 0 would require retraining the entire index
D. The top layer always contains the single correct answer, making lower layers unnecessary

## Very Hard

**V1.** A production RAG system's retrieval step incorrectly matches a plausible-but-wrong passage to a user's question. The generator then produces a fluent, confident, but factually wrong answer based on that passage, and no downstream component flags the error. Which specific RAG failure mode from the lecture does this illustrate, and what is the key implication for debugging such a system?
A. Lost in the middle — the implication is that the answer was simply too long to process
B. A compound error — an early retrieval mistake propagates uncorrected through the pipeline, implying that debugging must start by checking retrieval quality first, not just the final generated text
C. Prompt injection — the implication is that a malicious actor must have planted the wrong passage
D. Hit@k failure — the implication is that the generator's architecture must be replaced

**V2.** Consider a bi-encoder (DPR-style), a cross-encoder, and ColBERT applied to the same retrieval task over a corpus of 10 million passages. Based on the lecture's discussion of precompute and latency tradeoffs, which statement most accurately ranks their practical deployability for searching the full 10 million passages directly (not just reranking a small candidate set)?
A. All three are equally deployable, since model architecture does not affect precompute feasibility
B. The cross-encoder is the most deployable because full attention produces the most accurate ranking
C. The bi-encoder and ColBERT (whose passage-side representations are precomputable offline) are deployable directly over the full corpus; the cross-encoder's joint computation cannot be precomputed and is impractical to run against every one of 10 million passages per query
D. ColBERT cannot be used at this scale under any circumstances because it requires one vector per token

**V3.** A team builds a Self-RAG-style system and observes that it still occasionally produces unsupported answers, even though the model was trained to critique its own retrieved evidence. Based on Yang's explicit response to a student's question about compound errors in agentic RAG, which statement best characterizes this outcome?
A. This is impossible — Self-RAG's critique mechanism guarantees zero unsupported answers by design
B. This is expected — Yang explicitly stated that compound errors remain "still a concern" even with self-reflection/critique components, since the critique step is itself performed by a model that can also be wrong
C. This only happens if the retrieval index is corrupted, which is unrelated to the critique mechanism
D. This indicates the model was never actually trained with reflection tokens at all
