---
title: "AI Engineering — Cheat Sheet"
tags: [book-notes, ai-engineering, cheat-sheet]
---

# AI Engineering — Cheat Sheet

One-page, dense reference, built incrementally per chapter. Linked from [[AI Engineering - MOC]] (once built) and each chapter note's "Related" section.

## Chapter 1 — Introduction to Building AI Applications with Foundation Models

### Core terms
| Term | One-line definition |
|---|---|
| Token | Basic unit a language model processes — character, word, or word-piece |
| Vocabulary | Full set of tokens a model can use |
| Masked language model | Predicts a token using bidirectional (before + after) context; e.g., BERT |
| Autoregressive language model | Predicts only the next token from preceding context; dominant for generation |
| Self-supervision | Labels inferred automatically from input structure, no manual labeling |
| Foundation model | General-purpose large language or large multimodal model, adaptable to many tasks |
| LMM (large multimodal model) | Generative model spanning more than one data modality |
| CLIP | OpenAI's text-image embedding (non-generative) model, trained via natural language supervision |
| Model as a service | Renting access to a trained model via API instead of hosting your own |
| AI engineering | Building applications on top of existing foundation models |
| Prompt engineering | Adapting model behavior via instructions/context; no weight changes |
| RAG | Supplementing a prompt with retrieved external data |
| Finetuning | Further training (weight updates) of a pre-trained model, done by application developers |
| Pre-training | Training from scratch, random weight initialization |
| Post-training | Same process as finetuning, term used for what model developers do before release |
| TTFT / TPOT | Time to first token / time per output token — latency metrics |
| Crawl-Walk-Run | Microsoft's framework for gradually increasing AI automation / reducing human-in-the-loop |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Adapt a model's behavior with no training data or compute | Prompt engineering ([[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]]; detailed in Ch5) |
| Ground a model's answers in your own documents/database | RAG ([[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]]; detailed in Ch6) |
| Meaningfully change a model's quality/latency/cost profile | Finetuning ([[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]]; detailed in Ch7) |
| Decide whether to build a feature at all | Risk-tier framework (existential / opportunity / hedge) — [[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]] |
| Decide how autonomous an AI feature should be | Crawl-Walk-Run — [[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]] |
| Assess whether a product idea is defensible | Technology/data/distribution moat framework — [[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]] |
| Decide what "good enough" means before shipping | Usefulness threshold (quality/latency/cost metrics) — [[Chapter 1 - Introduction to Building AI Applications with Foundation Models|Ch1]] |

## Chapter 2 — Understanding Foundation Models

### Core terms
| Term | One-line definition |
|---|---|
| Common Crawl / C4 | Raw / cleaned web-crawl datasets widely used for pre-training, both low-quality by default |
| Low-resource language | A language under-represented in training data relative to its speaker population |
| Attention mechanism | Lets a model weigh every prior token's relevance when generating the next token |
| Query / Key / Value | The three vectors attention computes to decide what to attend to and with what content |
| Prefill / Decode | Parallel input-processing phase vs. sequential token-by-token output-generation phase |
| Transformer block | Attention module + MLP module, stacked N times to form a model |
| Mixture-of-experts (MoE) | A sparse architecture where only a subset of "expert" parameters activate per token |
| Scaling law (Chinchilla) | Compute-optimal ratio of ~20 training tokens per model parameter |
| FLOPs vs. FLOP/s | Total compute required for a task vs. a machine's compute throughput per second |
| SFT (supervised finetuning) | Finetuning on (prompt, response) demonstration data to shift completion → conversation |
| RLHF / DPO | Preference finetuning via a trained reward model + RL, or a simpler direct preference-optimization loss |
| Reward model | A model trained to score (prompt, response) pairs by quality/preference |
| Temperature | Divides logits before softmax; higher = more random/creative, lower = more deterministic |
| Top-k / Top-p (nucleus) | Sampling restricted to k highest-probability tokens / smallest set reaching cumulative probability p |
| Test time compute | Spending more inference compute (more samples) to improve output quality |
| Self-delusion / Mismatched knowledge | The two leading hallucination hypotheses (self-generated text treated as fact / SFT teaching unearned confidence) |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Build for a non-English or domain-specific use case | Training data curation — [[Chapter 2 - Understanding Foundation Models|Ch2]]; detailed in Ch8 |
| Decide which model architecture/size fits your constraints | Model architecture and size — [[Chapter 2 - Understanding Foundation Models|Ch2]] |
| Align a model with desired behavior/tone | Post-training (SFT + RLHF/DPO) — [[Chapter 2 - Understanding Foundation Models|Ch2]]; detailed in Ch7 |
| Make outputs more creative vs. more consistent | Temperature/top-p/top-k sampling — [[Chapter 2 - Understanding Foundation Models|Ch2]] |
| Improve quality via extra inference compute | Test time compute / best-of-N — [[Chapter 2 - Understanding Foundation Models|Ch2]] |
| Force a model's output into a specific format | Structured outputs (prompting/post-processing/constrained sampling/finetuning) — [[Chapter 2 - Understanding Foundation Models|Ch2]] |
| Diagnose or mitigate hallucination | Probabilistic nature of AI — [[Chapter 2 - Understanding Foundation Models|Ch2]]; detection in Ch4 |

## Chapter 3 — Evaluation Methodology

### Core terms
| Term | One-line definition |
|---|---|
| Entropy / Cross entropy | Average information per token / how hard a model finds it to predict a dataset |
| Perplexity (PPL) | Exponential of entropy/cross-entropy; measures next-token prediction uncertainty |
| BPC / BPB | Bits-per-character / bits-per-byte — standardized cross-entropy units |
| Functional correctness | Evaluating whether a system actually performs its intended function |
| Pass@k | Fraction of problems solved by at least one of k generated candidates |
| Exact match / Lexical similarity / Semantic similarity | Binary reference match / surface token overlap / meaning-based (embedding) similarity |
| Embedding | A vector capturing the meaning of data; basis of semantic similarity, RAG, dedup |
| Joint/multimodal embedding space | A shared vector space across modalities (CLIP, ULIP, ImageBind) |
| AI as a judge / LLM as a judge | Using an AI model to evaluate another AI model's output |
| Self-bias / Position bias / Verbosity bias | Judge biases toward own outputs / first-seen answer / longer answers |
| Reward model / Reference-based judge / Preference model | Specialized judge types: score one response / compare to reference / pick the better of two |
| Pointwise vs. comparative evaluation | Score each model independently vs. rank from head-to-head match outcomes |
| Elo / Bradley-Terry | Rating algorithms used to rank models from pairwise comparison data |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Gauge a model's raw capability before downstream testing | Perplexity / language modeling metrics — [[Chapter 3 - Evaluation Methodology|Ch3]] |
| Evaluate generated code or SQL automatically | Functional correctness (pass@k) — [[Chapter 3 - Evaluation Methodology|Ch3]] |
| Evaluate open-ended text against references | Lexical or semantic similarity — [[Chapter 3 - Evaluation Methodology|Ch3]] |
| Evaluate output with no reference data available | AI as a judge — [[Chapter 3 - Evaluation Methodology|Ch3]]; pipeline design in Ch4 |
| Decide which of several models is best for you | Comparative evaluation / ranking — [[Chapter 3 - Evaluation Methodology|Ch3]] |
| Detect training-data contamination in a benchmark | Perplexity-based contamination detection — [[Chapter 3 - Evaluation Methodology|Ch3]] |

## Chapter 4 — Evaluate AI Systems

### Core terms
| Term | One-line definition |
|---|---|
| Evaluation-driven development | Defining evaluation criteria before building, mirroring test-driven development |
| Local / Global factual consistency | Checked against explicit context / checked against open world knowledge |
| SelfCheckGPT | Hallucination detection via disagreement across resampled outputs |
| SAFE | Decompose response → self-contained statements → search-verify each |
| IFEval / INFOBench | Instruction-following benchmarks: auto-verifiable format / broader yes-no criteria |
| Open weight / Open model | Weights-only public / weights + training data both public |
| Model distillation | Training a smaller student model to mimic a larger teacher model |
| Evaluation harness | Tooling to run a model against many benchmarks at once |
| Data contamination | Model evaluated on data it was (even unintentionally) trained on |
| Simpson's paradox | Winning every subgroup yet losing in aggregate |
| Bootstrapping (eval sizing) | Resampling an eval set to check if its size gives stable results |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Define what "good" means for a new AI feature | Evaluation criteria / evaluation-driven development — [[Chapter 4 - Evaluate AI Systems|Ch4]] |
| Detect hallucinations against a given context | Local factual consistency / SelfCheckGPT / SAFE — [[Chapter 4 - Evaluate AI Systems|Ch4]] |
| Decide whether to self-host or use an API | Seven-axis build-vs-buy checklist — [[Chapter 4 - Evaluate AI Systems|Ch4]] |
| Shortlist models before deep testing | Public benchmarks / leaderboards (with contamination caveats) — [[Chapter 4 - Evaluate AI Systems|Ch4]] |
| Check if your eval set size is trustworthy | Bootstrapping — [[Chapter 4 - Evaluate AI Systems|Ch4]] |
| Size an eval set to detect a target score difference | Sample-size table (Table 4-7) — [[Chapter 4 - Evaluate AI Systems|Ch4]] |

## Chapter 5 — Prompt Engineering

### Core terms
| Term | One-line definition |
|---|---|
| In-context learning | Teaching a model behavior via prompt examples alone, no weight updates |
| Zero-shot / few-shot | No examples / N examples given in the prompt |
| System prompt / user prompt | Developer-authored task description vs. user-authored task/query |
| Chat template | Model-specific format combining system/user prompts into one input string |
| NIAH (needle in a haystack) | Test for whether a model retrieves information from different prompt positions |
| Prompt decomposition | Splitting a complex task into a chain of simpler, single-purpose prompts |
| CoT (chain-of-thought) | Prompting a model to reason step by step before answering |
| Jailbreaking / prompt injection | Subverting safety features / smuggling malicious instructions into input |
| Indirect prompt injection | Malicious instructions planted in tool outputs rather than direct user input |
| Divergence attack | Forcing repetitive generation until output destabilizes and leaks training data |
| Instruction hierarchy | Priority order (system > user > model output > tool output) resisting injection |
| Violation rate / False refusal rate | % successful attacks / % safe queries wrongly refused — evaluated together |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Reduce ambiguity in a model's output | Clear instructions + examples + output format — [[Chapter 5 - Prompt Engineering|Ch5]] |
| Improve reasoning-heavy task performance | Chain-of-thought / self-critique — [[Chapter 5 - Prompt Engineering|Ch5]] |
| Handle a complex multi-step task | Prompt decomposition — [[Chapter 5 - Prompt Engineering|Ch5]] |
| Test whether a model uses long context well | Needle in a haystack / RULER — [[Chapter 5 - Prompt Engineering|Ch5]] |
| Defend against prompt attacks | Model/prompt/system-level defenses — [[Chapter 5 - Prompt Engineering|Ch5]] |
| Protect against tool-based injection | Instruction hierarchy, isolation, approval gating — [[Chapter 5 - Prompt Engineering|Ch5]] |

## Chapter 6 — RAG and Agents

### Core terms
| Term | One-line definition |
|---|---|
| RAG | Retrieval-augmented generation — retrieve relevant external info, then generate using it |
| Retriever / Generator | The RAG component that fetches context / the component that produces the response |
| Term-based / Embedding-based retrieval | Keyword-match retrieval / meaning-based retrieval via embeddings |
| TF-IDF / BM25 | Classic term-based scoring algorithms combining term frequency and informativeness |
| Vector database / ANN search | A database storing embeddings / approximate nearest-neighbor search for speed at scale |
| Hybrid search / RRF | Combining retrieval methods sequentially or via reciprocal rank fusion |
| Context precision / recall | % of retrieved docs relevant / % of relevant docs retrieved |
| Agent | Anything that perceives its environment and acts upon it via a tool inventory |
| Function calling | The mechanism by which a model invokes a declared tool |
| Plan / Control flow | A roadmap of actions / the order they execute (sequential, parallel, if, for-loop) |
| ReAct / Reflexion | Agent patterns interleaving reasoning+action / splitting evaluation and self-reflection |
| Internal / Short-term / Long-term memory | Trained knowledge / context window / external persisted data |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Give a model query-specific context | RAG — [[Chapter 6 - RAG and Agents|Ch6]] |
| Improve retrieval for exact codes/keywords | Hybrid search (term + embedding) — [[Chapter 6 - RAG and Agents|Ch6]] |
| Handle ambiguous follow-up queries | Query rewriting — [[Chapter 6 - RAG and Agents|Ch6]] |
| Give a model real-world capabilities | Agent tools (knowledge augmentation, capability extension, write actions) — [[Chapter 6 - RAG and Agents|Ch6]] |
| Avoid runaway/fruitless agent execution | Decouple planning from execution — [[Chapter 6 - RAG and Agents|Ch6]] |
| Debug why an agent fails | Agent failure modes (planning/tool/efficiency) — [[Chapter 6 - RAG and Agents|Ch6]] |
| Manage information beyond context length | Memory system (short-term/long-term) — [[Chapter 6 - RAG and Agents|Ch6]] |

## Chapter 7 — Finetuning

### Core terms
| Term | One-line definition |
|---|---|
| Transfer learning | Transferring knowledge from one task to accelerate learning on a related task |
| Trainable / Frozen parameters | Parameters updated during finetuning / kept unchanged |
| Quantization / PTQ / QAT | Reducing bits-per-value / post-training quantization / quantization-aware training |
| Full / Partial finetuning | Updating all parameters / updating only a subset |
| PEFT | Parameter-efficient finetuning — near-full performance with far fewer trainable parameters |
| LoRA | Low-rank adaptation — factorizes a weight update into two small trainable matrices |
| QLoRA | LoRA with the base model quantized to 4-bit (NF4) |
| Model merging vs. ensembling | Combining model parameters directly / combining only model outputs |
| Task vector | A finetuned model minus its base model, capturing that task's "essence" |
| Catastrophic forgetting | Losing earlier-task performance when sequentially finetuned on a new task |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Decide between RAG and finetuning | Information-based vs. behavior-based failure diagnostic — [[Chapter 7 - Finetuning|Ch7]] |
| Reduce finetuning memory footprint | PEFT / LoRA / quantization — [[Chapter 7 - Finetuning|Ch7]] |
| Serve many finetuned variants of one model | Multi-LoRA serving — [[Chapter 7 - Finetuning|Ch7]] |
| Combine multiple models without GPU compute | Model merging (summing/layer stacking/concatenation) — [[Chapter 7 - Finetuning|Ch7]] |
| Avoid catastrophic forgetting across tasks | Parallel finetuning + merging — [[Chapter 7 - Finetuning|Ch7]] |
| Estimate hardware needs before finetuning | Memory math formulas — [[Chapter 7 - Finetuning|Ch7]] |

## Chapter 8 — Dataset Engineering

### Core terms
| Term | One-line definition |
|---|---|
| Data curation (3 criteria) | Data quality, data coverage (diversity), and data quantity |
| Data quality (6 characteristics) | Relevant, aligned, consistent, correctly formatted, sufficiently unique, compliant |
| Ossification | Pre-training freezing weights so they resist adapting to large-scale finetuning data |
| Data augmentation vs. synthesis | Creating new data from real data / generating data mimicking real data's properties |
| Reverse instruction | Generating an instruction for existing high-quality content, not generating the response |
| Back-translation | Translating synthetic output back to the source language to verify fidelity |
| Model collapse | Irreversible degradation from recursively training on uncurated AI-generated data |
| Superficial imitation | A student mimicking a teacher's style without its underlying capability |
| Model distillation | Training a smaller student model to mimic a larger teacher model |
| Deduplication (pairwise/hashing/dim. reduction) | Three technique families for removing duplicate training examples |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Decide if your finetuning data is good enough | Six data quality characteristics — [[Chapter 8 - Dataset Engineering|Ch8]] |
| Estimate how much data you need | Performance-gain curve / data quantity factors — [[Chapter 8 - Dataset Engineering|Ch8]] |
| Generate instruction data without AI hallucination risk | Reverse instruction — [[Chapter 8 - Dataset Engineering|Ch8]] |
| Verify synthetic data quality | Functional correctness / AI judges / heuristic filters — [[Chapter 8 - Dataset Engineering|Ch8]] |
| Avoid model collapse in recursive synthetic data | Mix with real data, verify at each stage — [[Chapter 8 - Dataset Engineering|Ch8]] |
| Remove duplicate training examples | Pairwise / hashing / dimensionality-reduction deduplication — [[Chapter 8 - Dataset Engineering|Ch8]] |

## Chapter 9 — Inference Optimization

### Core terms
| Term | One-line definition |
|---|---|
| Compute-bound / Memory bandwidth-bound | Limited by available computation / limited by data-transfer speed |
| Prefill / Decode | Parallel compute-bound input processing / sequential bandwidth-bound output generation |
| TTFT / TPOT | Time to first token / time per subsequent output token |
| Throughput / Goodput | Tokens or requests per second / requests per second meeting a defined SLO |
| MFU / MBU | Model FLOP/s Utilization / Model Bandwidth Utilization (real efficiency, not raw "busy" time) |
| KV cache | Stored key/value vectors reused across decoding steps to avoid recomputation |
| Speculative decoding | A fast draft model proposes tokens; the target model verifies them in parallel |
| PagedAttention / FlashAttention | vLLM's non-contiguous KV cache blocks / a fused attention computation kernel |
| Static / Dynamic / Continuous batching | Wait-for-full / wait-for-full-or-timeout / return-and-refill-in-flight batching |
| Prompt (prefix/context) caching | Storing and reusing overlapping prompt segments across requests |
| Tensor / Pipeline parallelism | Splitting one operator's tensors across devices / splitting the model into sequential stages |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Diagnose whether a workload is compute- or bandwidth-bound | Roofline analysis — [[Chapter 9 - Inference Optimization|Ch9]] |
| Reduce perceived latency for chat-style apps | TTFT optimization, prefill/decode decoupling — [[Chapter 9 - Inference Optimization|Ch9]] |
| Cut cost for a high-volume inference service | Throughput optimization, batching, prompt caching — [[Chapter 9 - Inference Optimization|Ch9]] |
| Speed up autoregressive generation itself | Speculative/parallel decoding, inference with reference — [[Chapter 9 - Inference Optimization|Ch9]] |
| Fit longer context without blowing up memory | KV cache optimization (attention redesign, PagedAttention) — [[Chapter 9 - Inference Optimization|Ch9]] |
| Serve a model too large for one machine | Tensor or pipeline parallelism — [[Chapter 9 - Inference Optimization|Ch9]] |

## Chapter 10 — AI Engineering Architecture and User Feedback

### Core terms
| Term | One-line definition |
|---|---|
| Input / Output guardrails | Protect against data leaks and bad prompts / catch and handle bad model outputs |
| PII masking/unmasking | Replace sensitive spans with a placeholder before an external call, reverse it after |
| Router | An intent classifier directing queries to the right model, tool, or action |
| Model gateway | A unified interface over multiple models/providers with access control and fallback |
| Exact / Semantic caching | Caching identical-query results / caching results for semantically similar queries |
| Monitoring vs. observability | Tracking outputs with no guaranteed internal insight / instrumenting so internal state is inferable |
| MTTD / MTTR / CFR | Mean time to detection / mean time to response / change failure rate |
| Logs / Traces | Append-only event records / a reconstructed end-to-end request timeline |
| Degenerate feedback loop | Predictions shaping feedback that shapes future predictions, amplifying bias |
| Sycophancy | A model trained on feedback learning to please rather than to be accurate |

### "If you're trying to do X, see technique Y"
| If you're trying to... | See |
|---|---|
| Protect against prompt leaks or bad prompts | Input/output guardrails — [[Chapter 10 - AI Engineering Architecture and User Feedback|Ch10]] |
| Manage multiple models/providers at scale | Model gateway — [[Chapter 10 - AI Engineering Architecture and User Feedback|Ch10]] |
| Reduce latency/cost for repeated queries | Exact or semantic caching — [[Chapter 10 - AI Engineering Architecture and User Feedback|Ch10]] |
| Diagnose a production failure | Metrics → logs → traces — [[Chapter 10 - AI Engineering Architecture and User Feedback|Ch10]] |
| Detect silent system changes over time | Drift detection (prompt/user/model) — [[Chapter 10 - AI Engineering Architecture and User Feedback|Ch10]] |
| Design a feedback collection mechanism | Explicit/implicit feedback design — [[Chapter 10 - AI Engineering Architecture and User Feedback|Ch10]] |

### Chapter coverage note
This cheat sheet currently covers Chapters 1–10. The Epilogue will add entries once written.
