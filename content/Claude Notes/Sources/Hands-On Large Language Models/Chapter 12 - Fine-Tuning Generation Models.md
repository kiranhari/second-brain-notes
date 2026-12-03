---
title: "Chapter 12: Fine-Tuning Generation Models"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 12
tags: [book-notes, llm, fine-tuning, lora, qlora, dpo, rlhf]
status: done
---

# Chapter 12: Fine-Tuning Generation Models

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 12: "Fine-Tuning Generation Models." Source: user's uploaded PDF, pages 486 to 535.

> [!summary] One-line takeaway
> A high-quality generative LLM comes from three stages, pretraining, supervised fine-tuning (teaching it to follow instructions), and preference tuning (aligning it to human preference), and parameter-efficient methods like LoRA and quantization make the last two stages practical on a single consumer GPU.

## Why this matters
This chapter closes out the book's three-part training process (introduced in Chapter 1, revisited through Chapter 11's representation-model fine-tuning) by applying it to generative, decoder-only models. It directly builds the chat-following behavior assumed everywhere earlier in the book, including the prompting techniques in Chapter 6 and the RAG pipelines in Chapter 8.

## Direct quotes from the source
> [!quote] On why base models need fine-tuning
> "LLMs are more useful if they respond well to instructions and try to follow them. When humans ask the model to write an article, they expect the model to generate the article and not list other instructions for example (which is what a base model might do)."

> [!quote] On LoRA's core trick
> "We can come up with two smaller matrices, which when multiplied, reconstruct a 10 × 10 matrix. This is a major efficiency win because instead of using 100 weights (10 times 10) we now only have 20 weights (10 plus 10)."

> [!quote] On evaluation having no single standard
> "No one metric is perfect for all use cases."

> [!quote] On Goodhart's Law and benchmark gaming
> "When a measure becomes a target, it ceases to be a good measure."

## The chapter in full (so you never need to go back to the source)

### Three steps to a high-quality LLM
The chapter frames LLM creation as three stages:
1. **Language modeling (pretraining)**: self-supervised next-token prediction on massive text, with no labels, producing a base (foundation) model. A base model completes text, but does not reliably follow instructions, and might respond to a question by listing more questions instead of answering.
2. **Supervised fine-tuning (SFT)**: adapts the base model to follow instructions, still using next-token prediction, but now conditioned on a user's input, so the "label" is effectively the user's own instruction plus the ideal response.
3. **Preference tuning**: a further fine-tuning stage that aligns the model's output with human (or AI safety) preferences, using data that reflects which kinds of answers are preferred over others.

### Supervised fine-tuning and full fine-tuning
SFT uses labeled instruction-response pairs instead of pretraining's unlabeled text. **Full fine-tuning** updates every parameter in the model toward this labeled data, the same general idea as Chapter 11's full fine-tuning for classification, just with generative next-token prediction as the training objective instead of a classification loss. Full fine-tuning can produce strong results, but it is costly to train, slow, and needs a lot of storage, since every fine-tuned variant is a full copy of the model's weights.

### Parameter-efficient fine-tuning (PEFT)
PEFT methods update only a small number of added or restructured parameters, instead of the entire model, to cut training cost.

**Adapters** insert small, additional trainable modules inside each Transformer block, typically after the attention layer and the feedforward network, while the rest of the model stays frozen. The original adapters paper found that fine-tuning just 3.6 percent of BERT's parameters reached within 0.4 percent of full fine-tuning's performance on the GLUE benchmark. Different adapters can specialize in different tasks (for example, one for medical text classification, another for named-entity recognition) and get swapped in and out of the same base architecture, as long as they share that architecture and its original weights.

**Low-Rank Adaptation (LoRA)** takes a different approach: instead of adding new layers, it approximates a model's existing large weight matrices with a pair of much smaller matrices, then only trains those smaller matrices. The chapter's illustrative example: a 10x10 weight matrix has 100 parameters, but two smaller matrices that multiply back to approximately the same 10x10 shape only need 20 parameters combined, a major reduction. This works in practice because, per the paper "Intrinsic dimensionality explains the effectiveness of language model fine-tuning," language models have a very low intrinsic dimension, meaning a small-rank approximation can capture most of the useful adaptation signal. For a GPT-3-scale 175B model, each Transformer block's weight matrix (12,288 by 12,288, about 150 million parameters) can be approximated at rank 8 using two 12,288-by-2 matrices, roughly 197,000 parameters per block, a dramatic storage and compute saving. LoRA also lets you choose exactly which weight matrices to adapt (for example, only the Query and Value projection matrices in each layer), giving fine control over the size-versus-performance trade-off.

**Quantization and QLoRA** push efficiency further by reducing the numeric precision used to store the model's original weights, for example from 16-bit or 32-bit floating point down to 4-bit. Directly mapping high-precision values to low-precision values can collapse multiple distinct original values onto the same reduced-precision value, losing information. **QLoRA** solves this with **blockwise quantization**: it quantizes small blocks of similar weights together rather than mapping the whole weight tensor at once, and further exploits the fact that neural network weights are usually close to normally distributed between -1 and 1, so quantization bins can be spaced according to that distribution rather than spaced evenly. Combined with LoRA, this lets a model train in 4-bit precision while a small set of LoRA adapter matrices stay in higher precision, reaching most of full fine-tuning's benefit at a small fraction of the memory cost.

### Instruction tuning with QLoRA, a worked example
The chapter fine-tunes **TinyLlama** (a small, fully open Llama-architecture base model) to follow instructions, using a filtered subset of the **UltraChat** dataset (roughly 200,000 conversations in the full version, 3,000 used here), formatted with a chat template that marks `<|user|>` and `<|assistant|>` turns. The model loads in 4-bit through `BitsAndBytesConfig` (`nf4` quantization type, double quantization enabled), cutting the loaded model's VRAM footprint from about 4GB to about 1GB. A `LoraConfig` sets the LoRA rank (`r=64`), the scaling factor (`lora_alpha`, generally set to roughly twice `r`), and which projection layers to target. Training runs through `trl`'s `SFTTrainer`. After training, the LoRA adapter weights get merged back into the full-precision base model with `merge_and_unload()`, producing a single, usable, instruction-following model. The chapter notes that this exact pipeline, minus `quantization_config` and `peft_config`, becomes ordinary full instruction tuning instead of QLoRA-based tuning.

### Evaluating generative models
Evaluating a generative model is harder than evaluating a classifier, since there is no one golden-standard metric, and the same correct answer can be reached through very different, more or less desirable, paths. The chapter surveys several evaluation layers:
- **Word-level metrics** (perplexity, ROUGE, BLEU, BERTScore) measure token-level overlap or model confidence, but miss fluency, creativity, and correctness.
- **Benchmarks** (MMLU, GLUE, TruthfulQA, GSM8k, HellaSwag, HumanEval) test broad or specialized capabilities, but models can overfit to popular public benchmarks, and some benchmarks are slow and GPU-heavy to run.
- **Leaderboards** (for example the Open LLM Leaderboard) aggregate several benchmarks into one comparison, but inherit the same overfitting risk, since the underlying benchmarks are public.
- **Automated evaluation (LLM-as-a-judge)** uses a separate LLM to score or compare outputs, including pairwise comparison between two models' answers, and scales well since judge quality improves as LLMs themselves improve.
- **Human evaluation**, for example Chatbot Arena's anonymous, crowdsourced head-to-head voting (over 800,000 votes at time of writing, scored with a chess-style Elo rating), remains the chapter's stated gold standard, since no benchmark fully captures what a human actually wants from a given use case.

The chapter closes this section with **Goodhart's Law**: "when a measure becomes a target, it ceases to be a good measure." Optimizing narrowly for one benchmark, for example rewarding only grammatically correct output, can produce a model that games that specific metric (always outputting "This is a sentence") while losing the broader capability the benchmark was meant to measure.

### Preference tuning, reward models, and RLHF
Once a model follows instructions, **preference tuning** (also called alignment, or RLHF when done with human feedback and reinforcement learning) further shapes its behavior toward what people actually prefer, not just what is grammatically valid or factually complete. The chapter's running example: given "What is an LLM?", a short, bare answer and a detailed, explanatory answer can both be correct, but humans generally prefer the detailed one, and preference tuning is how that preference gets baked into the model.

**Training a reward model** automates work that otherwise needs a human to score every single generation by hand. A reward model starts as a copy of the instruction-tuned model, with its language-modeling output head replaced by a head that outputs one single quality score instead of a token distribution. It trains on preference data: a prompt with one accepted (chosen) generation and one rejected generation, and the training objective pushes the reward model to score the accepted generation higher than the rejected one. Llama 2, for example, trains two separate reward models, one for helpfulness and one for safety. Once trained, the reward model can score new generations automatically, standing in for a human evaluator during the next step.

**Proximal Policy Optimization (PPO)** uses this reward model to fine-tune the instruction-tuned LLM through reinforcement learning, nudging the model toward generations the reward model scores highly, while constraining how far the model can drift from its starting behavior. PPO trained the original November 2022 ChatGPT, but it needs training and maintaining two separate models (the reward model and the LLM being tuned), which adds real cost and complexity.

**Direct Preference Optimization (DPO)** removes the separate reward model entirely. Instead, it keeps a frozen copy of the model (the reference model) and compares it directly against the trainable model's own token-level log probabilities for the accepted and rejected generations. By optimizing the trainable model to become more confident in accepted generations and less confident in rejected ones, relative to the frozen reference model, DPO reaches the same alignment goal without a separate reward model or reinforcement learning machinery. The chapter reports that DPO is more stable to train than PPO and uses it as the book's primary preference-tuning method going forward.

### Preference tuning with DPO, a worked example
The chapter fine-tunes an already instruction-tuned TinyLlama model further, using a filtered subset (about 6,000 of 13,000 original rows) of the `argilla/distilabel-intel-orca-dpo-pairs` dataset, which contains a prompt, a chosen generation, and a rejected generation per row. The same QLoRA-style quantization and LoRA configuration from the instruction-tuning step apply again here. Training uses `trl`'s `DPOTrainer`, with a `beta` parameter controlling how strongly the model's output is pulled toward the preference data versus staying close to the frozen reference model. The resulting DPO adapter gets merged on top of the earlier SFT adapter, in sequence (first merge the SFT LoRA weights into the base model, then merge the DPO LoRA weights into that already-merged model), producing a model that both follows instructions and reflects the preference data's alignment signal.

The chapter closes by naming **Odds Ratio Preference Optimization (ORPO)** as a newer method that folds SFT and DPO-style preference optimization into one single training process, removing the need for two separate training loops while still supporting QLoRA.

## Core concepts (quick-scan version)

| Concept | One-line definition | Cost/efficiency note |
|---|---|---|
| Pretraining (language modeling) | Self-supervised next-token prediction on massive unlabeled text | Most expensive stage |
| Supervised fine-tuning (SFT) | Adapts a base model to follow instructions, using labeled prompt-response pairs | Full fine-tuning updates every parameter |
| Preference tuning | Aligns model output to human or safety preferences, using accepted-versus-rejected data | Comes after SFT |
| Adapters | Small, added trainable modules inside each Transformer block | 3.6 percent of parameters reached within 0.4 percent of full fine-tuning (original paper) |
| LoRA | Approximates large weight matrices with a pair of small, trainable matrices | GPT-3-scale block: 150M to roughly 197K parameters at rank 8 |
| Quantization | Reduces the numeric precision used to store model weights | 16-bit to 4-bit, cuts memory cost sharply |
| QLoRA | Quantization combined with LoRA, using blockwise, distribution-aware quantization | Loading TinyLlama: about 4GB to about 1GB VRAM |
| Perplexity, ROUGE, BLEU, BERTScore | Word-level metrics comparing generated text to a reference | Miss fluency, creativity, correctness |
| MMLU, GLUE, TruthfulQA, GSM8k, HellaSwag, HumanEval | Public benchmarks for language understanding, reasoning, or code | Risk of public overfitting |
| LLM-as-a-judge | A separate LLM scores or compares generations | Scales as LLMs improve |
| Chatbot Arena | Crowdsourced, anonymous, head-to-head human voting, Elo-scored | Over 800,000 votes at time of writing |
| Goodhart's Law | "When a measure becomes a target, it ceases to be a good measure" | Warns against narrow benchmark optimization |
| Reward model | Scores a generation's quality with a single number, trained on accepted-versus-rejected pairs | Replaces the LLM's output head with a scoring head |
| PPO | Reinforcement learning method using a reward model to fine-tune an LLM | Trained the original ChatGPT, needs two models |
| DPO | Compares the trainable model against a frozen reference model directly, no reward model needed | More stable than PPO per the chapter |
| ORPO | Combines SFT and DPO-style tuning into one training process | Removes the need for two separate training loops |

## Explain it in plain words (the Feynman test)
A base LLM is like a brilliant but socially clueless person who has read every book in the library but never learned how conversation works. Ask them a question, and they might just keep talking about related things instead of actually answering you. Supervised fine-tuning is like giving that person a crash course in "when someone asks you something, answer it directly." Preference tuning is the finishing polish: teaching them not just to answer, but to answer in the way people actually prefer, more thorough, more honest, less rude.

LoRA is like editing a massive book by writing a short list of corrections on a sticky note instead of reprinting the whole book. You only need to carry around the sticky note, and when you want the corrected book, you lay the sticky note's changes on top of the original. Quantization is like writing that whole book using a smaller, blockier font to save shelf space, while still keeping it readable, as long as you are careful about which letters you blur together.

A reward model is like training a strict but consistent judge who watched enough human-scored examples to guess, fairly reliably, which of two answers a human prefers, so you no longer need an actual human sitting there scoring every single answer by hand. PPO is like having that judge coach the model answer by answer, nudging it toward higher scores. DPO skips hiring the judge altogether: it just directly compares "the model as it was before" against "the model as it is now" on the same accepted-versus-rejected examples, and nudges the model to like the accepted ones more.

## First-principles breakdown
The chapter's central claim: parameter-efficient methods, specifically LoRA and quantization, reach close to full fine-tuning's benefit at a small fraction of its compute and storage cost.

**Ground truths this depends on.** First, a pretrained model's weight matrices are already full of redundancy relative to the narrow adjustment any single downstream task actually needs, which is the empirical finding behind "low intrinsic dimensionality": you do not need to touch every one of a matrix's million-plus values to meaningfully shift its behavior toward one new task. Second, a low-rank matrix pair (the LoRA approach) can represent any update whose "true" complexity is already low-rank, exactly or very closely, with far fewer numbers than the full matrix, which is a property of linear algebra, not specific to language models. Third, numeric precision and information content are two separate things: a weight's *useful* signal can survive a drop from 16-bit to 4-bit precision as long as the quantization scheme (blockwise, distribution-aware, as QLoRA uses) is matched to how the weight values are actually distributed, rather than applied uniformly and naively.

**What is backed by evidence versus asserted.** The chapter's own worked numbers are concrete, cited results: 3.6 percent of parameters reaching within 0.4 percent of full fine-tuning for the original adapters paper, roughly 150 million to 197,000 parameters per block at rank 8 for LoRA, and about 4GB to about 1GB VRAM for QLoRA. The broader claim that LoRA and QLoRA "generally" reach close to full fine-tuning's quality across arbitrary tasks is supported by the intrinsic-dimensionality paper the chapter cites, but the chapter itself does not run a matched, side-by-side accuracy comparison between its own QLoRA-tuned TinyLlama and a fully fine-tuned version of the same model on the same data, the way Chapter 10 and Chapter 11 ran controlled, scored comparisons for their own techniques.

**A boundary worth flagging.** LoRA's effectiveness rests on the target update genuinely being low-rank. A task that needs the model to learn something that does not compress well into a low-rank update, for example absorbing an entirely new, large vocabulary or a substantially different writing system, likely benefits less from LoRA relative to full fine-tuning than a narrower stylistic or behavioral adjustment does, since the compression assumption behind LoRA is weakest exactly where the needed change is least redundant with what the model already knows.

## Visual representation

![The three steps of creating a high-quality LLM](../Hands-On%20Large%20Language%20Models/Images/Fig12-3-three-llm-training-steps.png)
*Figure 12-3 (original figure from the book): pretraining, supervised fine-tuning, and preference tuning, in sequence, from an untrained architecture to a preference-tuned LLM.*

```mermaid
flowchart LR
    Pre["Pretraining\nunlabeled text, next-token prediction"] --> SFT["Supervised fine-tuning\ninstruction-response pairs"]
    SFT --> Pref["Preference tuning\naccepted vs. rejected generations"]
    Pre -.produces.-> Base["Base / foundation model"]
    SFT -.produces.-> Instruct["Instruction / chat model"]
    Pref -.produces.-> Aligned["Preference-tuned model"]
```

![LoRA fine-tunes only a small set of parameters, kept separate from the base model](../Hands-On%20Large%20Language%20Models/Images/Fig12-11-lora-small-parameter-subset.png)
*Figure 12-11 (original figure from the book): LoRA creates a small, separately stored subset of parameters to fine-tune, instead of adding new layers to the model.*

![Decomposing a full-rank weight matrix into two smaller matrices](../Hands-On%20Large%20Language%20Models/Images/Fig12-13-lora-matrix-decomposition.png)
*Figure 12-13 (original figure from the book): a 10x10 weight matrix (100 parameters) approximated by two smaller matrices (20 parameters combined), the low-rank trick behind LoRA.*

```mermaid
flowchart TB
    Full["Full weight matrix\ne.g. 12,288 x 12,288\n~150M parameters"] -.approximated by.-> Pair["Two small matrices\ne.g. 12,288 x 8 and 8 x 12,288\n~197K parameters at rank 8"]
    Pair -->|only these train| Update["Low-rank update"]
    Update -->|combined with| Frozen["Frozen full-precision base weights"]
```

![The three stages of preference tuning](../Hands-On%20Large%20Language%20Models/Images/Fig12-30-three-stages-preference-tuning.png)
*Figure 12-30 (original figure from the book): collect preference data, train a reward model, then use the reward model to fine-tune the LLM.*

![DPO compares a frozen reference model against the trainable model](../Hands-On%20Large%20Language%20Models/Images/Fig12-32-dpo-reference-vs-trainable-model.png)
*Figure 12-32 (original figure from the book): DPO uses the LLM itself as the quality signal, comparing a frozen copy against the model being trained, with no separate reward model.*

```mermaid
flowchart LR
    subgraph PPO["PPO (via a reward model)"]
        RM["Reward model\ntrained on accepted/rejected pairs"] --> Score["Scores new generations"]
        Score --> Tune1["Fine-tune LLM\ntoward higher reward"]
    end
    subgraph DPO_["DPO (reference-based)"]
        Ref["Frozen reference model"] -.compared against.-> Train["Trainable model"]
        Train --> Tune2["Optimize: more confident in accepted,\nless confident in rejected"]
    end
```

## Worked example: built directly in your vault
Saved a trimmed, runnable version of the chapter's QLoRA instruction-tuning example at [Examples/ch12_qlora_sft.py](../Hands-On%20Large%20Language%20Models/Examples/ch12_qlora_sft.py). It loads TinyLlama in 4-bit with `BitsAndBytesConfig`, applies a `LoraConfig`, formats a small UltraChat slice with the chat template, and trains with `trl`'s `SFTTrainer`, matching the chapter's own pipeline. Needs `transformers`, `peft`, `trl`, `bitsandbytes`, `accelerate`, and a CUDA GPU, since 4-bit quantization through `bitsandbytes` needs GPU support.

## Real-world implementation guide
1. Install `transformers`, `peft`, `trl`, `bitsandbytes`, and `accelerate`, then run [ch12_qlora_sft.py](../Hands-On%20Large%20Language%20Models/Examples/ch12_qlora_sft.py) on a small data slice to confirm the full QLoRA pipeline (quantized load, LoRA config, SFT trainer, adapter merge) runs end to end on your hardware.
2. Before committing to full fine-tuning on any new generative model, estimate your model's intrinsic update complexity for the task. A narrow behavioral or stylistic change is a strong candidate for LoRA or QLoRA. A large, genuinely new vocabulary or writing system is a weaker one, per this chapter's own low-rank assumption.
3. If you need the model to follow instructions at all, run supervised fine-tuning first. Only add preference tuning (DPO or, more simply, ORPO) once instruction-following already works, since preference data assumes the model can already produce a reasonable, on-topic response to align further.
4. Pick an evaluation method that matches your actual use case rather than defaulting to one public benchmark score. For a coding assistant, weight HumanEval-style evaluation over GSM8k. For an open-ended chatbot, weight human evaluation, or an LLM-as-a-judge pairwise comparison, over a single word-level metric.
5. Keep Goodhart's Law in mind when you pick an internal metric to optimize during development. Confirm the metric you are optimizing still correlates with what you actually want the model to do, not just a narrow proxy for it.

- [ ] Ran the chapter's QLoRA instruction-tuning example end to end
- [ ] Can explain, from memory, why LoRA needs far fewer trainable parameters than full fine-tuning
- [ ] Can explain, from memory, the difference between PPO (needs a reward model) and DPO (does not)

## What the source does not tell you: community perspective (2026)
- **DPO is still the strong default in 2026, but the field diversified into a toolkit of specialized variants rather than one universal method.** IPO addresses DPO's tendency to overfit, KTO works with unpaired thumbs-up or thumbs-down feedback instead of paired comparisons, and SimPO drops the reference model entirely by using a length-normalized log-probability as the reward signal. A 2026 safety study also found that ORPO, the method this chapter names as a newer, simplified alternative, is more easily exploited to degrade model safety during misalignment attacks, while DPO is comparatively better at restoring safety during realignment, a real trade-off the chapter's brief mention of ORPO does not cover. The bigger 2026 shift beyond preference tuning itself is a three-stage post-training stack: SFT for instructions, DPO-family methods for alignment, and reinforcement learning with verifiable rewards (GRPO, DAPO) for reasoning tasks like math and code, where a correct answer can be checked automatically instead of judged by preference. (See [llm-stats.com, "Post-Training in 2026: GRPO, DAPO, RLVR & Beyond"](https://llm-stats.com/blog/research/post-training-techniques-2026) and [localaimaster.com, "DPO, ORPO, KTO: Preference Fine-Tuning for Local LLMs (2026)"](https://localaimaster.com/blog/dpo-orpo-kto-guide).)

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The most transferable habit from this chapter is the discipline of matching method to budget and data shape: full fine-tuning when you have the compute and need maximum quality, LoRA or QLoRA when compute is the binding constraint, and DPO over PPO by default unless you have a specific reason (for example unpaired feedback, where KTO fits better per the Community perspective) to choose otherwise.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State from memory the three-stage LLM training process (pretraining, SFT, preference tuning) and what each stage needs as input data.
- [ ] State from memory why LoRA's low-rank matrices reduce parameter count so sharply, using the chapter's own 10x10 example.
- [ ] Set up a working environment that can run [ch12_qlora_sft.py](../Hands-On%20Large%20Language%20Models/Examples/ch12_qlora_sft.py).
- [ ] Know the practical difference between PPO and DPO well enough to explain which one needs a separately trained reward model.

## Questions / things to decide for your own vault
- If you plan to fine-tune a generative model yourself, which constraint binds hardest for you: compute budget (favoring LoRA or QLoRA), labeled preference data availability (favoring DPO over PPO, or KTO if feedback is unpaired), or evaluation (deciding which benchmark or human-evaluation method actually matches your use case)?

## Practice
- Exercises: [[Chapter 12 - Exercises]], Answers: [[Chapter 12 - Exercises - Answers]]
- Quiz: [[Chapter 12 - Quiz]], Answers: [[Chapter 12 - Quiz - Answers]]
- First-principles assignments: [[Chapter 12 - First-Principles Assignments]], Answers: [[Chapter 12 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch12`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [llm-stats.com: Post-Training in 2026, GRPO, DAPO, RLVR & Beyond](https://llm-stats.com/blog/research/post-training-techniques-2026)
- [localaimaster.com: DPO, ORPO, KTO, Preference Fine-Tuning for Local LLMs (2026)](https://localaimaster.com/blog/dpo-orpo-kto-guide)

## Footnotes
[^1]: Full chapter reference list, using the book's own numbering:
- Neil Houlsby et al., "Parameter-efficient transfer learning for NLP," ICML (2019)
- Jonas Pfeiffer et al., "AdapterHub: A framework for adapting transformers," arXiv:2007.07779 (2020)
- Renrui Zhang et al., "LLaMA-Adapter: Efficient fine-tuning of language models with zero-init attention," arXiv:2303.16199 (2023)
- Edward J. Hu et al., "LoRA: Low-Rank Adaptation of large language models," arXiv:2106.09685 (2021)
- Armen Aghajanyan, Luke Zettlemoyer, and Sonal Gupta, "Intrinsic dimensionality explains the effectiveness of language model fine-tuning," arXiv:2012.13255 (2020)
- Tim Dettmers et al., "QLoRA: Efficient finetuning of quantized LLMs," arXiv:2305.14314 (2023)
- Ning Ding et al., "Enhancing chat language models by scaling high-quality instructional conversations," arXiv:2305.14233 (2023)
- Fred Jelinek et al., "Perplexity, a measure of the difficulty of speech recognition tasks," Journal of the Acoustical Society of America 62.S1 (1977)
- Chin-Yew Lin, "ROUGE: A package for automatic evaluation of summaries," Text Summarization Branches Out (2004)
- Kishore Papineni et al., "Bleu: a method for automatic evaluation of machine translation," ACL (2002)
- Tianyi Zhang et al., "BERTScore: Evaluating text generation with BERT," arXiv:1904.09675 (2019)
- Dan Hendrycks et al., "Measuring massive multitask language understanding," arXiv:2009.03300 (2020)
- Alex Wang et al., "GLUE: A multi-task benchmark and analysis platform for natural language understanding," arXiv:1804.07461 (2018)
- Stephanie Lin, Jacob Hilton, and Owain Evans, "TruthfulQA: Measuring how models mimic human falsehoods," arXiv:2109.07958 (2021)
- Karl Cobbe et al., "Training verifiers to solve math word problems," arXiv:2110.14168 (2021)
- Roman Zellers et al., "HellaSwag: Can a machine really finish your sentence?" arXiv:1905.07830 (2019)
- Mark Chen et al., "Evaluating large language models trained on code," arXiv:2107.03374 (2021)
- Lianmin Zheng et al., "Judging LLM-as-a-judge with MT-Bench and Chatbot Arena," NeurIPS 36 (2024)
- Wei-Lin Chiang et al., "Chatbot Arena: An open platform for evaluating LLMs by human preference," arXiv:2403.04132 (2024)
- Marilyn Strathern, "'Improving ratings': audit in the British University system," European Review 5.3 (1997)
- John Schulman et al., "Proximal Policy Optimization algorithms," arXiv:1707.06347 (2017)
- Rafael Rafailov et al., "Direct Preference Optimization: Your language model is secretly a reward model," arXiv:2305.18290 (2023)
- Jiwoo Hong, Noah Lee, and James Thorne, "ORPO: Monolithic preference optimization without reference model," arXiv:2403.07691 (2024)

## Claude's pick: what matters most
- LoRA's low-rank trick, illustrated cleanly with the chapter's own 10x10 matrix example, is the single most generally reusable idea in this chapter, since the same "most real updates are lower-rank than they look" logic shows up across far more of machine learning than just LLM fine-tuning.
- The DPO-over-PPO shift (no separate reward model, more stable to train) is worth remembering as the book's clearest example of a simpler method displacing a more complex one for solving the same problem.
- Goodhart's Law, explicitly cited by the authors, is this chapter's most durable piece of judgment, since it applies to any metric you ever choose to optimize, not only LLM benchmarks.

## Related
- Previous: [[Chapter 11 - Fine-Tuning Representation Models for Classification]]
- Next: this is the book's final numbered chapter. See the Afterword, and [[Hands-On Large Language Models - MOC]] for the complete book overview.
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
