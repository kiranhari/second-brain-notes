---
title: "Chapter 7 — Quiz — Answers"
tags: [book-notes, ai-engineering, practice, answers]
---

# Chapter 7 — Quiz — Answers

Quiz: [[Chapter 7 - Quiz]]

## Medium

**M1. B.** The chapter states directly: "Finetuning adapts a model by adjusting its weights," contrasted with Chapters 5-6's prompt-based methods that adapt via "instructions, context, and tools." (A), (C), and (D) are fabricated and contradicted — the chapter explicitly discusses finetuning's heavy data requirements, notes it isn't always better than prompting, and states both model developers and application developers can finetune.

**M2. B.** The chapter states this exact slogan: "finetuning is for form, and RAG is for facts." (A) reverses it. (C) and (D) are fabricated and contradicted by the chapter's extensive discussion of both techniques' real quality impacts.

**M3. A.** The chapter defines it directly: "A trainable parameter is a parameter that can be updated during finetuning." (B), (C), and (D) misrepresent or invert this definition.

**M4. A.** The chapter's definition: quantization is "the practice of converting a model from a format with more bits to a format with fewer bits." (B), (C), and (D) are fabricated — the chapter explicitly discusses quantization during both training and inference.

**M5. A.** The chapter states a technique is "considered parameter-efficient if it can achieve performance close to that of full finetuning while using several orders of magnitude fewer trainable parameters." (B), (C), and (D) directly contradict or misrepresent this definition.

**M6. A.** The chapter states: "If model merging typically involves mixing parameters of constituent models together, ensembling typically combines only model outputs while keeping each constituent model intact." (B) reverses this. (C) and (D) are false — the chapter explicitly notes ensembling has higher inference cost due to multiple inference calls, the opposite of (D)'s claim.

## Hard

**H1. A.** The chapter cites Houlsby et al.'s finding that BERT-large needed "approximately 25% of the parameters" trainable to match full finetuning on GLUE via partial finetuning — a large fraction, hence "parameter-inefficient" despite genuinely using less memory than full finetuning. (B), (C), and (D) are fabricated and unsupported by the chapter's actual discussion.

**H2. B.** The chapter explains LoRA "uses modules that can be merged back to the original layers," unlike Houlsby's adapters which "introduce additional layers" adding "more computational steps to the forward pass, slowing inference." (A), (C), and (D) are fabricated — LoRA does update parameters (A and B matrices), isn't inherently tied to 4-bit quantization (that's QLoRA specifically), and doesn't touch the attention mechanism's existence.

**H3. B.** The chapter states directly: "When starting with RAG, begin by using basic retrieval methods like term-based search. Even with simple retrieval, adding relevant and accurate knowledge should lead to some improvement" — confirming the failure mode is information-based before investing in more complex (and more costly) embedding-based retrieval. (A), (C), and (D) are fabricated and contradicted — the chapter explicitly discusses embedding-based retrieval as a valid, more complex escalation path.

**H4. B.** The chapter states task subtraction "can be useful for removing undesirable model behaviors, such as invasive capabilities like facial recognition or biases obtained during pre-training." (A), (C), and (D) are fabricated and unsupported by the chapter's actual description of task arithmetic.

**H5. B.** The chapter explicitly flags this exact scenario: "in reality, the activation memory can be much larger. If activations are stored for gradient computation, the memory needed for activations can dwarf the memory needed for the model's weights," citing Korthikanti et al. (2022)'s findings (Figure 7-5). (A), (C), and (D) are fabricated and contradicted — the chapter discusses activation memory as relevant to both training and inference contexts.

## Very Hard

**V1. B.** This question draws on community-perspective research beyond the chapter itself (per this note's own community-perspective section): LoRA-trained weights can develop "intruder dimensions" that, while initially helping LoRA forget less than full finetuning after one task, accumulate under sequential multi-task finetuning and can eventually cause more forgetting than full finetuning would in that specific regime. (A), (C), and (D) are fabricated, overgeneralized, or dismissive claims not supported by either the chapter or the broader research it doesn't cover.

**V2. B.** This combines the chapter's own intrinsic-dimension explanation (pre-training compresses intrinsic dimension, enabling efficient low-rank adaptation afterward) with its explicit statement that "if Aghajanyan et al.'s argument is correct...full-rank pre-training is still necessary to sufficiently reduce the model's intrinsic dimension to a point where low-rank factorization can work," and that "it would be interesting to study exactly how much full-rank training is necessary" — explicitly flagged by the chapter as an open question, not a resolved one. (A) overstates current reality (ReLoRA/GaLore work at smaller scales, not full replacement). (C) and (D) are fabricated and contradicted by the chapter's own cited examples of real, if limited, low-rank training successes.
