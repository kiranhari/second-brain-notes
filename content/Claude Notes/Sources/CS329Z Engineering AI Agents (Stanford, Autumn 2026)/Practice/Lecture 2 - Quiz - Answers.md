---
title: "Lecture 2 - Quiz - Answers"
tags: [practice, quiz, answers, cs329z, lecture2]
---

# Lecture 2 — Quiz — Answers

See the questions in [[Lecture 2 - Quiz]].

## Medium

**M1. B** — Language models are called generative because they can assign a probability to (and sample from) any token sequence, including the whole sequence at once, rather than learning a fixed boundary between two classes.
- A is wrong: training data source has nothing to do with the generative/discriminative distinction.
- C is wrong: output length is unrelated to this classification.
- D is wrong: vocabulary size doesn't determine whether a model is discriminative; discriminative models can have large output spaces too.

**M2. B** — Temperature divides the logits by T before softmax; a higher T spreads/flattens the resulting probability distribution, increasing sample diversity, exactly as the lecture describes.
- A describes greedy decoding, not high temperature — high temperature does the opposite (increases diversity).
- C is wrong: temperature has no effect on vocabulary size.
- D is wrong: temperature and beam search are independent, unrelated decoding mechanisms.

**M3. B** — The causal mask prevents a token from attending to future tokens, which is necessary because at inference time those future tokens don't exist yet, and training must match generation behavior.
- A is wrong: dimensionality reduction is unrelated to the causal mask's function.
- C is wrong: adding a causal mask doesn't change decoder-only into encoder-decoder architecture; the lecture explicitly discusses a decoder-only model with this mask.
- D is wrong: the positional embedding is added separately, before attention is computed — the mask doesn't apply it.

**M4. C** — Full attention lets every token compare against every prior token (O(n²) cost, strong long-context recall); linear attention compresses the whole history into one fixed-size state (O(n) cost in sequence length, weaker long-context recall).
- A is wrong: linear attention still uses Q, K, V — it just changes the order of multiplication (K·V first) to avoid the softmax.
- B is wrong: this reverses the actual complexities stated in the lecture — full attention is O(n²), linear attention is O(n).
- D is wrong: linear attention is used at both training and inference time, just like full attention.

**M5. C** — RLVR uses ground-truth, checkable correctness (passing test cases, correct math answers) instead of a learned reward model approximating human preference.
- A describes RLHF's reward model, which RLVR is explicitly contrasted against.
- B is not mentioned anywhere in the lecture as a reward mechanism.
- D is wrong: token count alone, without correctness, is not RLVR's reward signal (though token-count penalties do appear separately in the reasoning-effort training discussion, conditioned on correctness).

## Hard

**H1. B** — Per the lecture's needle-in-a-haystack discussion, linear-attention models (e.g. RWKV, Mamba) degrade more on longer-sequence tasks than full-attention models (e.g. Llama), because the linear model has to compress everything into one fixed-size state rather than being able to attend back to a specific earlier position.
- A is wrong: attention type affects inference-time long-context performance, not just training speed.
- C is wrong: full attention doesn't "fail completely" at any specific length — it degrades gracefully relative to linear attention and is specifically strong on recall-style tasks.
- D is wrong: linear attention's lower memory use is real, but it is explicitly a tradeoff against long-context recall, not a strict win for this use case.

**H2. B** — Decode is memory-bound because each step only involves processing one new token's query against a (large, but already-computed) cache of prior keys/values — there isn't enough new computation per step to saturate the GPU's compute throughput, so the bottleneck becomes data transfer.
- A is wrong: decode actually does less computation per token than prefill, not more.
- C is wrong: the GPU can and does access memory during decode — that's precisely the bottleneck the lecture describes, not an inability to access it.
- D is wrong: decode doesn't inherently require beam search; the lecture discusses decode as the general one-token-at-a-time generation phase, independent of whether beam search is used.

**H3. C** — Inserting at the front shifts every existing token's position; since cached K/V activations were computed using the old positions, they're now stale, invalidating the entire cache.
- A is wrong: the KV cache is directly tied to position (via positional embeddings baked into the K/V computation), not just token content.
- B is wrong: it's not just the new tokens that need recomputation — every existing token's K/V is now invalid too, since all of their positions shifted.
- D is wrong: there's no such automatic re-sorting behavior described or implied by the lecture; the cache is strictly position-dependent.

**H4. C** — The lecture is explicit: the context grew too long once the whole inbox was pasted in, triggering compaction, and the standing "confirm before deleting" instruction was judged unimportant enough to be discarded by that compaction process.
- A is wrong: the lecture states the user did give the instruction up front — the problem was that it was later dropped, not that it was never given.
- B is wrong: temperature is never mentioned as a factor in this failure case.
- D is wrong: the lecture does not describe this as intentional disobedience — it's framed as the instruction being silently lost to compaction, not a deliberate decision by the model.

## Very Hard

**V1. C** — This is the central point of the lecture's OOLONG example and the broader context-rot framing: accuracy degrades substantially with context length even when the relevant information is present, so more context is not a pure benefit.
- A is wrong: this is exactly the claim the lecture's evidence contradicts — it's not mathematically optimal to always include everything.
- B is wrong: this is a factual deflection that doesn't engage with the substance of the objection, and doesn't match stated window sizes discussed elsewhere (models with windows well beyond 1M tokens are mentioned in the broader research literature).
- D is wrong: context rot is specifically an inference-time phenomenon (it's about how a trained model behaves when given a longer input at query time), not a training-time-only concern.

**V2. B** — The asymmetric penalty (−1 only for incorrect-and-over-budget, vs. 0 for simply incorrect, vs. +1 for correct) lets the model learn that going over budget is acceptable when it leads to a correct answer, but costly when it doesn't — preserving the option to "think longer" productively, which a flat budget penalty would discourage even in cases where the extra reasoning was worthwhile.
- A is wrong: the structure meaningfully differs from a flat penalty precisely because it conditions the penalty on correctness, not just token count.
- C is wrong: the model is not trained to always stay under budget — going over budget while still being correct incurs zero extra penalty beyond not getting the correctness bonus's full value, i.e. it's tolerated.
- D is wrong: this inverts the actual reward structure; correctness is always rewarded (+1), never punished.

**V3. C** — The lecture attributes the acceptance-rate gap directly to compressibility/predictability: code is more predictable, so the small draft model's greedy choices agree with the large verifier model more often, yielding a higher acceptance rate; summarization is less predictable, leading to more rejections.
- A is wrong: the lecture doesn't attribute this to a temperature difference between benchmark types — the comparison is about draft/verifier agreement, independent of temperature.
- B is wrong: this conflates general task performance with speculative-decoding acceptance rate, which the lecture specifically frames in terms of predictability/compressibility of the draft's guesses, not overall quality.
- D is wrong: vocabulary size is shared across tasks for the same model; the lecture does not attribute the acceptance-rate gap to vocabulary differences between domains.
