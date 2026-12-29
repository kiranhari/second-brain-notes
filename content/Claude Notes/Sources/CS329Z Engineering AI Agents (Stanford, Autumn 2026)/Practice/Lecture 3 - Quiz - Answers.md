---
title: "Lecture 3 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture3]
---

# Lecture 3 — Quiz — Answers

See the questions in [[Lecture 3 - Quiz]].

## Medium

**M1. B** — Find relevant information just in time, rather than relying on the model to memorize everything.
- A is wrong: the lecture explicitly frames RAG as the *opposite* of relying on memorization in weights.
- C is wrong: the lecture never claims "always use the largest embedding model" — it repeatedly stresses tradeoffs (cost, latency, precompute feasibility).
- D is wrong: RAG augments a generator with retrieval, it does not eliminate the generator.

**M2. B** — It extracts the final answer from the small set of documents the retriever already narrowed down.
- A describes the retriever's job, not the reader's.
- C is wrong: the reader doesn't train the retriever; they're separate components (in RAG proper they're jointly trained, but that's a different claim than "the reader trains the retriever").
- D describes an indexing/storage detail, not the reader's function.

**M3. B** — It can cut across context boundaries, losing shared information between adjacent segments.
- A is wrong: fixed-size chunking is described as the cheapest, simplest option, not expensive.
- C is wrong: chunking applies broadly, not only to images.
- D is wrong: fixed-size chunking by token count requires no neural network at all — that's part of its appeal.

**M4. C** — It rewards terms that are relatively rare across the corpus and penalizes extremely common ones.
- A is wrong: the lecture states the opposite — terms in more than half of documents get a *negative* IDF value.
- B is wrong: BM25 doesn't penalize rare terms; rare terms get a *positive* IDF score (they're the most discriminating).
- D is wrong: IDF directly scales the final BM25 score; it's not inert.

**M5. B** — To merge multiple retrievers' rank positions into one combined ranking, without needing to compare raw scores directly.
- A is wrong: RRF is a fusion technique applied after retrieval, not a joint training method.
- C is wrong: RRF fuses rankings, it doesn't convert index types.
- D is wrong: RRF's entire point is combining multiple retrievers' outputs, not discarding all but one.

## Hard

**H1. B** — The chunk lacks identifying context needed to match specific queries; the fix is to prepend LLM-generated situating context to the chunk before indexing.
- A is wrong: the problem isn't chunk length, it's missing identifying information (company, quarter) regardless of size.
- C is wrong: translation is unrelated to the lecture's described problem or fix.
- D is wrong: the fix described is adding context to the text, not retraining the embedding model.

**H2. B** — It embeds the whole document first, then chunks it afterward; the benefit is largest for small chunk sizes.
- A describes the reverse order (naive chunking), which is exactly what late chunking changes.
- C invents a mechanism (embedding twice and averaging) not described in the lecture.
- D is wrong: late chunking still produces normal-sized chunks; it doesn't reduce to single-word embedding, and the stated benefit pattern is the opposite (largest for small chunks, not long documents).

**H3. B** — The LLM needs to be somewhat capable but does not need to be state of the art; this is a Pareto tradeoff between retrieval quality and LLM cost/speed.
- A overstates the requirement; the lecture explicitly says state-of-the-art is not required.
- C is wrong: the lecture frames this as a real tradeoff with a quality dimension, not a non-factor.
- D overstates the opposite direction; the lecture does not claim smaller models always outperform larger ones, only that a smaller capable model is an acceptable, common practical choice.

**H4. B** — The top layer has far fewer vectors, so a coarse, fast initial search there can quickly navigate toward the right region before descending to denser layers for finer-grained search.
- A is a fabricated distinction; layer 0 holds the full document index, not a reserved query-only layer.
- C is unrelated to how search is performed at query time; it conflates construction with search traversal.
- D overstates this; higher layers narrow the search region, they don't guarantee containing "the" single correct answer directly.

## Very Hard

**V1. B** — A compound error — an early retrieval mistake propagates uncorrected through the pipeline, implying that debugging must start by checking retrieval quality first, not just the final generated text.
- A misapplies "lost in the middle," which concerns attention over long contexts, not a wrong single retrieved passage.
- C assumes malicious intent without basis; a wrong match from ordinary retrieval error doesn't imply an attack.
- D misapplies Hit@k, which is an evaluation metric, not a fix or an implication for the generator's architecture.

**V2. C** — The bi-encoder and ColBERT (whose passage-side representations are precomputable offline) are deployable directly over the full corpus; the cross-encoder's joint computation cannot be precomputed and is impractical to run against every one of 10 million passages per query.
- A is wrong: the lecture is explicit that architecture directly determines precompute feasibility — this is the central point of the bi-/cross-encoder comparison.
- B inverts the tradeoff: accuracy and deployability at scale are different axes; the cross-encoder's accuracy doesn't make it deployable over millions of passages per query.
- D overstates ColBERT's limitation; it still precomputes passage-side token vectors offline, making corpus-scale deployment feasible, unlike the cross-encoder.

**V3. B** — This is expected — Yang explicitly stated that compound errors remain "still a concern" even with self-reflection/critique components, since the critique step is itself performed by a model that can also be wrong.
- A overstates Self-RAG's guarantee; nothing in the lecture claims zero failure.
- C narrows the cause incorrectly; the lecture's point is that the critique mechanism itself can fail, independent of index corruption.
- D is an unsupported leap; an occasional unsupported answer doesn't imply the reflection-token training never happened.
