---
title: "Chapter 2 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 2 — Quiz — Answers

Quiz: [[Chapter 2 - Quiz]]

## Medium

**M1. B.** The chapter describes Common Crawl as a sporadically crawled, low-quality web dataset (clickbait, misinformation, propaganda) that nonetheless underpins most foundation models' training data. (A) is the opposite of the chapter's description. (C) confuses it with MMLU or similar benchmarks. (D) is unrelated.

**M2. B.** Attention lets every decoding step draw on all input tokens' key/value vectors, not just a single compressed final hidden state — this is explicitly contrasted with seq2seq's "book summary" limitation. (A) describes the parallel *input processing* benefit, a separate point from attention itself. (C) and (D) are fabricated and false — transformers still use vocabularies and embeddings.

**M3. B.** The chapter states pre-training "makes a model capable, but not necessarily safe or easy to use," while post-training aligns the model with human preference. (A) reverses the actual relationship. (C) is false — pre-training consumes the vast majority of compute (e.g., 98% for InstructGPT). (D) is false — pre-training uses self-supervised data, not comparison data.

**M4. B.** The chapter explicitly states higher temperature "reduces the probabilities of common tokens, and as a result, increases the probabilities of rarer tokens," enabling more creative outputs. (A) is the opposite — temperature 0 (not high temperature) approximates deterministic behavior. (C) is fabricated. (D) describes temperature 0 / greedy sampling, the opposite of high temperature.

**M5. B.** The chapter defines the reward model as one that "scores the foundation model's outputs" given (prompt, response) pairs, used within RLHF. (A) describes the foundation/SFT model itself, not the reward model. (C) is unrelated. (D) is false — they are trained with different objectives and often different data.

**M6. B.** These are the chapter's two named hypotheses verbatim: self-delusion (Ortega et al.) and mismatched internal knowledge (Gao/Schulman). (A), (C), and (D) are all fabricated distractors not tied to the chapter's actual causal explanations for hallucination.

## Hard

**H1. C — 60 billion.** The chapter states the Chinchilla scaling law's compute-optimal ratio is approximately 20 training tokens per parameter, and gives this exact example: "a 3B-parameter model needs approximately 60B training tokens." (A), (B), and (D) don't match this stated ratio.

**H2. B.** The chapter explains top-p dynamically selects "the smallest set of values whose cumulative probability exceeds" p, adapting to context (a yes/no question needs few candidates; an open-ended question needs many), whereas top-k always considers a fixed count k regardless of context. (A) describes top-k, not top-p. (C) is false — top-p still requires a softmax-like cumulative probability calculation. (D) is unrelated and false.

**H3. B.** The chapter's Mixtral example shows a 46.7B-total-parameter MoE model with only 12.9B parameters active per token, meaning "its cost and speed are the same as a 12.9-billion-parameter model" — demonstrating total parameter count alone can mislead about actual compute requirements. (A) is false and irrelevant to the point being tested. (C) and (D) are fabricated, unsupported claims.

**H4. B.** This is a direct application of the mismatched-internal-knowledge hypothesis: SFT trains the model to mimic labeler responses that may rely on knowledge the model itself doesn't have, effectively "teaching the model to hallucinate," per the chapter's own phrasing. (A) and (C) are not supported outcomes the chapter describes. (D) directly contradicts the chapter's central claim about this hypothesis.

**H5. B.** The chapter explicitly notes "the hardware the model runs the output generation on can also impact the output, as different machines have different ways of executing the same instruction," meaning fixed sampling variables alone don't guarantee 100% consistency. (A) contradicts the chapter, which says fixing these variables is "a good practice" that does help, just not perfectly. (C) and (D) are fabricated and false.

## Very Hard

**V1. B.** The chapter presents both findings (OpenAI's ~400-sample peak-then-decline and Stanford's "Monkey Business" log-linear improvement to 10,000 samples) side by side without reconciling them, explicitly noting they reached different conclusions — the honest reading is that conditions (task type, verifier quality, selection method) likely differ between the two studies, not that one is simply wrong. (A) overstates the certainty the chapter itself doesn't claim. (C) and (D) are overgeneralizations the chapter explicitly avoids (it notes nobody samples 400-10,000 outputs in production due to cost, implying the "always beneficial" framing in (C) is not endorsed).

**V2. B.** This combines two chapter facts precisely: reward models are trained purely from aggregate pairwise rankings (no "why," per the RLHF mechanics section) and InstructGPT's RLHF model scored worse on hallucination (Figure 2-26) while still being net-preferred by labelers overall (per the chapter's own summary of that finding) — showing that optimizing an aggregate preference signal can trade away one specific quality (factuality) for net-positive gains elsewhere. (A) overstates a limitation into an absolute claim the chapter doesn't make. (C) is a fabricated claim about relative model sizing rules. (D) isn't addressed by this scenario at all.

**V3. B.** This synthesizes three chapter facts correctly: data exhaustion and electricity are named as the two real bottlenecks, proprietary data is named as the resulting competitive differentiator once public data dries up, and the cost-per-marginal-improvement discussion ("90 to 95% is more expensive than 85 to 90%") supports continued but increasingly expensive gains rather than either a hard plateau or unconstrained progress. (A) and (C) overstate certainty/finality the chapter doesn't claim. (D) contradicts the chapter's own more nuanced treatment of synthetic data risks (deferred to Chapter 8, but flagged as a real concern via the Shumailov et al. citation).

**V4. B.** This scenario requires both mechanisms in sequence: the mismatched-knowledge hypothesis explains why a model, having been SFT-trained on domain knowledge it didn't truly have, generates an initial unsupported fabrication (a legal citation), and the self-delusion hypothesis explains why, once generated, the model treats that fabricated citation as established fact and keeps building an internally consistent but false argument on top of it. (A) only requires self-delusion, since no SFT/labeler-knowledge mismatch is involved (pre-training alone is described). (C) and (D) don't involve hallucination at all, so neither hypothesis applies.
