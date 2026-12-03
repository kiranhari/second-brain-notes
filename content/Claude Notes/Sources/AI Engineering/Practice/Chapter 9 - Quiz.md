---
title: "Chapter 9 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 9 — Quiz

Back to [[Chapter 9 - Inference Optimization]]. Answers: [[Chapter 9 - Quiz - Answers]]

## Medium

**M1.** What is the difference between a compute-bound and a memory bandwidth-bound task?
A. Compute-bound tasks are always faster than memory bandwidth-bound tasks
B. Compute-bound tasks are limited by available computation; memory bandwidth-bound tasks are limited by data transfer speed
C. There is no meaningful difference between the two
D. Memory bandwidth-bound tasks only occur during training, never inference

**M2.** What does TTFT measure?
A. The total time to generate an entire response
B. How quickly the first token is generated after a query is sent
C. The time it takes to train a model
D. The number of tokens a model can process per second

**M3.** What is goodput?
A. The total number of tokens generated per second regardless of quality
B. The number of requests per second that satisfy a defined service-level objective (SLO)
C. A measure of how good a model's output quality is
D. The percentage of GPU time spent idle

**M4.** What is a KV cache used for?
A. Storing user queries for later retrieval
B. Storing previously computed key and value vectors to avoid recomputing them at each decoding step
C. Caching model weights during training only
D. Storing the final output tokens of a response

**M5.** What is speculative decoding?
A. A technique where a fast draft model generates candidate tokens that a target model verifies in parallel
B. A method for training models to be more creative
C. A technique that only works for image generation models
D. A way to compress model weights into fewer bits

**M6.** What is the difference between static batching and continuous batching?
A. Static batching waits for a fixed batch to fill before processing; continuous batching returns completed responses immediately and refills the batch in their place
B. Static batching is always faster than continuous batching
C. Continuous batching cannot be used with LLMs
D. There is no meaningful difference between the two

## Hard

**H1.** Why does the chapter argue that `nvidia-smi`'s GPU utilization metric can be misleading?
A. It measures the percentage of time a GPU is actively processing tasks, not how efficiently that processing uses the GPU's full capacity
B. It only works for CPUs, not GPUs
C. It always reports 0% regardless of actual usage
D. It measures memory capacity instead of compute activity

**H2.** Per the chapter's three reasons speculative decoding works, why does a weaker draft model still achieve a useful acceptance rate?
A. The target model always accepts every draft token regardless of correctness
B. Some tokens in a sequence are inherently easier to predict than others, so even a weaker model can often get these easier tokens right
C. Draft models are always more accurate than target models
D. Acceptance rate is unrelated to token predictability

**H3.** Why does the chapter recommend decoupling prefill and decode onto separate instances in production?
A. Because prefill and decode always require the exact same amount of compute
B. Because prefill (compute-bound) and decode (memory bandwidth-bound) have different resource profiles, and co-locating them causes them to compete for resources, degrading both TTFT and TPOT
C. Because decoupling eliminates the need for a KV cache entirely
D. Because prefill is never needed once a model is deployed

**H4.** Why does the chapter argue that cross-document throughput comparisons between different models can be only approximate, even at similar size and hardware?
A. Because throughput can never be measured accurately under any circumstances
B. Because token count depends on each model's specific tokenizer, which differs across models, making raw token-based throughput comparisons imprecise
C. Because different models always use identical tokenizers
D. Because throughput is unrelated to compute cost

## Very Hard

**V1.** A team observes that their inference service's MBU declines as concurrent user load increases, similar to the chapter's cited Llama 2-70B example. What is the most defensible explanation per the chapter's reasoning?
A. MBU decline always indicates a hardware failure
B. Higher computational load per second with more users can shift the workload from being bandwidth-bound toward compute-bound, reducing the relative bandwidth utilization metric even as the system handles more requests
C. MBU is unrelated to the number of concurrent users
D. This pattern only occurs with image generation models, never language models

**V2.** Combining the chapter's discussion of speculative decoding and inference with reference, why might a coding assistant application benefit more from combining both techniques than from using either alone?
A. The two techniques are mutually exclusive and cannot be combined
B. Coding tasks often have both predictable token patterns (benefiting speculative decoding's draft-model acceptance rate) and significant overlap between input context and output (benefiting inference with reference's direct span-copying), so each technique could capture gains the other misses
C. Neither technique provides any benefit for code generation
D. Combining techniques always doubles computational cost with no speed benefit

