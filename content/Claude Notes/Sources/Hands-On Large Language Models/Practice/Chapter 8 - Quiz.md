---
title: "Chapter 8 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 8 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 8 - Quiz - Answers]].

## Medium

**M1.** What problem does dense retrieval solve that pure keyword search cannot?
A. Matching a query to a document that shares no exact keywords but shares meaning
B. Returning results faster than keyword search ever can
C. Storing documents without using any numbers
D. Removing the need for a text archive

**M2.** Where does a reranker sit in a typical two-stage search pipeline?
A. Before the first-stage retriever runs
B. As a step that reorders a shortlist the first-stage retriever already produced
C. Inside the vector database itself
D. Only at training time, never at query time

**M3.** What does RAG add on top of a plain search system?
A. A generative step that answers the question using retrieved documents
B. A faster way to build the vector index
C. A method for removing embeddings entirely
D. A way to train tokenizers from scratch

**M4.** What is "grounded generation"?
A. Generating text with no input at all
B. Prompting an LLM to answer using only the context provided by retrieved documents
C. Training a model exclusively on ungrounded data
D. A synonym for keyword search

**M5.** What does mean average precision (MAP) measure across a test suite?
A. How fast a search system responds
B. The average, across all test queries, of each query's average precision score
C. The total number of documents in the archive
D. Whether a system uses dense or keyword retrieval

## Hard

**H1.** A dense retrieval system trained on Wikipedia and web text gets deployed on a medical archive, with no further training. What outcome does the chapter's own reasoning predict?
A. No change in performance, since embeddings generalize perfectly across domains
B. Weaker performance, since the model never learned medical-domain semantic relationships
C. Better performance, since medical text is simpler than Wikipedia text
D. The system stops working entirely and returns no results

**H2.** Why does chunking a long document into multiple vectors usually outperform compressing it into one averaged vector?
A. Chunking uses less storage overall
B. Each chunk's vector can represent one specific concept, instead of one vector diluting the whole document's content
C. Averaging is mathematically impossible for long documents
D. Chunking removes the need for an embedding model

**H3.** In query rewriting, why does an LLM rewrite a verbose, conversational user message before the retrieval step runs?
A. To make the message longer for the retriever
B. To produce a cleaner, more specific query that retrieval can match against the archive more effectively
C. To translate the message into another language
D. To remove the need for an LLM at the generation step

**H4.** What is the key difference between multi-query RAG and multi-hop RAG?
A. Multi-query RAG runs independent queries in parallel for one question, while multi-hop RAG runs queries in sequence, where a later query depends on an earlier result
B. Multi-hop RAG never uses an LLM
C. Multi-query RAG only works with a single data source
D. There is no real difference between the two

## Very Hard

**V1.** A RAG system's citation precision is high (nearly every citation genuinely supports its claim), but its citation recall is low (many claims have no citation at all). What does this combination most likely indicate about the system?
A. The retrieval step is broken and returns no documents
B. The system cites carefully when it does cite, but generates a substantial number of claims with no retrieved support behind them at all
C. The system never generates any citations
D. The system only answers questions it cannot verify

**V2.** Based on the chapter note's first-principles breakdown, why can a RAG system still generate an unsupported, speculative claim even while correctly grounding its main answer in retrieved evidence?
A. Grounded generation only prevents factual errors, never speculative additions, since the LLM's own generative tendency to extend an answer is not fully constrained by the retrieved context
B. RAG systems cannot generate any text beyond the retrieved documents, by design
C. This only happens when the retrieval step fails completely
D. Speculative claims only occur in keyword search systems, never in RAG

**V3.** Per the 2026 community perspective research on LLM-as-a-judge, what specific problem did a peer review of a RAGTruth-based hallucination detector uncover?
A. LLM judges always agree perfectly with each other
B. Different LLM judges showed low pairwise agreement (a kappa as low as 0.072), and reported hallucination rates differing by up to a factor of nine
C. LLM-as-a-judge was found to be more reliable than human evaluation in every case
D. The detector could not process any RAG outputs at all
