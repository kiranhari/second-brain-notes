---
title: "Chapter 9 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 9 — Quiz — Answers

Quiz: [[Chapter 9 - Quiz]]

## Medium

**M1. B.** The chapter's exact definitions: compute-bound tasks have "time-to-complete determined by the computation needed," while memory bandwidth-bound tasks "are constrained by the data transfer rate within the system." (A), (C), and (D) are fabricated and unsupported.

**M2. B.** The chapter states: "TTFT measures how quickly the first token is generated after users send a query." (A), (C), and (D) describe unrelated metrics (total latency, training time, and throughput respectively).

**M3. B.** The chapter defines it directly: "Goodput measures the number of requests per second that satisfies the SLO, software-level objective." (A), (C), and (D) are fabricated and describe unrelated concepts (raw throughput, model quality, and idle time).

**M4. B.** The chapter's definition: "The cache that stores key and value vectors for reuse is called the KV cache," specifically to avoid "recomputing the key and value vectors at each decoding step." (A), (C), and (D) are fabricated and contradicted — the chapter explicitly states the KV cache is used only during inference, not training.

**M5. A.** The chapter's definition: speculative decoding "uses a faster but less powerful model to generate a sequence of tokens, which are then verified by the target model." (B), (C), and (D) are fabricated and unrelated to the chapter's actual description.

**M6. A.** The chapter's distinction: static batching "groups a fixed number of inputs together" and waits for the batch to fill; continuous batching "allows responses in a batch to be returned to users as soon as they are completed" with new requests filling freed slots immediately. (B), (C), and (D) are fabricated and contradicted — the chapter explicitly discusses continuous batching's use with LLMs.

## Hard

**H1. A.** The chapter explains `nvidia-smi` GPU utilization "represents the percentage of time during which the GPU is actively processing tasks" but doesn't capture whether that processing is efficient — "this GPU can report 100% utilization even if it's only doing one operation per second" out of a 100-operation capacity. (B), (C), and (D) are fabricated and contradicted by the chapter's actual explanation.

**H2. B.** The chapter states directly: "In an output token sequence, some tokens are easier to predict than others. It's possible to find a weaker draft model capable of getting these easier-to-predict tokens right, leading to a high acceptance rate." (A), (C), and (D) are fabricated and contradicted — the chapter explicitly describes a verification process where some draft tokens can be rejected, not automatically accepted.

**H3. B.** The chapter explains that co-locating prefill and decode on the same machine causes them "to inefficiently compete for resources and significantly slow down both TTFT and TPOT," specifically because of their different computational profiles (compute-bound vs. memory bandwidth-bound). (A), (C), and (D) are fabricated and contradicted — the chapter doesn't claim equal compute needs, doesn't connect decoupling to eliminating the KV cache, and explicitly discusses prefill as an ongoing, necessary step for every new query.

**H4. B.** The chapter states explicitly: "direct throughput comparisons might be only approximate because token count depends on what constitutes a token, and different models have different tokenizers. It's better to compare the efficiency of inference servers using metrics such as cost per request." (A), (C), and (D) are fabricated and contradicted by the chapter's actual explanation.

## Very Hard

**V1. B.** The chapter directly offers this explanation for the Llama 2-70B MBU decline example: "The decline is likely due to the higher computational load per second with more users, shifting the workload from being bandwidth-bound to being compute-bound" — as more concurrent users add more computational work per unit time, the bottleneck profile itself shifts, which can reduce the bandwidth-utilization-specific metric even as overall system load increases. (A), (C), and (D) are fabricated, overstated, or contradicted — the chapter discusses this exact phenomenon for a real language model (Llama 2-70B), not an image model, and doesn't frame it as a failure.

**V2. B.** This combines two distinct chapter-described properties correctly: the chapter notes speculative decoding's "acceptance rates are domain-dependent" and "for texts that follow specific structures like code, the acceptance rate is typically higher," while inference with reference is "useful only in generation scenarios where there's a significant overlap between contexts and outputs, such as in... coding" — both properties independently favor coding tasks, for different underlying reasons (predictability for speculative decoding, direct input-output overlap for inference with reference), so a coding assistant could plausibly benefit from gains unique to each technique rather than relying on just one. (A), (C), and (D) are fabricated and contradicted — the chapter doesn't describe these as mutually exclusive, and both are shown to provide real, separately-sourced speedups for suitable tasks.
