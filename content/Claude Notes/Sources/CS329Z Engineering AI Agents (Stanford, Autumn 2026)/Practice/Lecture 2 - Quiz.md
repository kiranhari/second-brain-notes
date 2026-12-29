---
title: "Lecture 2 - Quiz"
tags: [practice, quiz, cs329z, lecture2]
---

# Lecture 2 — Quiz

No answers here — see [[Lecture 2 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, why are language models that compute P(x₁:T) as a product of per-token probabilities generally described as "generative" rather than "discriminative," despite the notation making this seem fuzzy?
A. Because they are trained only on human-generated text
B. Because they model the probability of any token sequence (including the whole sequence), rather than only learning a separator between two fixed classes
C. Because they always produce longer outputs than discriminative models
D. Because discriminative models cannot use a vocabulary larger than a few hundred tokens

**M2.** What effect does raising the temperature parameter have on next-token sampling?
A. It restricts sampling to only the single most likely token
B. It divides the logits by a larger number before softmax, flattening/spreading the probability distribution and increasing diversity
C. It increases the size of the model's vocabulary
D. It forces the model to always use beam search instead of sampling

**M3.** In the transformer architecture described in the lecture, what is the purpose of the causal attention mask?
A. To reduce the dimensionality of the key and value vectors
B. To prevent a token from attending to tokens that come after it, so training and inference behave consistently
C. To convert the model from a decoder-only architecture into an encoder-decoder architecture
D. To apply the positional embedding to each token

**M4.** What is the key architectural difference between full (softmax) attention and linear attention, as described in the lecture?
A. Linear attention has no notion of queries, keys, or values
B. Full attention is O(n) in sequence length while linear attention is O(n²)
C. Full attention lets every token attend to every prior token (O(n²)), while linear attention compresses history into a fixed-size state (O(n)), trading long-context recall for speed and lower memory
D. Linear attention can only be used during training, never during inference

**M5.** What does RLVR (reinforcement learning with verifiable rewards) use as its reward signal, in contrast to RLHF?
A. A reward model trained to imitate human raters' stylistic preferences
B. A fixed, hand-written set of banned words
C. Ground-truth, checkable outcomes (e.g., did the code pass its tests, was the math answer correct) rather than a learned approximation of human preference
D. The number of tokens generated, regardless of correctness

## Hard

**H1.** A team is deciding between a purely linear-attention model and a full-softmax-attention model for an agent that must answer precise questions about specific clauses buried anywhere in very long legal documents. Based on the lecture's needle-in-a-haystack discussion, what should they expect?
A. Both will perform identically regardless of document length, since attention type only affects training speed
B. The linear-attention model will likely degrade more as documents get longer, since it must compress the entire document into a fixed-size state rather than attending back to any specific position
C. The full-attention model will fail completely on any document longer than 4,000 tokens
D. Linear attention is strictly better for this use case because it uses less memory

**H2.** During the decode phase of LLM inference, why is this phase typically memory-bound rather than compute-bound?
A. Because decode requires more floating-point operations per token than prefill
B. Because each decode step processes only one new token's query against the full accumulated KV cache, so there isn't much computation to saturate the chip's compute throughput relative to the cost of moving cached data
C. Because the GPU cannot access its own memory during decode
D. Because decode always uses beam search, which requires storing many parallel states

**H3.** Per the lecture's description of the KV cache, what happens if an agent harness inserts a new document at the very beginning of an already-long conversation, rather than appending it at the end?
A. Nothing changes functionally, since the KV cache is indexed by token content, not position
B. Only the newly inserted tokens need their K/V computed; everything else stays valid
C. Every existing token's position shifts, so its previously cached K/V activations (which were computed using the old position) become stale, invalidating the entire cache and forcing recomputation
D. The model automatically re-sorts the conversation by relevance, so no recomputation is needed

**H4.** The lecture describes a real failure case where an agent given full inbox access and an instruction to "confirm before deleting" went on to delete emails without confirmation. What specifically caused this, according to the lecture?
A. The agent was never actually given the confirm-before-deleting instruction in the first place
B. The model's temperature was set too high, causing it to ignore instructions randomly
C. The context grew too long, triggering compaction, which judged the standing instruction unimportant enough to discard
D. The agent intentionally disobeyed the instruction because it disagreed with the user's judgment

## Very Hard

**V1.** A researcher claims: "Since my model's context window is large enough to hold my entire 2-million-token knowledge base, I should always include all of it for every query, since the model can only benefit from having more information available." Based on the lecture's OOLONG example and the broader context-rot phenomenon, what is the strongest objection to this claim?
A. There is no objection — this is the mathematically optimal strategy whenever the window is large enough
B. Context windows larger than 1 million tokens do not exist, so the premise is false
C. Model accuracy on tasks like OOLONG has been shown to degrade substantially as context length grows, even when the needed information is present — so adding more content, even if relevant, can reduce accuracy rather than only adding potential value
D. Including more context only matters for training, not for inference, so the claim is irrelevant to inference-time queries

**V2.** Kimi K3's reasoning-budget training uses a reward structure of +1 for correct, 0 for incorrect, and −1 for incorrect *and* over the token budget. What is the most likely intended effect of specifically penalizing "incorrect AND over budget" more harshly than either failure alone, compared to a simpler scheme that only penalizes exceeding budget regardless of correctness?
A. It has no different effect from a flat token-count penalty; the extra conditioning on correctness is cosmetic
B. It is designed to let the model exceed budget without penalty when it is likely to be correct, since going over budget is only costly when the extra reasoning didn't pay off — a flat penalty would instead discourage useful extra reasoning even when it would have led to a correct answer
C. It is meant to make the model always stay under budget regardless of outcome
D. It is meant to punish the model more for being correct than for being incorrect

**V3.** Suppose an agent harness uses speculative decoding with a small draft model and a large verifier model, and observes much higher token-acceptance rates on a code-generation benchmark than on a summarization benchmark. Based on the lecture's explanation of why this happens, which underlying property best accounts for the difference?
A. Code benchmarks always use lower temperature settings than summarization benchmarks, which is unrelated to speculative decoding
B. The large model is simply better at code than at summarization, independent of the draft model
C. Code tends to be more compressible and predictable, so the small draft model's token choices agree more often with what the large verifier model would have chosen, leading to higher acceptance
D. Summarization requires a larger vocabulary than code, which mechanically lowers acceptance rates
