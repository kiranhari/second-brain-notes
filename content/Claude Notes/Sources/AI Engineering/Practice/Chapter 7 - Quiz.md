---
title: "Chapter 7 — Quiz"
tags: [book-notes, ai-engineering, practice, quiz]
---

# Chapter 7 — Quiz

Back to [[Chapter 7 - Finetuning]]. Answers: [[Chapter 7 - Quiz - Answers]]

## Medium

**M1.** What is the key difference between finetuning and prompt-based methods like RAG and agents?
A. Finetuning never requires any data
B. Finetuning adapts a model by adjusting its weights; prompt-based methods adapt behavior without changing the model
C. Prompt-based methods always perform better than finetuning
D. Finetuning can only be done by model providers, never application developers

**M2.** Per the chapter's slogan, what is finetuning for, and what is RAG for?
A. Finetuning is for facts; RAG is for form
B. Finetuning is for form; RAG is for facts
C. Both are exclusively for improving latency
D. Neither affects a model's output quality

**M3.** What is a trainable parameter?
A. A parameter that can be updated during finetuning
B. A parameter that is always frozen
C. A parameter that only exists during inference
D. A parameter unique to quantization

**M4.** What is quantization?
A. Converting a model from a format with more bits to a format with fewer bits
B. Increasing a model's number of parameters
C. A technique only used during inference, never training
D. A method for generating synthetic training data

**M5.** What is PEFT (parameter-efficient finetuning)?
A. A technique that achieves performance close to full finetuning while using far fewer trainable parameters
B. A technique that requires training 100% of a model's parameters
C. A method that only works for image models
D. A replacement for the forward pass in neural networks

**M6.** What is the key difference between model merging and ensembling?
A. Merging combines model parameters directly; ensembling combines model outputs while keeping constituent models intact
B. Ensembling combines model parameters; merging combines only outputs
C. There is no meaningful difference between the two
D. Merging requires more inference calls per request than ensembling

## Hard

**H1.** Why does the chapter argue that partial finetuning (freezing most layers, training only a few) is "parameter-inefficient" despite reducing memory footprint?
A. It requires updating a very large fraction of parameters (e.g., ~25% for BERT-large on GLUE) to approach full-finetuning performance
B. It always performs better than full finetuning
C. It cannot be used with transformer models
D. It eliminates the need for a forward pass

**H2.** Per the chapter's discussion of LoRA, why doesn't it add extra inference latency the way the original Houlsby et al. adapter method does?
A. LoRA doesn't actually update any parameters
B. LoRA's trainable matrices can be merged back into the original weight matrix before serving, rather than adding new sequential layers to the forward pass
C. LoRA only works with 4-bit quantized models
D. LoRA removes the attention mechanism entirely

**H3.** Why does the chapter recommend starting RAG experiments with simple term-based retrieval (e.g., BM25) rather than jumping to embedding-based retrieval?
A. Term-based retrieval is more complex to set up
B. It avoids the added complexity of vector databases while still often producing a meaningful improvement, letting you confirm the failure is information-based before investing in more complex retrieval
C. Embedding-based retrieval cannot be used for RAG
D. BM25 is only compatible with image-based retrieval

**H4.** Using the chapter's discussion of task vectors, what does subtracting a task vector from a model accomplish?
A. It always deletes the entire model
B. It can reduce or remove a specific capability or behavior the task vector captures, such as an undesirable bias or an invasive capability
C. It increases the model's parameter count
D. It converts the model to a different architecture entirely

**H5.** Per the chapter's memory discussion, why does activation memory sometimes "dwarf" the memory needed for a model's weights, contrary to a simplifying assumption?
A. Activation memory is always zero regardless of model size
B. If activations are stored for gradient computation during the backward pass, their memory can scale up significantly, especially at large model/sequence/batch scales, exceeding the simplified 20%-of-weights assumption
C. Activations only matter for inference, never training
D. Weight memory always exceeds activation memory under all circumstances

## Very Hard

**V1.** A team observes that their LoRA-finetuned model performs well on its target task but, after being sequentially finetuned on a second task using the same adapter approach, shows worse forgetting of the first task than a comparably sequential full-finetuning approach would have. Which explanation from the broader finetuning research landscape (beyond what the chapter itself covers) best accounts for this?
A. LoRA never experiences any forgetting under any circumstances
B. LoRA-trained weight matrices can develop distinctive "intruder dimensions" not present in full-finetuning-trained weights, which accumulate under sequential finetuning and can cause more forgetting than full finetuning in that regime
C. Full finetuning always forgets less than LoRA in every scenario
D. This outcome is impossible and indicates a measurement error

**V2.** Combining the chapter's intrinsic-dimension explanation for PEFT's effectiveness with its discussion of low-rank pre-training attempts (ReLoRA, GaLore), what is the most defensible current conclusion about training foundation models with low-rank methods from scratch?
A. Low-rank pre-training has fully replaced full-rank pre-training for all foundation models
B. Low-rank training shows real promise at smaller scales, but if pre-training itself is what compresses a model's intrinsic dimension, some amount of full-rank pre-training may remain necessary before low-rank methods become viable — an open question the chapter does not fully resolve
C. Low-rank methods have never worked for any neural network training
D. Intrinsic dimension is unrelated to whether low-rank pre-training is viable

