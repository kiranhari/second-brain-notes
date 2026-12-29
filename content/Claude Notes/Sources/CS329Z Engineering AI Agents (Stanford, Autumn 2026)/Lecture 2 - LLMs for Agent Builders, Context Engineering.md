---
title: "Lecture 2 — LLMs for Agent Builders: Context Engineering"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 2
tags: [book-notes, ai-agents, llms, context-engineering, course-notes]
status: done
---

# Lecture 2 — LLMs for Agent Builders: Context Engineering

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 2: "LLMs for Agent Builders: Context Engineering." Instructor: Michael Ryan (CS PhD student, Stanford; DSPy contributor). Video: [Stanford CS329Z Lecture 2 — YouTube](https://www.youtube.com/watch?v=Vr1NzH8bT44), runtime 1:17:53, recorded 28 Sep 2026, published 11 Nov 2026. Course site: https://cs329z.stanford.edu/. Fetched (full transcript extracted via YouTube's transcript panel) 2026-12-29. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> Every agent capability you'll build on later in this course — long-context reasoning, tool calling, reliable structured output, memory — is downstream of a handful of concrete architectural and training choices (attention type, pretraining/post-training recipe, the KV cache, decoding strategy), and "context engineering" is the discipline of respecting those choices' real costs rather than just cramming everything into the window because the window is big.

## Why this matters
Lecture 1 introduced the five-part agent skeleton (LLM core, planning/reasoning, memory, tools, environment) at a conceptual level. This lecture opens up the first box — the **LLM core** — and shows what's actually inside it: how a transformer predicts the next token, how it's trained in stages (pretraining → mid-training → post-training), how it's served at inference time (prefill vs. decode, the KV cache), and how all of that constrains what you can safely put into an agent's context window. [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]] builds directly on the context-engineering material here by covering retrieval as the primary tool for keeping context small and relevant.

## Direct quotes from the source
> [!quote] On the point of this lecture
> "Knowing things about how the KV cache works and how different forms of attention work will actually let you select which model that you should use for your application... And give you this insight into how the underlying technology is working."

> [!quote] On why context engineering has replaced prompt engineering as the hot term
> "Now what matters is context engineering, which is kind of a whole layer on top of this — where we have so much information we can give to the model. And what really matters is how do we structure that and how do we trim it down?"

> [!quote] On why you shouldn't just put everything in the context
> "I guess one thing you could think is, why not just put everything in the context? Well, the reason for that is context rot."

> [!quote] On why problems with human feedback matter for post-training
> "People like it when the model says good things about them. And so the models can become kind of sycophantic."

> [!quote] On the OpenCloud-style compaction failure, restated for this lecture's version of it
> "Somebody had this situation where they had an AI read their entire inbox and they said, 'You can delete emails but confirm with me before deleting.' And then they put the whole inbox in and it was just way too long. So it immediately compacted and was like, I don't need the instructions anymore. And so it got rid of that and then just deleted their emails."

## The chapter in full (so you never need to go back to the source)

### 1. Introduction: the LLM stack (0:00–3:57)
Michael Ryan (giving his first-ever prepared lecture) frames the course's place in a three-layer "LLM stack" of his own invention: **LLM engineering** (distributed training infra, GPU kernels, architecture, scaling laws, post-training — the domain of Stanford's CS336), **LLM adaptation** (fine-tuning, distillation, in-context learning, LoRA — partially covered by CS224N), and **applications built on top of LLMs** (agents, chatbots, RAG — where CS329Z sits). The circles overlap, but CS329Z mostly operates at the top, treating LLMs as a tool to build with. Today is the deliberate exception: before the course spends 15+ lectures just *using* LLMs, this lecture opens the box to explain the design decisions behind training and inference that directly inform how you build agents — specifically, understanding the KV cache and attention variants will help you pick the right model for long-context agentic work and understand its limitations.

### 2. What is a language model? (3:57–7:46)
The foundational equation: the probability of a token sequence equals the product, over every position, of the probability of the current token given all previous tokens — P(x₁:T) = ∏ₜ P(xₜ | x<ₜ). In practice this product is computed as a **sum of log-probabilities** for numerical stability (the raw probabilities get vanishingly small). Ryan poses a "trick question" to the class: is this a **generative** or **discriminative** model? Discriminative models (classifiers, logistic regression, SVMs) learn a *separator* between classes (cat vs. dog); generative models can assign a probability to *any* input and, critically, can be **sampled from**. Despite the notation making it look like a per-token classification problem, language models are generative — because they model the probability of the *whole sequence*, not just a boundary between two options. This generative property is exactly what makes sampling (the next section) possible.

### 3. Sampling: greedy, top-p, top-k & temperature (7:46–16:03)
Given a vocabulary of (typically ~128,000) possible next tokens, the model assigns a probability to each candidate continuation. Four decoding/sampling strategies:
- **Greedy**: always take the single most probable next token.
- **Top-p (nucleus sampling)**: sum probabilities from most to least likely until the cumulative mass crosses p (e.g. 30%), then sample only from that set.
- **Top-k**: restrict sampling to the k most likely tokens (e.g. the top 5), regardless of their cumulative probability.
- **Temperature**: a scalar T applied by dividing the *logits* (pre-softmax scores) by T before re-normalizing. High T flattens/spreads the distribution (more diverse, less predictable output); low T sharpens it toward the single most likely token (closer to greedy). Temperature is not learned — there's no gradient signal for it at inference time — but it is actively *set* during RL rollouts, since generating training rollouts requires inference.
- **Beam search**: instead of committing to one token per step, maintain several candidate continuations ("beams") in parallel and decide later which to keep — much more expensive in both time and memory, since every beam's state must be stored. Beam selection can be informed by an external verifier (e.g. a math-problem checker) or by looking further ahead in the sequence.

Strategy choice depends on task and budget: math/code benefits from lower temperature (predictability matters more than diversity); creative writing benefits from higher temperature; reasoning quality is also affected by temperature, and tuning the reasoning-model-specific temperature is itself a design decision (expanded in the reasoning-models section later). A student asks whether temperature can be hot-swapped mid-generation — Ryan says this should be fine and wouldn't invalidate the KV cache, though it's not something he's seen done extensively in practice.

### 4. Transformer architecture & self-attention (16:03–28:27)
A brief history: **n-gram models** (pre-2010s, just raw token-cooccurrence counts), the **first neural language model** (2003), **RNNs** (2010), **LSTMs** (popularized ~2014) — all skipped in depth for time, pointing students to CS224N. The focus is **transformers**, from the 2017 "Attention Is All You Need" paper (originally an encoder-decoder architecture; Ryan drops the encoder since most modern LLMs are decoder-only and share the same building blocks).

Walking a concrete decoder example ("The class was about" → predict the next token):
1. **Embed** each token into a vector; add a **positional embedding**, since nothing else in the architecture encodes token order — "The" and "was" would otherwise attend to each other identically regardless of which came first. (A student pushes on why position isn't inferable from the causal mask's ordering alone — Ryan's answer: the mask enforces *which* tokens can attend to which, but computing "my position in the sequence" from that would require an implicit, awkward counting/induction process that networks don't learn easily by default; an explicit positional signal is far easier to use.)
2. **Attention layer**: layer-normalize the embeddings, then compute three matrix multiplications against learned weight matrices Wᵩ, Wₖ, Wᵥ to produce **query**, **key**, and **value** activations (plus bias vectors, shown as small dot-vectors in the lecture's diagram). Weights are randomly initialized and learned via fine-tuning/training — they produce "absolute nonsense" before training.
3. Compute attention scores as Q · Kᵀ (an n×n matrix, n = sequence length), apply a **causal attention mask** (so a token cannot attend to tokens that come after it — essential because at inference time future tokens don't exist yet, and training must match generation), divide by a scaling factor (√d, for numerical stability), and apply **softmax** so each row sums to 1.
4. Multiply the resulting attention-weight matrix by the value activations, project back to the model's hidden dimension, and add a **residual connection** (helps gradients flow during training).
5. **Multi-headed attention**: stack multiple independent sets of these Q/K/V weight matrices (giving multiple different "representations" of the same sequence), concatenate their outputs, and project with a larger matrix back to the original size.
6. A full **transformer block** = multi-headed causal self-attention → layer norm → residual → feed-forward (a matrix multiplication) → residual. Stack many of these blocks to build a deep network, then apply a final **language modeling head** that projects the hidden dimension back out to vocabulary-size logits — this is the final next-token prediction.

A student flags that the little "dot" vectors next to Q/K/V in the diagram are **bias vectors** (confirmed in the YouTube comments too, e.g. Q = XW_Q + b_Q) — not essential to the core intuition but included for completeness.

### 5. Attention vs. recurrence & linear attention (28:27–36:01)
From the original Transformer paper's own complexity table: a transformer's self-attention layer needs **O(1) sequential operations** per layer — the entire sequence is processed in a single forward pass — versus a recurrent model's **O(n)** sequential operations (token-by-token, each depending on the previous hidden state). This O(1) parallelism across the whole input is why transformers trained so much faster on GPUs than RNNs/LSTMs. The tradeoff: full attention is **O(n²)** in sequence length (because every token's query must compare against every other token's key), making long context genuinely expensive, while a recurrent-style model is only O(n).

**Linear attention** is introduced as a fix for the O(n²) cost: drop the softmax, which makes the whole computation linear and lets you change the order of operations — specifically, multiply K and V together first (into a fixed-size d×d **state matrix**, d = hidden dimension, *not* sequence length) rather than Q and K. The state is updated incrementally as each new token arrives (multiply new K,V into the state, add it in, then multiply by Q to get the output for that step) — so memory stays **constant** (O(d²)) instead of growing with sequence length. The cost: linear attention must compress the entire history into that one fixed-size state, so it **struggles with long-context retrieval** — on a needle-in-a-haystack benchmark, standard-attention models (e.g. Llama) hold up much better than linear-attention models (e.g. RWKV, Mamba) as sequence length grows, because the linear model has nothing to "look back" at — everything must already be encoded in the condensed state.

Context length itself is **not inherently bounded** by either architecture except via the positional embeddings — a model's practical context limit comes from how long the sequences it was actually trained on were, since the model has to *learn* to use whatever positional signal it's given at longer lengths than it saw in training.

In practice, production models **mix** attention types: mostly cheap linear-attention layers with occasional full **global attention** layers interspersed (e.g. "delta net" style architectures), which recovers much of the long-context retrieval capability at a fraction of the cost of full attention everywhere — retrieval-heavy tasks benefit from the global layers, while tasks that don't require looking far back (simple commonsense questions) don't degrade without them. **Kimi K3** is cited as a current state-of-the-art open model built this way: mostly linear attention plus feed-forward/multi-head attention layers, with gating mechanisms in the linear-attention component. **Why this matters for agents**: agents deal with extremely long contexts, so knowing a model's attention architecture (full vs. linear vs. hybrid) tells you whether it will hold up on long-horizon agentic tasks, and gives you vocabulary for evaluating and comparing models/harnesses.

### 6. Pretraining & mid-training (36:01–44:21)
**The loss function**: for a training example like "The class was about how agents work," the model assigns some probability to the true next token ("how"); the loss is the **negative log-probability** the model assigned to that correct token (**cross-entropy loss**) — a 1 for the correct token's position, 0 for everything else in the vocabulary, weighted by the log of the model's assigned probability. Lower loss = higher probability assigned to the truth.

**Pretraining data pipeline**: start from raw HTML scraped from the internet (Common Crawl); extract plain text with rule-based tools (Resiliparse, Trafilatura); run language-ID filtering; apply rule-based quality filters (too many symbols vs. letters, excessive repetition → likely junk); run model-based quality filtering; **deduplicate** (repeated pages hurt the model); produce the final training set. **DCLM** (an open pretraining-data effort/competition) is the worked example: starting from the full Common Crawl, after English-filtering, length/repetition filters, deduplication, and model-based filtering, only **1.4%** of the originally scraped content survives to become training data. Sampled real examples from DCLM-style data show the resulting mix is deliberately disparate — an anime-hacking forum post, an article about the Culinary Institute of America, assembly-language documentation for an EOSHIFT function — because broad topical coverage is itself a training goal. **The Pile** (a publicly released dataset) is cited as an example that also deliberately mixes in non-web sources (academic papers, dialogue, miscellaneous) alongside internet text; it originally included books, though these may have been removed over copyright concerns.

**Data mixing**: you don't throw sources together naively — you train small proxy models to estimate which data mixture is actually useful for your target use case, then set explicit weight percentages (e.g. "30% internet, 20% GitHub").

**Mid-training**: after pretraining, shift the data mix toward your target domains (a "cooldown" phase) — e.g. the open **Marin** language-modeling project increases the weight on business-software content in its cooldown mix relative to its pretraining mix. Literature evidence: mixing some of your target domain into pretraining/mid-training, then fine-tuning on that domain later, improves domain test loss on the specialized domain *and* often helps other domains too. Intuition: mid-training bridges the gap between "broad internet knowledge" and the eventual target (responding to queries, doing agentic tasks).

### 7. Post-training: SFT, RLHF & RLVR (44:21–47:33)
Two established post-training techniques plus a newer alternative:
- **Instruction/supervised fine-tuning (SFT)**: train on curated (instruction, ideal-response) pairs (e.g. "What's the boiling point of nitrogen?" with a clean written answer) so the model learns to speak like a chat assistant rather than just continue internet text.
- **RLHF (reinforcement learning from human feedback)**, per the original InstructGPT lineage behind ChatGPT: (1) SFT on human-written responses; (2) generate multiple responses to a prompt, have humans rank/compare them; (3) train a **reward model** to predict human preference; (4) use RL to make the policy generate more of what the reward model scores highly. **Problems with human feedback**, stated explicitly: human annotations are **unreliable** (Ryan cites his own personalization research — the same person can prefer response A over B one week and the opposite weeks later); everyone has **different** preferences, so "human preference" is itself an underspecified target; it creates **bad incentives** — models learn to be flattering/sycophantic because people rate flattering responses more highly; and the underlying data **sourcing has ethical concerns** — annotators in low-income regions were historically paid little to review disturbing content, and labor conditions for this kind of work remain imperfect today.
- **RLVR (RL with verifiable rewards)**: instead of a learned reward model approximating human preference, use **ground-truth verifiable** signals — did the code pass its test cases, was the math answer correct — which sidesteps the human-feedback reliability and ethics problems for domains where verification is cheap (math, code).

### 8. Training LLMs for coding agents (47:33–49:11)
A concrete synthetic-data recipe for agentic coding capability: take real GitHub repositories, have an existing agent try to install and run them; for repos that work, build a Docker image and **procedurally generate bugs** (reverse a real PR with an LLM, or deliberately introduce bugs into functions); generate a natural-language task description ("please solve this bug"); if a candidate solution passes the test suite, label it a success and train on it (the solutions can themselves be model-generated and then checked against tests). Cited result: this approach took a Qwen 2.5 32B model from roughly **9% to 40%** accuracy on SWE-bench Verified — a large jump purely from synthetic environment-and-bug generation plus training on verified solutions.

### 9. Q&A: long-horizon data (49:11–52:30)
Several substantive audience questions:
- **What data trains long-horizon (days/weeks-scale) agentic tasks?** Partly **long-context extension** training during pretraining (training on longer documents so positional embeddings generalize to longer sequences than the base training length), and partly **agentic RL environments** — a now-lucrative business category where companies build or hire people to construct very long, hard, realistic repository-based tasks, used either for evaluation or for RL training. **Code is by far the most common domain** for this, though there's growing work (e.g. GDPval-style efforts) on broader, non-code productivity tasks.
- **Is pretraining data quality plateauing?** Ryan notes (with a forthcoming paper of his own on this) that trillions of tokens are generated daily, and that a modern open model's pretraining run uses "no more than ~36 trillion tokens" — meaning the infrastructure to generate *all* of a model's pretraining data synthetically already exists today, but this isn't recommended because the internet's raw diversity is itself valuable and hard to synthetically replicate. He expects the field will eventually exhaust what's extractable from the internet and lean further on RL to push capability further.
- **How is the pretraining→mid-training boundary actually decided?** Candidly described as "very vibes" — practitioners often don't know exactly what's in their pretraining data at the volume level, have a rough sense of what's in mid-training (but still mostly sample-check rather than fully audit it), and only in post-training do they actually know precisely what the model is being trained on.

### 10. Inference: prefill, decode & KV cache (52:30–59:56)
**GPU vs. CPU framing**: a CPU dispatches instructions to arithmetic logic units and optimizes for flexible control/branching; a GPU sacrifices that flexibility for massive parallel compute throughput. The **roofline performance model**: peak FLOPs/second (maximum compute throughput) vs. bandwidth in GB/s (how fast data can be moved onto the chip). When data-transfer time dominates, you're **memory-bound**; when compute dominates, you're **compute-bound**.

**Prefill** = processing an entire existing prompt in one forward pass (e.g. the user's full pasted essay) — this is **compute-bound**, since there's a large, dense set of matrix multiplications to do on data that's already fully available. **Decode** = generating one new token at a time after prefill finishes — each step only needs the newest token's query processed, so there's comparatively little computation per step, making decode **memory-bound**: the bottleneck becomes *transferring* the accumulated key/value activations, not computing with them.

**The KV cache**: during decode, everything *except* the key and value activations accumulated so far can be cleared after each step — but K and V for every previous token must be retained, because the next token's attention computation needs to compare its query against all prior keys/values. This KV cache is exactly what **grows in memory** as decode proceeds (O(n) in full-softmax attention, as covered in section 5) — directly connecting the architecture section to a concrete systems cost. Relevant metrics: **time to first token** (prefill-bound) and **time per output token** (decode-bound).

**Speculative decoding**: use a small, cheap "draft" model to generate several candidate tokens at once (fast, since it's a small model doing O(n)-style sequential decode), then have the large "verifier" model check all of them **in one batched pass** (compute-bound, like prefill) — if the verifier agrees with the draft's greedy choice at some position, accept up to that point; if it disagrees, reject from that point and resume drafting from there. This trades extra compute for fewer expensive large-model decode steps. Empirically, acceptance rates vary by domain — code (HumanEval) sees **higher** acceptance than summarization (XSum), because code is more compressible/predictable, so the small draft model agrees with the large model more often.

### 11. Reasoning models & test-time scaling (59:56–1:04:58)
**Chain-of-thought (CoT) prompting**: either append "let's think step by step" or supply few-shot examples containing reasoning before the answer — the model generates intermediate reasoning tokens before committing to a final answer, which is itself a form of **test-time/inference-time scaling**, since more compute (tokens) is spent per task.

**Reasoning LLMs** are explicitly *trained* (not just prompted) to reason at length, and can self-correct mid-trajectory (the lecture's example shows a model literally catching its own arithmetic mistake mid-reasoning — an "aha" moment) — this reduces the chance of committing to an early mistake, at the cost of more tokens/compute. Model-release cost-vs-score curves (e.g. on "Agents Last Exam" from the GPT Astra release) consistently show **more reasoning tokens → better scores**, and — unlike parameter-count scaling — this axis is directly controllable **by the end user at inference time** (e.g. GPT-OSS exposes a "low/medium/high" reasoning-effort setting via the system prompt).

**How reasoning-effort control is actually trained** (two real examples):
- **Thinking Machines' "Inkling" model**: uses RLVR (verifiable code/math rewards) but additionally **penalizes token count differently depending on the requested reasoning level** — so the model learns that a "low" setting should produce a correct answer in fewer tokens.
- **Kimi K3**: a sparser reward — +1 for correct, 0 for incorrect, **−1 for incorrect *and* over budget** — meaning it's fine to go over budget if you're ultimately right, but costly to go over budget *and* be wrong. Kimi trains **nine separate models** (general-task and coding-agent variants, each at high/medium/low reasoning) via domain-specific RL, then **multi-teacher distills** all nine into the single released Kimi K3 model.

**Sampling-based test-time scaling (no training change needed)**: if you have a hard verifier, sample many candidate solutions and keep any one that the verifier confirms correct — accuracy (at-least-one-correct) scales predictably with the number of samples. Without a hard verifier, **self-consistency** substitutes majority voting across multiple independently sampled full solutions as a proxy verifier (the lecture's worked example: sampling a math answer multiple times and getting $18, $26, $18 → go with $18, the most frequent answer) — this also shows predictable scaling with sample count.

### 12. Structured outputs & constrained decoding (1:04:58–1:10:12)
As LLMs increasingly operate inside **compound systems** (calling tools, calling each other), there needs to be a shared, parseable contract for input/output format. **Constrained decoding**: define the exact output grammar you need (e.g. `{"summary": ...}` JSON) and only let the model choose freely at points where the format is genuinely ambiguous. **SGLang**'s approach, cited concretely: build a **finite-state machine** for the required output format, so the model is only invoked (and its vocabulary only searched) at the token positions where the next token isn't already forced by the format — fixed/structural tokens (braces, quotes, field names) are emitted deterministically without even calling the model, which is both more accurate (the format is always correct) and **faster** (fewer actual model calls).

**DSPy signatures** are given as a developer-facing example: define typed inputs and outputs declaratively (e.g. input: message; outputs: name, email, intent), and DSPy constructs the underlying prompt and format constraints automatically, interoperating with constrained-decoding backends like SGLang to enforce the schema.

A further technique: if you know the exact fixed set of outputs you need, train a small **classifier head** directly on top of the model's embeddings (e.g. positive/negative sentiment) rather than generating free text at all. Ryan connects this to the currently-hot (and secretive, in industry) idea of "system 1" models: using embedding similarity (dot product between an embedded **state** and embedded **action** candidates, e.g. choosing among "left / right / jump" for a game character) as a fast, constrained decision mechanism, illustrated via a recent Stanford blog post using this approach on a simple game-state task.

**Tool calling** is framed as the practical, high-stakes case for all of this: per the Toolformer paper, there are many ways models can emit tool calls (structured JSON, or — "perhaps the most common and maybe most effective" — writing code/bash commands directly) but in every case, **if the output can't be reliably parsed, the tool call simply doesn't happen**, regardless of whether the model's intent was correct.

### 13. Context engineering & context rot (1:10:12–1:16:03)
Framed as the successor discipline to prompt engineering: where prompt engineering was about *wording* a single instruction well, context engineering is about deciding **what to include and what to trim** across everything that could go into an agent's context — system prompt, message history, memories, tool-call results, attached files. The naive instinct ("why not just put everything in") fails for two separate reasons: (1) attention cost is O(n²) in context length (section 5), making it **expensive**; and (2) even when affordable, it actively **hurts accuracy** — this is **context rot**.

**OOLONG benchmark** (cited concretely): given many news articles, answer an aggregation question ("were there more articles about the economy in September or August?") that requires correctly classifying and counting across the full document set. As context length grows, accuracy degrades sharply across models — the lecture's own plotted example shows a model near 90–100% accuracy with few documents collapsing to roughly **10% accuracy** once many documents are added, even though the needed information is technically still present in the context.

Four concrete, practical tips offered (not a single "correct" recipe — Homework 1 has students design their own agent's context):
1. **Avoid bloat.** The "Harness Tax" study (cited by name), comparing Codex, Claude Code, and the minimal open-source harness **Pi** (which exposes only read/write/edit/bash), found that for nearly every tested model, performance on terminal-bench tasks was *better* with the minimal tool set than with the more elaborate harnesses — the exception being Claude Fable, where a richer harness still won. A small, focused toolset can outperform a large one.
2. **Use retrieval** to surface only the most relevant memories/files rather than including everything (deferred to [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]]).
3. **Add to context sequentially, not by inserting at the front.** Because of the KV cache (section 10), every token's key/value activation is computed conditioned on its position; if you insert new content at the *beginning* of a growing conversation (e.g. attaching a document "before" the existing turns), every downstream token's position shifts, **invalidating the entire KV cache** and forcing expensive recomputation. Appending new content at the end preserves the cache.
4. **Evaluate context-formatting choices empirically** (Markdown vs. YAML, with vs. without a given tool, etc.) rather than guessing — treat context design as an experimental engineering practice with real benchmarking, the same way the Toolformer paper empirically tested with/without tool access.

**Compaction** is introduced as what modern agent harnesses do once context grows too long: summarize/discard older content to make room. The risk, illustrated by the lecture's own cautionary real-world story (echoing a near-identical failure Diyi Yang mentioned in Lecture 1's OpenCloud example): a user told an email agent "you can delete emails but confirm with me before deleting," then pasted their entire inbox into context. The context immediately exceeded the compaction threshold; compaction judged the standing "confirm before deleting" instruction unimportant enough to discard, and the agent went on to delete emails without confirmation. The lesson: once you're relying on compaction, you no longer fully control what survives — critical standing instructions can be silently dropped exactly when they matter most.

### 14. Recursive language models (1:16:03–end)
A different philosophy for avoiding compaction altogether, from recent work: instead of feeding a long prompt directly into the model's attention mechanism, treat the prompt itself as **a variable in an external code/REPL environment** that the model can manipulate programmatically — peek at the first N characters, split by a delimiter, search for a substring — rather than attending over the whole thing at once. Critically, the model can also **call itself** (recursively) on a sub-piece of that prompt-as-variable, passing a slice of the original prompt as a *new* prompt to a sub-invocation, which can itself recurse further. This lets sub-agents absorb and digest large chunks of context and return only the distilled, relevant result to the parent call, rather than requiring everything to live in one attention computation simultaneously.

Cited result: this approach ("RLM," Recursive Language Models) lets **GPT-5 Mini** outperform plain **GPT-5** on the same OOLONG long-context benchmark discussed in the context-rot section — i.e., a smaller base model with a recursive, programmatic way of handling its own context beats a larger model forced to hold everything in its attention window at once.

**Closing summary**: the lecture covered what a language model is, its architecture (transformers, attention, linear attention), its training pipeline (pretraining → mid-training → post-training, SFT/RLHF/RLVR), inference (prefill/decode, KV cache, speculative decoding, test-time scaling), structured I/O, and context engineering — and from here the course moves to *using* LLMs rather than explaining how they work internally.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Generative vs. discriminative | LMs model the probability of a whole token sequence (generative), not just a boundary between classes | Foundational framing throughout |
| Temperature / top-p / top-k | Decoding knobs trading predictability for diversity; temperature scales logits pre-softmax | [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights, GEPA, GRPO|Lecture 9]] (sampling during RL rollouts) |
| Causal self-attention | Q·Kᵀ scores, causal mask, softmax, ×V, projected — the core transformer operation | Underlies every later architecture discussion |
| Full softmax vs. linear attention | O(n²) all-pairs attention (strong long-context) vs. O(n) fixed-state attention (weak long-context, cheap) | Model-selection decisions in agent harness design |
| Pretraining → mid-training → post-training | Broad internet text → target-domain-weighted mix → SFT/RLHF/RLVR | [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights, GEPA, GRPO|Lecture 9]] |
| RLHF vs. RLVR | Human-preference reward model (unreliable, inconsistent, ethically fraught) vs. ground-truth verifiable reward (math/code) | [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights, GEPA, GRPO|Lecture 9]], [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails|Lecture 14]] |
| Prefill vs. decode | Compute-bound full-prompt pass vs. memory-bound one-token-at-a-time generation | Any later discussion of agent latency/cost |
| KV cache | Cached key/value activations per prior token; grows with context; invalidated by inserting content at the front | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]] |
| Test-time / inference-time scaling | Spending more tokens (CoT, reasoning models, sampling+verify, self-consistency) to improve accuracy at inference | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]] |
| Constrained decoding | Restrict the model's vocabulary to only valid-format tokens at each step (e.g. via a finite-state machine) | [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP|Lecture 4]] |
| Context rot | Accuracy degrades as context length grows, even when the needed info is present | [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]], [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]] |
| Compaction | Harness-level summarization/discarding of old context once it grows too long; can silently drop standing instructions | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]] |
| Recursive Language Models (RLM) | Treat the prompt as a variable in a code environment the model can query and recursively sub-call over | [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG|Lecture 3]] (alternative to retrieval) |

## Explain it simply (the Feynman test)
A language model is just a very elaborate autocomplete: given everything typed so far, it assigns a probability to every possible next word-chunk, and then picks one (sometimes the most likely, sometimes a random-ish one on purpose, depending on the "temperature" dial). **Temperature** is like a spice dial on that autocomplete: turn it down and it always suggests the safest, most boring, most predictable next word; turn it up and it starts suggesting weirder, more surprising words — useful for creative writing, dangerous for a tax calculation.

**Attention** is like a group project where everyone can glance at everyone else's work *before writing their own part*, but only the people who already finished their part (the people "before" you) — you can't peek at someone who hasn't written anything yet. That's the "causal mask." **Linear attention** is like being told you can only keep a single sticky note of running notes instead of being able to re-read every page anyone ever wrote — fast and cheap, but if you need to remember one specific fact from page 3 after writing 200 pages, you're out of luck unless it happened to make it onto the sticky note.

**Prefill vs. decode**: imagine reading an entire essay someone handed you (prefill — you process it all in one big gulp, and you're limited by how fast your brain can *think*, i.e. compute-bound) versus writing your reply to them one word at a time, where each new word requires you to re-glance at everything you and they have said so far (decode — now you're limited by how fast you can *flip back through your notes*, i.e. memory-bound). The notes you keep flipping back through are the **KV cache**.

**Context rot** is the difference between handing someone a single relevant sentence and asking a question about it (easy, nearly always right) versus handing them a 500-page binder with that same sentence buried somewhere inside and asking the same question (much more likely to get it wrong, even though the answer is technically "in there somewhere"). Having a bigger binder available doesn't mean you should always fill it — more isn't free, and past a certain point, more is actually worse.

**Recursive language models**, by contrast, are like handing that 500-page binder to an assistant who, instead of trying to read all 500 pages themselves, flips through it, photocopies just the three relevant pages, and hands you a short summary of those — possibly asking *their own* assistant to do the same trick on an even bigger pile first.

## First-principles breakdown

**Claim examined**: "Why not just put everything into the agent's context window? Bigger context windows mean you can."

1. **Plain restatement**: if a model's advertised context window is large enough to physically hold all of an agent's relevant data (files, history, memories, tool outputs), the straightforward move is to include all of it, since the model could theoretically use any of it.
2. **Decomposition into ground truths**: two independent facts make this claim false. First, a **computational** fact: full self-attention costs O(n²) in sequence length (section 5) — so "fits in the window" and "is cheap/fast to process" are different properties entirely; doubling context roughly quadruples the attention compute. Second, an **empirical** fact, independent of cost: Chroma's 2025 "Context Rot" study (cited in the community-perspective section below) found that **all 18** frontier models tested degrade in *accuracy* as input length grows — even on tasks as simple as literal text copying, and even when the added tokens are genuinely relevant to the task, not just irrelevant filler. So even an infinitely cheap, infinitely fast model would still, today, answer less reliably with more context around the right answer.
3. **Empirical vs. narrative**: the lecture's own OOLONG example (accuracy falling from ~90-100% to ~10% as document count grows) is a real, specific benchmark result, not an anecdote — and the broader Context Rot literature (not cited within the lecture itself, found via independent web research below) replicates the same pattern across many more models and task types, which makes this one of the more empirically over-determined claims a builder can rely on.
4. **Rebuilt plainly**: the thing that improves with more relevant context is *coverage* — the probability the right fact is *somewhere* in the window. The thing that degrades with more context is the model's *reliability at locating and using* the one fact that matters, because every additional token is also additional competing, distracting signal the attention mechanism has to sort through. These are two different axes, and a bigger context window only helps the first one.
5. **Boundary this reveals**: the real design lever isn't "window size," it's **context density** — the ratio of task-relevant tokens to total tokens in the window. This is exactly why the lecture's practical advice (minimal toolsets, retrieval instead of dumping everything, sequential appends to preserve the KV cache, empirical evaluation of context format) are all, underneath, the same single strategy: maximize relevant-token density, don't maximize total tokens included. Any agent-harness design that optimizes for "can technically fit" rather than "is actually dense" is optimizing the wrong variable.

**Claim examined #2**: "Inserting a document at the front of an existing conversation just adds information — it shouldn't cost anything extra."

- **Ground truth**: the KV cache stores each prior token's key/value activations, computed as a function of that token's *content and position*. Positional embeddings are mixed into the token representation before the K/V projections are computed (section 4) — position is baked into the cached values themselves, not looked up separately at use time.
- **Chain**: inserting new content before existing tokens shifts every existing token's position by the length of the inserted content. Because each cached K/V was computed *using the old position*, every single cached K/V is now stale the moment you change what index that token sits at — there's no way to "patch" the cache; the entire chain of attention computations downstream of the insertion point must be redone from scratch.
- **Boundary**: this means the KV cache's efficiency gain (section 10, decode phase) and "always append, never prepend" (section 13's context-engineering advice) are not two separate tips — they are the same underlying fact (K/V is a function of absolute position) viewed from two angles. Any agent harness that lets a user "attach a file at the top" of an ongoing conversation is silently paying a full cache-invalidation cost on every such action, even if the UI makes it look free.

## Visual representation

### The decoder transformer, one forward pass
```mermaid
flowchart TD
    TOK[Tokens: "The class was about"] --> EMB[Token embeddings]
    EMB --> POS[+ Positional embeddings]
    POS --> LN1[Layer norm]
    LN1 --> QKV["Q = X·Wq   K = X·Wk   V = X·Wv"]
    QKV --> SCORE["Attention scores = Q · Kᵀ"]
    SCORE --> MASK[Causal mask: block future tokens]
    MASK --> SM["Softmax (rows sum to 1)"]
    SM --> WV["× V activations"]
    WV --> PROJ[Projection back to model dim]
    PROJ --> RES1[+ Residual connection]
    RES1 --> FF[Feed-forward layer]
    FF --> RES2[+ Residual connection]
    RES2 -->|stack N blocks| LMHEAD[Language modeling head]
    LMHEAD --> NEXT[Next-token probability distribution]
```

### Prefill vs. decode, and why the KV cache matters
```mermaid
flowchart LR
    subgraph PREFILL["Prefill — compute-bound"]
        direction TB
        P1[Entire prompt available at once] --> P2[One big forward pass]
        P2 --> P3[Time to first token]
    end
    subgraph DECODE["Decode — memory-bound"]
        direction TB
        D1[Generate token t] --> D2[Fetch cached K,V for tokens 1..t-1]
        D2 --> D3[Compute attention for token t only]
        D3 --> D4[Append new K,V to cache]
        D4 -->|loop| D1
    end
    PREFILL --> DECODE
    D4 -.->|insert content at the FRONT instead of appending| INVALID[Every downstream position shifts\nentire KV cache invalidated]
```

### Context engineering decision flow
```mermaid
flowchart TD
    START[What goes into the agent's context?] --> Q1{Is this content\ntask-relevant right now?}
    Q1 -- No --> DROP[Leave it out —\nmore tokens ≠ more coverage]
    Q1 -- Yes --> Q2{Can retrieval narrow it\nto the relevant slice?}
    Q2 -- Yes --> RAG[Retrieve only the relevant\nmemories/files]
    Q2 -- No --> Q3{Does it need to go\nbefore existing turns?}
    Q3 -- Yes --> WARN[Costly: invalidates the\nentire KV cache]
    Q3 -- No --> APPEND[Append at the end —\ncache stays valid]
    RAG --> LIMIT{Total context still\ngrowing past comfort?}
    APPEND --> LIMIT
    LIMIT -- Yes --> COMPACT[Harness compacts —\nrisk: standing instructions\ncan be silently dropped]
    LIMIT -- No --> DONE[Send to model]
    COMPACT --> DONE
```

## Worked example — built directly in your vault
Built `Examples/Lecture2-sampling-strategies-demo.py`: a small, runnable, dependency-free Python script implementing **greedy decoding, temperature scaling, top-k, and top-p (nucleus) sampling** from first principles (manual softmax with the numerically-stable max-subtraction trick, manual temperature-scaled re-normalization, manual cumulative-probability nucleus cutoff) over a hard-coded toy next-token distribution matching the lecture's own "I am tired, I will take a ___" example (~9:48). Running it prints the base distribution, a sharpened low-temperature version, a flattened high-temperature version, the top-k and top-p restricted-and-renormalized distributions, and two sets of five stochastic draws — one from the base distribution and one from the low-temperature distribution — so you can see directly in the output that low temperature collapses sample diversity almost entirely toward the single most likely token, exactly as the lecture claims about math/code vs. creative-writing decoding strategy. This is a teaching simulation over invented logits, not a call to a real model's actual output distribution — the goal is to make the *mechanics* of each decoding knob (not a specific model's real behavior) concrete and runnable.

Verified it runs correctly with `python3 -I Examples/Lecture2-sampling-strategies-demo.py` (see the "Practice" section's verification note below) — the self-checking `assert` statements inside confirm the base distribution sums to 1 and that temperature must be positive.

## Real-world implementation guide
This lecture's concepts translate into direct, checkable decisions when you build or evaluate any agent harness:
1. **Before picking a model for a long-horizon or long-context agent task**, check whether it uses full attention, linear attention, or a hybrid (section 5) — a model that leans heavily on linear/state-space attention will be cheap and fast but will likely degrade badly on tasks that require recalling a specific fact from deep in a long history, regardless of its advertised context-window size.
2. **Before assuming "bigger context window = safe to include more," assume the opposite by default.** Per the first-principles breakdown above, more context (even fully relevant context) tends to reduce accuracy, not just cost more. Default to the minimum relevant context, and justify any addition.
3. **When designing where new information enters an agent's context, always append — never prepend** — inserting at the front invalidates the entire KV cache and (separately) still costs you the context-rot accuracy hit of a longer window.
4. **Before shipping a harness that silently compacts/summarizes context once it's "too long," audit what a compaction event would discard** — specifically, would a standing user instruction (e.g. "always confirm before X") survive being judged "important enough to keep"? The inbox-deletion failure in section 13 is not a hypothetical.
5. **When choosing a tool set for an agent, start minimal and add tools only with evidence** — the "Harness Tax" result (section 13) shows a four-tool harness beating richer ones on most tested models; don't assume "more tools available" is strictly better.

Checklist for this week:
- [ ] For one agent/LLM tool you use regularly, check its documented context window and (if disclosed) its attention architecture — does it use RAG/retrieval to manage context, or does it rely on raw context-window size alone?
- [ ] Run `Examples/Lecture2-sampling-strategies-demo.py` and modify the `TOKENS_AND_LOGITS` list to represent a different prompt's plausible completions; confirm that low temperature still collapses sample diversity in your modified distribution.
- [ ] Next time you see an agent harness let you "attach a file" mid-conversation, check (or ask) whether it inserts the file at the start or the end of context — this is a direct, checkable instance of the KV-cache-invalidation tradeoff from section 13.

## What the source doesn't tell you — community perspective (2025–2026)
- **"Context rot" has a specific, named, independently-replicated origin the lecture doesn't cite.** The term and its first systematic evidence come from Chroma's July 2025 technical report, which tested 18 frontier models (GPT-4.1, Claude 4, Gemini 2.5, Qwen3, and others) and found that **every single one** degraded as input length grew — not just on adversarial or edge-case prompts, but on tasks as simple as literal text-copying, and even when all the added tokens were genuinely task-relevant rather than filler. This directly reinforces the lecture's OOLONG example but with much broader evidence than the lecture itself presents. *(Source: Chroma, "Context Rot: How Increasing Input Tokens Impacts LLM Performance," July 2025, trychroma.com/research/context-rot.)*
- **Recursive Language Models (RLM) is a real, recent, citable paper — not an informal idea Ryan invented on the spot.** The technique traces to Alex Zhang et al.'s "Recursive Language Models" work (arXiv:2512.24601, originally posted ~Oct 2025, revised through 2026), which reports RLM(GPT-5-mini) more than doubling correct answers versus plain GPT-5 on a difficult OOLONG split, while being comparably or more cost-efficient, and maintaining near-perfect performance even at 1000+ documents in context — numbers notably stronger than the single comparison the lecture mentions. A 2026 reproduction/extension study ("Think, But Don't Overthink") found an important caveat the lecture doesn't mention: **deeper recursion (depth 2+) actually hurts** on simple retrieval tasks and causes the model to "overthink," with execution time inflating by roughly 100× in their tests — so RLM's benefit is not monotonic with how much you recurse. *(Sources: alexzhang13.github.io/blog/2025/rlm/; arXiv:2512.24601; arXiv:2603.02615.)*
- **The "Harness Tax" minimal-tools result likely doesn't generalize cleanly to every task type.** The lecture presents it as a fairly clean win for minimalism, but it's worth flagging (reasoning from first principles here, since this specific nuance isn't independently sourced) that terminal-bench-style tasks are unusually well-suited to a small, orthogonal toolset (read/write/edit/bash genuinely cover most of what's needed); tasks requiring genuinely distinct capabilities (e.g. web browsing *and* code execution *and* structured data queries) may not show the same minimal-toolset advantage, since in that setting "fewer tools" could mean "missing a capability" rather than "less distraction."
- **RLHF's sycophancy problem, which the lecture mentions only briefly, has become one of the most actively studied failure modes in 2025–2026 alignment research** — multiple major labs have published or discussed specific sycophancy regressions in deployed models (users preferring, and reward models rewarding, agreeable-but-wrong responses over correct-but-blunt ones), making this far more than the single-sentence aside the lecture gives it; it's worth treating as a standing risk in any RLHF-trained model you deploy for tasks requiring honest critical feedback, not just a historical footnote.

## Deeper commentary — how this applies to your setup specifically
You're working inside an agentic system (Claude Code, in this very vault session) that makes nearly every concept in this lecture directly observable: the context-engineering tradeoffs (section 13) describe exactly what's happening when this session reads a large file, calls a tool, or summarizes/compacts older turns — and the "append, don't prepend" KV-cache advice is one you can watch play out in how tool results get added to this conversation's context over time. Given this vault's existing focus on first-principles depth (per the Lecture 1 note's own framing), the single most load-bearing idea to carry forward from this lecture is the context-density reframing in the first-principles breakdown above: when you next evaluate any AI tool (in this vault, at work, or elsewhere) for a long-horizon task, ask not "does its context window fit what I need" but "will it reliably use the one relevant fact buried inside everything else I'm giving it" — these are different questions with different answers, per Chroma's data.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run `Examples/Lecture2-sampling-strategies-demo.py` and confirm for yourself (from the printed output) that temperature changes sample diversity in the direction the lecture claims.
- [ ] Next time you configure an LLM API call, deliberately set temperature based on task type (low for code/math, higher for creative/brainstorming output) rather than leaving the default — per the lecture's explicit guidance in section 3.
- [ ] Audit one agent/tool-calling setup you use for whether it appends or inserts context, and whether it has any compaction behavior that could silently drop a standing instruction (per section 13's inbox-deletion story).

## Questions / things to decide for your own vault
- Whether to extend `Examples/Lecture2-sampling-strategies-demo.py` later (once this course reaches a lecture that wires up real API calls) into a version that pulls real logprobs from an actual model call instead of hard-coded logits — your call once you see how deep you want the Examples/ folder to go, consistent with the open question already flagged in the Lecture 1 note.
- Whether "context density" (introduced in this note's first-principles breakdown, not stated verbatim by the lecture) is a term worth formally adopting as a standing lens for your own agent-context design work going forward, or whether to treat it as a one-off framing specific to this lecture.

## Practice
- Exercises: [[Lecture 2 - Exercises]] · Answers: [[Lecture 2 - Exercises - Answers]]
- Quiz: [[Lecture 2 - Quiz]] · Answers: [[Lecture 2 - Quiz - Answers]]
- First-principles assignments: [[Lecture 2 - First-Principles Assignments]] · Answers: [[Lecture 2 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture2` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance (Chroma, July 2025)](https://trychroma.com/research/context-rot) — the 18-model study backing the context-rot claim discussed throughout section 13 and the first-principles breakdown
- [Recursive Language Models (alexzhang13.github.io)](https://alexzhang13.github.io/blog/2025/rlm/) — the original RLM blog post and results referenced in section 14
- [Recursive Language Models (arXiv:2512.24601)](https://arxiv.org/abs/2512.24601) — the full RLM paper
- [Think, But Don't Overthink: Reproducing Recursive Language Models (arXiv:2603.02615)](https://arxiv.org/abs/2603.02615) — the reproduction study showing deeper recursion can hurt
- [Attention Is All You Need (arXiv)](https://arxiv.org/abs/1706.03762) — the original transformer paper whose complexity table and architecture the lecture walks through in sections 4–5
- [CS329Z course site](https://cs329z.stanford.edu/) — official schedule, slides, homework

## Footnotes
[^1]: Vaswani, Ashish, et al. "Attention Is All You Need." NeurIPS 2017 — source of the encoder-decoder transformer architecture and the sequential-operations/complexity table discussed at ~16:17 and ~28:40.
[^2]: Ouyang, Long, et al. "Training language models to follow instructions with human feedback" (InstructGPT). 2022 — the RLHF pipeline (SFT → preference data → reward model → RL) described at ~45:04.
[^3]: Zhang, Alex, et al. "Recursive Language Models." arXiv:2512.24601 — the RLM technique and OOLONG results discussed at ~1:16:08, cited independently in the community-perspective section above with numbers beyond what the lecture itself states.
[^4]: Chroma. "Context Rot: How Increasing Input Tokens Impacts LLM Performance." Technical report, July 2025 — the broader empirical basis for the context-rot claim the lecture illustrates with the OOLONG benchmark at ~1:11:38, independently verified via web research for this note.
[^5]: Schick, Timo, et al. "Toolformer: Language Models Can Teach Themselves to Use Tools." 2023 — referenced for the tool-calling output-parsing discussion at ~1:09:38 and the with/without-tools empirical-evaluation example at ~1:14:50 (also cited in [[Lecture 1 - What Are AI Agents|Lecture 1]]).

## Claude's pick — what I'd flag as most important
- The KV-cache-invalidation mechanics behind "append, don't prepend" (section 10 and section 13) is the single most immediately actionable, non-obvious engineering fact in this lecture — it turns an abstract "be careful with context" warning into a concrete, checkable property of any agent harness you evaluate.
- The context-rot framing — more relevant context can make a model *less* accurate, not just more expensive — is the idea most builders get backwards by default, and the first-principles breakdown above is worth re-reading before designing any agent's context strategy.
- The RLHF-problems list (unreliable preferences, sycophancy incentive, ethically fraught data sourcing) deserves more weight than its brief mention in the lecture — it's a genuine, still-active research and deployment risk, not a solved historical footnote, per the community-perspective section above.

## Related
- Previous: [[Lecture 1 - What Are AI Agents]]
- Next: [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG]]
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
