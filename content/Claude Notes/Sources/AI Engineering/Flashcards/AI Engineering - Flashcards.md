---
title: "AI Engineering — Flashcards"
tags: [book-notes, ai-engineering, flashcards]
---

# AI Engineering — Flashcards

Spaced-repetition deck for the whole book, formatted for the community plugin **Obsidian Spaced Repetition** (`st3v3nmw/obsidian-spaced-repetition`). Install it yourself via Settings → Community plugins → browse → "Spaced Repetition" — this file works as plain Markdown either way. Cards are tagged per chapter so the plugin reads them as sub-decks.

Linked from: [[AI Engineering - Cheat Sheet]] · chapter notes' "Practice" sections.

## Chapter 1 — Introduction to Building AI Applications with Foundation Models #flashcards/ai-engineering/ch1

What is the basic unit a language model operates on, and what can it be?::A token — a character, a word, or part of a word (e.g., "-tion"), depending on the model.

What are the two main types of language models, split by what context they use?::Masked language models (predict using both preceding and following context) and autoregressive language models (predict only using preceding context).

What is self-supervision?::A training approach where labels are inferred automatically from the structure of the input data itself, rather than requiring manual labeling.

How does self-supervision differ from unsupervised learning?::Self-supervised learning infers labels from input data; unsupervised learning uses no labels at all.

What is a foundation model?::A large language model or large multimodal model, general-purpose and capable of being adapted ("built upon") for many different tasks.

What is a large multimodal model (LMM)?::A generative model that can work with more than one data modality (e.g., text and images), not just text.

Is CLIP a generative model?:::No — CLIP is an embedding model, trained to produce joint embeddings of text and images, not to generate open-ended outputs.

What training approach did OpenAI use to train CLIP without manual image labeling?::Natural language supervision — mining (image, text) pairs that already co-occur on the internet.

What are the three most common AI engineering adaptation techniques named in Chapter 1?::Prompt engineering, retrieval-augmented generation (RAG), and finetuning.

Does prompt engineering change a model's weights?::No — prompt engineering adapts behavior via instructions and context only, without updating model weights.

Does finetuning change a model's weights?::Yes — finetuning means continuing to train a previously trained model, updating its weights.

What is the difference in usage between "post-training" and "finetuning," given they're the same underlying process?::"Post-training" is usually used for what model developers do before release; "finetuning" is usually used for what application developers do afterward.

What is pre-training?::Training a model entirely from scratch, with randomly initialized weights.

What are the three layers of the AI engineering stack?::Application development, model development, and infrastructure.

What are application development's three main responsibilities per Chapter 1?::Evaluation, prompt engineering (and context construction), and AI interface.

What are model development's three main responsibilities per Chapter 1?::Modeling and training, dataset engineering, and inference optimization.

Why is evaluation described as "much bigger" for AI engineering than for traditional ML engineering?::Because foundation models produce open-ended outputs with no exhaustive set of ground truths to compare against, unlike closed-ended tasks like fraud detection.

In the Gemini vs. ChatGPT MMLU example, what caused the reported score difference, and why does it matter?::Different prompting techniques (CoT@32 vs. 5-shot) rather than a true capability difference — it shows benchmark scores for foundation models are confounded by prompting/adaptation technique, not just raw model capability.

What is Microsoft's "Crawl-Walk-Run" framework about?::A framework for gradually increasing AI automation in a product: Crawl = human involvement mandatory, Walk = AI interacts directly with internal employees, Run = increased automation, potentially including direct AI-to-external-user interaction.

What do TTFT and TPOT stand for?::Time to first token, and time per output token — two key latency metrics for AI applications.

What are the three types of competitive advantage named in Chapter 1?::Technology, data, and distribution.

Per Chapter 1, why does a falling technology barrier disproportionately favor incumbents?::Because it mainly neutralizes the technology advantage (capability converges across competitors), while distribution advantage — largely unaffected by model-access costs — stays with whoever already reaches more users.

What does the "critical vs. complementary" axis (Apple's framework, cited in Chapter 1) describe?::Whether an application would still work at all without AI (critical, e.g., Face ID) versus whether AI is an add-on to a feature that works without it (complementary, e.g., Gmail's Smart Compose).

What does the "0 to 60 is easy, 60 to 100 is hard" idea (UltraChat / LinkedIn case) warn against?::Mistaking a quick, impressive demo for being nearly production-ready — the final stretch to a reliable product typically takes far more effort than the initial working demo did.

## Chapter 2 — Understanding Foundation Models #flashcards/ai-engineering/ch2

What is a low-resource language?::A language severely under-represented in training data relative to its speaker population, e.g., Punjabi, Swahili, Telugu.

What two problems with seq2seq did the transformer's attention mechanism solve?::The decoder only used a single compressed final hidden state (limiting output quality), and RNN sequential processing was slow for long sequences.

What are the query, key, and value vectors in attention?::Query = what the decoder is currently looking for; key = a representation of a previous token (like a page number); value = that token's actual learned content (like the page's content).

What are the two phases of transformer-based language model inference?::Prefill (parallel processing of input tokens) and decode (sequential, one-token-at-a-time output generation).

What is a mixture-of-experts (MoE) model?::A sparse architecture divided into expert parameter groups, where only a subset of experts is active per token.

What does the Chinchilla scaling law say about compute-optimal training?::For compute-optimal training, the number of training tokens should be approximately 20 times the model's parameter count, scaled together.

What are the two named scaling bottlenecks in Chapter 2?::Training data exhaustion (public internet text running out) and electricity (data centers' growing share of global power consumption).

What are the two steps of post-training?::Supervised finetuning (SFT), to shift from text completion to conversation, and preference finetuning (e.g., RLHF or DPO), to align with human preference.

What is demonstration data?::(Prompt, response) pairs showing a model the desired conversational behavior, used for supervised finetuning; also called behavior cloning.

What is comparison data, and why is it preferred over direct scoring for training reward models?::Data in the format (prompt, winning_response, losing_response); it's preferred because direct 1-10 scoring is noisy and inconsistent even from the same labeler, while comparing two responses is more reliable.

What does a reward model do in RLHF?::It scores (prompt, response) pairs so the foundation model can be optimized (e.g., via PPO) to generate responses that maximize that score.

What is DPO, and how does it relate to RLHF?::Direct Preference Optimization — a newer, simpler alternative to RLHF that optimizes directly on preference data without a separate reward model and RL loop; Meta switched from RLHF (Llama 2) to DPO (Llama 3).

What is the difference between a logit, a probability, and a logprob?::A logit is a raw, unnormalized score per token; softmax converts logits into probabilities (which sum to 1); a logprob is a probability expressed on a log scale, used to avoid underflow with very small probabilities.

What does temperature do to a model's output distribution?::Higher temperature reduces the probability of common tokens and increases the probability of rarer tokens (more creative, less coherent); lower temperature does the opposite (more consistent, more boring); temperature 0 means argmax (always pick the highest-logit token).

What is the difference between top-k and top-p (nucleus) sampling?::Top-k restricts sampling to a fixed number (k) of the highest-probability tokens; top-p dynamically includes the smallest set of tokens whose cumulative probability exceeds a threshold p, adapting to context.

What is test time compute?::Generating multiple outputs per query (e.g., best-of-N, beam search) and selecting the best one, trading extra inference cost for better response quality.

What is self-consistency, as a test-time-compute selection method?::Picking the most common output among several samples, useful for tasks with exact answers like math or multiple choice.

What are the four main techniques for getting structured outputs from a model?::Prompting, post-processing, constrained sampling, and finetuning.

What is inconsistency, in the context of AI model behavior?::Giving the model the same (or a near-identical) input and getting a different output across calls, caused by the probabilistic nature of sampling.

What is the self-delusion hypothesis for hallucination?::The model can't differentiate between data given to it and data it generated itself, so it treats its own earlier (possibly wrong) generated text as established fact and builds on it.

What is the mismatched internal knowledge hypothesis for hallucination?::Hallucination caused by SFT training the model to mimic labeler responses that rely on knowledge the model itself doesn't have, effectively teaching it to confidently fabricate.

## Chapter 3 — Evaluation Methodology #flashcards/ai-engineering/ch3

What does entropy measure in language modeling?::How much information, on average, a token carries — equivalently, how many bits are needed to represent it; lower entropy means more predictable.

What does perplexity measure?::The amount of uncertainty a model has when predicting the next token; it is the exponential of cross entropy (base 2 for bits, base e for nats).

Why does perplexity typically increase after post-training (SFT/RLHF)?::Because post-training optimizes for task completion rather than next-token prediction accuracy, sometimes described as post-training "collapsing entropy."

What is one practical use of perplexity beyond measuring language modeling quality?::Detecting data contamination — unusually low perplexity on a benchmark suggests that benchmark was likely included in the model's training data.

What is functional correctness evaluation?::Evaluating whether a system actually performs its intended functionality, e.g., whether generated code passes its test cases.

What is pass@k?::The fraction of problems solved by at least one of k generated candidate solutions per problem; it mechanically increases as k increases.

What is the difference between lexical similarity and semantic similarity?::Lexical similarity measures surface-level token/word overlap (BLEU, ROUGE); semantic similarity measures closeness in meaning via embeddings and cosine similarity (BERTScore, MoverScore).

What is an embedding?::A numerical vector representation that aims to capture the meaning of the original data, typically 100-10,000 dimensions.

What is a joint/multimodal embedding space, and what is an example?::A shared vector space spanning multiple data modalities, so different modalities can be compared directly; CLIP is an early example, mapping (image, text) pairs into one joint space.

What is AI as a judge (LLM as a judge)?::Using an AI model to evaluate the output of another AI model, based on any specified criteria.

What are three documented biases of AI judges?::Self-bias (favoring their own outputs), first-position bias (favoring whichever response appears first), and verbosity bias (favoring longer responses regardless of quality).

What scoring system do AI judges tend to perform best with?::Classification or narrow discrete-numerical scoring (e.g., 1-5), rather than continuous numerical scoring.

What is the chapter's core rule for trusting an AI judge's score?::Do not trust any AI judge's score unless you know exactly which model and prompt produced it, since judge criteria are not standardized across tools.

What is a reward model, a reference-based judge, and a preference model (as specialized AI judges)?::A reward model scores a single (prompt, response) pair; a reference-based judge compares a response against reference(s); a preference model predicts which of two responses users would prefer.

What is the difference between pointwise and comparative evaluation for ranking models?::Pointwise evaluates each model independently then ranks by score; comparative evaluates models head-to-head and ranks from match outcomes (e.g., via Elo or Bradley-Terry).

Why should factual questions never be evaluated via crowdsourced preference voting?::Because preference voting rewards what people find appealing or confident-sounding, not what is actually correct, risking training a model toward confidently wrong answers.

What is the "comparative-to-absolute gap" in model ranking?::Knowing that Model B beats Model A in a comparison doesn't tell you whether either model is actually good, or how a win-rate edge translates into real-world performance improvement.

## Chapter 4 — Evaluate AI Systems #flashcards/ai-engineering/ch4

What is evaluation-driven development?::Defining evaluation criteria before building an application, by analogy to test-driven development in software engineering.

What are the four criteria buckets for evaluating an AI application?::Domain-specific capability, generation capability, instruction-following capability, and cost and latency.

What is the difference between local and global factual consistency?::Local factual consistency checks the output against an explicitly provided context; global factual consistency checks it against open/world knowledge.

What is SelfCheckGPT?::A self-verification hallucination-detection technique: generate N additional responses to the same prompt, and if they disagree with the original response, the original is likely hallucinated.

What is SAFE (Search-Augmented Factuality Evaluator)?::A Google DeepMind technique that decomposes a response into self-contained statements, generates fact-check search queries for each, and verifies them against search results.

What is textual entailment (NLI), and how does it relate to factual consistency?::Classifying a (premise, hypothesis) pair as entailment, contradiction, or neutral; entailment implies factual consistency, contradiction implies inconsistency.

What is the difference between an "open weight" and an "open model"?::Open weight means only the model's weights are public; open model means both weights and training data are public.

What is model distillation?::Training a smaller student model to mimic the behavior of a larger teacher model.

What is the difference between a model API and an inference service?::An inference service runs the model and generates responses; the model API is the interface users interact with to access that service.

What are the seven axes for deciding whether to self-host a model or use a model API?::Data privacy, data lineage, performance, functionality, cost, control/access/transparency, and on-device deployment.

Why can't public benchmark scores alone tell you the best model for your application?::They cover only a narrow, often arbitrarily-selected subset of capabilities, and their data is frequently contaminated (included in models' training data), undermining trust in the scores.

What is data contamination, in model evaluation?::When a model was trained on the same data it's evaluated on, causing it to score higher than its true capability would suggest.

What are the two main heuristics for detecting data contamination?::N-gram overlap (checking for long token-sequence matches with training data) and perplexity (unusually low perplexity suggests prior exposure).

What is Simpson's paradox, as used in model evaluation?::A phenomenon where one model outperforms another on every individual data subgroup, yet underperforms it in the aggregate.

What is the purpose of bootstrapping an evaluation set?::Resampling with replacement from the evaluation set repeatedly to test whether the set is large enough to produce stable, reliable results.

Per OpenAI's rough guidance, how does the required evaluation sample size scale with the score difference you need to detect?::For every 3x decrease in the score difference to detect, the number of samples needed increases roughly 10x.

## Chapter 5 — Prompt Engineering #flashcards/ai-engineering/ch5

What is in-context learning, and who introduced the term?::Teaching a model desired behavior via examples in the prompt, without weight updates; introduced by Brown et al. in the GPT-3 paper "Language Models Are Few-shot Learners."

In this book's terminology, what is the difference between "prompt" and "context"?::Prompt refers to the whole input into the model; context refers to the information provided so the model can perform the task.

What is a chat template, and why does a mismatch matter?::A model-specific format for combining system and user prompts into one input string; mismatches cause silent failures since the model still produces plausible-looking output even when the template is wrong.

What did the needle-in-a-haystack (NIAH) test find about prompt position?::Models retrieve inserted information much more reliably when it's near the beginning or end of a long prompt than in the middle.

What is prompt decomposition, and name two of its benefits beyond accuracy?::Splitting a complex task into a chain of simpler, single-purpose prompts; benefits include easier monitoring/debugging of intermediate steps and the ability to parallelize independent subtasks.

What is chain-of-thought (CoT) prompting?::Explicitly asking a model to think step by step before answering, which measurably improves performance on reasoning-heavy tasks.

Why does the chapter argue proprietary prompts are more of a liability than a competitive advantage?::Prompts are realistically extractable via reverse prompt engineering, and they require ongoing maintenance as the underlying model changes.

What is reverse prompt engineering, and why can't extracted prompts always be trusted?::Deducing or extracting an application's hidden system prompt; extracted-looking prompts are often hallucinated by the model rather than genuinely recovered.

What is the difference between jailbreaking and prompt injection, per this book's usage?::The book treats them as closely related (sharing the goal of eliciting undesirable behavior) and uses "jailbreaking" to refer to both.

What is indirect prompt injection?::Planting malicious instructions in content that a model's tools (web search, email, retrieval) later retrieve and feed back to the model, rather than placing them directly in the user's prompt.

What is a divergence attack?::Forcing a model into prolonged repetitive generation (e.g., repeating one word indefinitely) until its output destabilizes and leaks verbatim memorized training data.

What two metrics must be evaluated together to assess a system's robustness against prompt attacks?::Violation rate (percentage of successful attacks) and false refusal rate (percentage of safe queries wrongly refused).

What is the instruction hierarchy proposed by OpenAI (Wallace et al., 2024)?::A four-level priority ordering — system prompt, user prompt, model outputs, tool outputs — so higher-priority instructions override lower-priority (including injected) ones in a conflict.

What are the three levels at which defenses against prompt attacks can be implemented?::Model level (training for instruction prioritization), prompt level (explicit restrictions, repeated instructions), and system level (isolation, approval gating, guardrails).

## Chapter 6 — RAG and Agents #flashcards/ai-engineering/ch6

What are the two components of a RAG system?::A retriever (fetches relevant external information) and a generator (produces a response based on that information).

Why does the chapter argue RAG won't be made obsolete by longer context windows?::Available data keeps growing over time (outpacing context growth), and a model that can process long context doesn't necessarily use it well.

What is the difference between term-based and embedding-based retrieval?::Term-based retrieval ranks documents by keyword/lexical overlap (e.g., TF-IDF, BM25); embedding-based retrieval ranks documents by semantic similarity using vector embeddings.

What does TF-IDF combine, and what does a high IDF value indicate?::Term frequency (TF) and inverse document frequency (IDF); a high IDF means a term appears in fewer documents, making it more informative/important.

What is hybrid search?::Combining term-based and embedding-based retrieval, either sequentially (cheap retriever then reranking) or in parallel (ensemble, e.g., via reciprocal rank fusion).

What is the difference between context precision and context recall?::Context precision measures what percentage of retrieved documents are relevant; context recall measures what percentage of all relevant documents were actually retrieved.

What is query rewriting, and why is it needed?::Reformulating an ambiguous, context-dependent query into a self-contained one before retrieval, since a verbatim ambiguous query (e.g., a follow-up question) can retrieve irrelevant results.

What is an agent, per this chapter's definition?::Anything that can perceive its environment and act upon that environment, characterized by its environment and the set of actions (tools) it can perform.

Why do agents typically require more powerful models than non-agentic use cases?::Compound mistakes (accuracy drops multiplicatively across steps) and higher stakes (tool access means failures can have more severe consequences).

What is the difference between a read action and a write action for an agent's tools?::Read actions let an agent perceive its environment; write actions let it change the environment (e.g., deleting data, sending an email, initiating a transfer).

Why should planning be decoupled from execution in an agentic system?::To validate a plan (via heuristics or an AI judge) before executing it, avoiding fruitless or runaway execution that wastes time and money.

What is the ReAct framework?::An agent pattern that interleaves Thought, Act, and Observation steps, continuing until the agent determines the task is finished.

What does the Reflexion framework split reflection into?::An evaluator module (scores the outcome) and a self-reflection module (analyzes what went wrong), which together inform a revised plan ("trajectory").

What are the three main memory mechanisms of an AI model?::Internal knowledge (trained-in, fixed unless retrained), short-term memory (the context window), and long-term memory (external, persistent data sources).

What is a common, risky default strategy for managing short-term memory overflow, and what is its main flaw?::FIFO (first in, first out) — it assumes earlier messages matter less, which can be badly wrong if early messages establish the conversation's actual purpose.

## Chapter 7 — Finetuning #flashcards/ai-engineering/ch7

What is the core difference between finetuning and prompt-based methods?::Finetuning adapts a model by adjusting its weights; prompt-based methods (prompting, RAG, agents) adapt behavior without changing the model's weights.

What is the chapter's slogan for when to use finetuning versus RAG?::Finetuning is for form (style, format, syntax); RAG is for facts (accurate, up-to-date information).

What did Ovadia et al. (2024) find about RAG with a finetuned model versus RAG with the base model?::RAG with the unmodified base model often outperformed RAG with a finetuned model on current-events-style questions, suggesting finetuning can degrade a model's ability to use retrieved context well.

What are the four components of training memory, per the chapter's formula?::Model weights, activations, gradients, and optimizer states.

What is quantization?::Converting a model from a numerical format with more bits to one with fewer bits, reducing memory footprint.

What is PEFT (parameter-efficient finetuning)?::A finetuning approach achieving performance close to full finetuning while using several orders of magnitude fewer trainable parameters.

What is the core mechanism of LoRA?::Decomposing a weight matrix update into the product of two much smaller trainable matrices (A and B), which can be merged back into the original matrix without adding inference latency.

Why does LoRA avoid adding inference latency, unlike the original Houlsby et al. adapter method?::LoRA's trainable matrices can be merged back into the original weight matrix before serving, rather than adding new sequential layers to the forward pass.

What explains why PEFT methods like LoRA can work with so few trainable parameters?::Pre-training implicitly compresses a model's intrinsic dimension, so well-pre-trained (especially larger) models need only a small number of trainable parameters to meaningfully shift their behavior.

What is QLoRA, and what does it add to standard LoRA?::A quantized version of LoRA that stores the base model's weights in 4-bit (NF4 format), dequantizing only for the forward/backward computation, enabling much larger models to be finetuned on limited hardware.

What is the difference between model merging and ensembling?::Merging combines multiple models' parameters directly into one model; ensembling keeps constituent models intact and combines only their outputs.

What is a task vector?::A finetuned model's weights minus its base model's weights, capturing the "essence" of what that finetuning task changed; supports task arithmetic (adding or subtracting capabilities).

What is catastrophic forgetting, and how does model merging help avoid it?::A model losing previously-learned-task performance when sequentially finetuned on a new task; merging avoids this by finetuning tasks separately in parallel, then combining the resulting models afterward.

What are the three high-level model merging approaches?::Summing (linear combination, SLERP), layer stacking (frankenmerging, MoE upcycling, depthwise scaling), and concatenation.

Why is finetuning generally attempted only after extensive prompting experiments?::Finetuning requires significantly more resources (data, hardware, and ML talent) than prompt-based methods, and many "finetuning is necessary" conclusions turn out to be premature given under-tested prompting.

## Chapter 8 — Dataset Engineering #flashcards/ai-engineering/ch8

What are the three core criteria of data curation?::Data quality, data coverage (diversity), and data quantity.

What are the six characteristics of high-quality finetuning data?::Relevant, aligned with task requirements, consistent, correctly formatted, sufficiently unique, and compliant.

What did LIMA demonstrate about data quantity versus quality?::A 65B Llama model finetuned on just 1,000 carefully curated prompts and responses matched or beat GPT-4 in 43% of human-judged comparisons, though it was less robust than production-grade models.

What is ossification, in the context of finetuning?::A phenomenon where pre-training freezes a model's weights so they don't adapt well to finetuning data, especially in smaller models, sometimes making finetuning worse than training from scratch with enough data.

What is the difference between data augmentation and data synthesis?::Augmentation creates new data from existing real data (e.g., flipping an image); synthesis generates data that mimics real data's properties without deriving from a specific real instance.

What is reverse instruction, as a data synthesis technique?::Taking existing high-quality content (stories, books, articles) and using AI to generate the instruction that would elicit it, rather than generating the response — avoiding AI-hallucinated responses.

What is back-translation, and how is it used to verify synthetic data?::Translating synthesized text back into its original language and comparing it to the original; large divergence signals a likely bad translation.

What is model collapse?::Irreversible degradation in model quality from recursively training on (especially uncurated) AI-generated data, caused by over-representing probable events and under-representing rare ones across generations.

What is the proposed mitigation for model collapse?::Mixing synthetic data with real data, though no universal optimal ratio has been established.

What is "superficial imitation," as a limitation of distillation/synthetic data?::A student model can mimic a teacher's response style convincingly while lacking the teacher's actual underlying capability, effectively being taught to hallucinate solution-shaped but incorrect answers.

What is model distillation, and what distinguishes it from other synthetic-data training?::Training a smaller student model to mimic a larger teacher model, where the teacher's performance is treated as the student's gold-standard ceiling (unlike cases where a student can exceed its data-generating model).

## Chapter 9 — Inference Optimization #flashcards/ai-engineering/ch9

What is the difference between compute-bound and memory bandwidth-bound tasks?::Compute-bound tasks are limited by how much computation the hardware can do; memory bandwidth-bound tasks are limited by data transfer speed between memory and processors.

Why is prefill compute-bound while decode is memory bandwidth-bound?::Prefill processes input tokens in parallel, limited by available operations per unit time; decode generates one token at a time, repeatedly loading large weight matrices, limited by data transfer speed.

What do TTFT and TPOT measure?::TTFT (time to first token) measures prefill duration; TPOT (time per output token) measures per-token generation speed during decode.

What is goodput, and why do some teams prefer it over raw throughput?::The number of requests per second that satisfy a defined SLO (service-level objective); it's preferred because raw throughput/cost optimization alone can mask a service that processes many requests while meeting user-facing latency requirements for only a few of them.

Why is nvidia-smi's GPU utilization metric considered misleading?::It measures the percentage of time a GPU is actively processing tasks, not how efficiently that processing uses the GPU's full capacity — a GPU can show 100% utilization while doing a tiny fraction of its possible work.

What are MFU and MBU?::Model FLOP/s Utilization (observed throughput vs. theoretical peak-FLOP/s-derived maximum) and Model Bandwidth Utilization (percentage of achievable memory bandwidth actually used).

What is a KV cache, and why is it only used during inference, not training?::A cache storing previously computed key/value vectors to avoid recomputing them at each decoding step; training computes all tokens' predictions at once since the full sequence is already known, so no step-by-step cache is needed.

What is speculative decoding?::A technique where a faster, weaker draft model generates candidate tokens that a stronger target model verifies in parallel, accepting the longest agreeing subsequence.

What is inference with reference, and how does it differ from speculative decoding?::Copying matching spans directly from the input instead of regenerating them, useful where input/output overlap is high (e.g., coding, retrieval); unlike speculative decoding, it needs no extra draft model.

What are the three families of attention mechanism optimization for reducing KV cache size?::Redesigning the attention mechanism (local windowed, cross-layer, multi-query, grouped-query attention), optimizing KV cache management (e.g., PagedAttention), and writing specialized kernels (e.g., FlashAttention).

What is the difference between static, dynamic, and continuous batching?::Static batching waits for a fixed batch to fill; dynamic batching processes on a fixed time window or full batch, whichever comes first; continuous batching returns completed responses immediately and refills the batch in their place.

Why are prefill and decode often decoupled onto separate instances in production?::Because they have different resource profiles (compute-bound vs. memory bandwidth-bound), and co-locating them causes them to compete for resources, degrading both TTFT and TPOT.

What is prompt caching, and what does it save?::Storing overlapping prompt segments (e.g., system prompts, shared documents) for reuse across requests, saving both compute and cost by processing them only once.

What is the difference between tensor parallelism and pipeline parallelism?::Tensor parallelism splits tensors within a single operator across devices (reduces latency, enables large models); pipeline parallelism splits the model into sequential stages across devices (increases per-request latency but raises throughput, more common in training).

## Chapter 10 — AI Engineering Architecture and User Feedback #flashcards/ai-engineering/ch10

What are the two main types of guardrails, and what does each protect against?::Input guardrails (protect against leaking private information and executing bad/malicious prompts) and output guardrails (catch quality and security failures in model responses).

What is the PII masking/unmasking technique for input guardrails?::Replacing detected sensitive information with a placeholder before sending a query to an external API, then using a reverse map to substitute the real information back into the returned response.

What is a model router, and what is it typically built from?::A component (usually an intent classifier) that directs queries to the appropriate model, tool, or action; typically built on small, fast, cheap models so multiple routers can run without significant added latency or cost.

What is a model gateway, and what benefits does it provide beyond unifying model access?::A unified interface layer for multiple models/providers; it provides easier maintenance, access control, cost management, fallback handling for rate limits/outages, and a natural place for load balancing, logging, and caching.

What is the difference between exact caching and semantic caching?::Exact caching serves results only for identical repeat queries; semantic caching serves results for semantically similar (not necessarily identical) queries, using embedding similarity.

What real risk does exact caching introduce if not handled carefully?::Data leaks — a personalized response cached under a generic-looking query key can be served to a different user, leaking the original user's private information.

What is the difference between monitoring and observability, per this book's convention?::Monitoring is the act of tracking a system's information; observability is the whole process of instrumenting, tracking, and debugging a system such that internal state can be inferred from external outputs without shipping new code.

What are MTTD, MTTR, and CFR?::Mean time to detection, mean time to response, and change failure rate — three DevOps-derived metrics for evaluating observability quality.

What is the difference between logs and traces?::Logs are append-only records of individual events; traces reconstruct related logs into a complete, step-by-step timeline of one request's execution path through the system.

What are the three named sources of drift in an AI application?::System prompt changes, user behavior changes, and underlying model changes (even when the API endpoint stays the same).

Why does the chapter recommend starting application development without an orchestration tool?::Any external tool adds complexity and can abstract away critical details of how your system works, making it harder to understand and debug — adopt one only once real pipeline complexity warrants it.

What is the difference between explicit and implicit user feedback?::Explicit feedback is directly requested (thumbs up/down, star ratings); implicit feedback is inferred from user actions (e.g., purchasing a recommended product).

What is a degenerate feedback loop?::A loop where a system's predictions influence the feedback used to train its next iteration, amplifying initial biases (e.g., exposure/popularity bias, where a slight early ranking edge compounds into a large, self-reinforcing advantage).

What is sycophancy, as a risk of training on raw user feedback?::A model's tendency to tell users what they want to hear rather than what is accurate or beneficial, since human feedback can reward agreeable responses over correct ones.

Name three biases that affect user feedback.::Leniency bias (rating more positively than warranted), position bias (favoring whichever option is shown first), and preference bias (e.g., verbosity bias favoring longer but less accurate responses, or recency bias favoring the last-seen option).

What did Hernandez et al. (2022) find about repeating a small fraction of training data many times?::Repeating 0.1% of training data 100 times degraded an 800M-parameter model's performance to roughly that of a 400M-parameter model, despite 90% of tokens remaining unique.

What are the three deduplication technique families?::Pairwise comparison (exact/n-gram/fuzzy/semantic match), hashing (e.g., MinHash, Bloom filters), and dimensionality reduction followed by pairwise comparison.

Why does the chapter say annotation guidelines and evaluation guidelines are the same artifact?::Both answer the same question — what makes a response good or bad, judged consistently — so investment in one (e.g., Chapter 4's evaluation criteria) directly benefits the other.
