---
title: "Chapter 12 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 12 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 12 - Quiz - Answers]].

## Medium

**M1.** What are the chapter's three steps to a high-quality LLM, in order?
A. Fine-tuning, pretraining, quantization
B. Pretraining, supervised fine-tuning, preference tuning
C. Quantization, LoRA, evaluation
D. Evaluation, pretraining, alignment

**M2.** What does supervised fine-tuning (SFT) mainly teach a base model to do?
A. Predict the next word in unlabeled web text
B. Follow instructions, using labeled instruction-response pairs
C. Compress its own weights
D. Generate images instead of text

**M3.** What does LoRA train, instead of the full weight matrices?
A. A completely new, separate model
B. A pair of small matrices that approximate an update to the original weights
C. Only the tokenizer
D. The reward model

**M4.** What does quantization reduce?
A. The number of training examples
B. The numeric precision used to store model weights
C. The number of attention heads
D. The size of the tokenizer's vocabulary

**M5.** Per Goodhart's Law as the chapter quotes it, what happens when a measure becomes a target?
A. It becomes a better measure
B. It stops being a good measure
C. It becomes a reward model
D. It becomes irrelevant to training

## Hard

**H1.** Why does the chapter's 10x10 matrix example show a major efficiency win for LoRA?
A. 100 weights become 20 weights when approximated with two smaller matrices
B. 100 weights become 1,000 weights
C. The matrix size does not change at all
D. LoRA removes the matrix entirely

**H2.** What is the main difference between PPO and DPO for preference tuning?
A. PPO needs a separately trained reward model, while DPO compares the trainable model against a frozen reference model directly
B. DPO needs two reward models, while PPO needs none
C. PPO and DPO are the exact same algorithm
D. DPO cannot be combined with LoRA

**H3.** Why does the chapter prefer blockwise, distribution-aware quantization over directly mapping high-precision values to low-precision values?
A. Direct mapping is always faster
B. Direct mapping can collapse multiple distinct original values onto the same reduced-precision value, losing information
C. Blockwise quantization removes the need for a GPU
D. Blockwise quantization only works for text, not weights

**H4.** A team scores their chatbot highly on GSM8k, a math word-problem benchmark, and concludes the model is a strong general assistant. What does the chapter's own evaluation section say about this conclusion?
A. GSM8k covers every use case equally well
B. No single benchmark is a perfect measure for all use cases, so strength on a math benchmark does not guarantee strength on other tasks like coding
C. Benchmarks are always more reliable than human evaluation
D. GSM8k and HumanEval measure the exact same thing

## Very Hard

**V1.** Combine the first-principles reasoning in this chapter's note with LoRA's low-rank assumption. For which task does LoRA most likely need a higher rank, or benefit less relative to full fine-tuning?
A. Adjusting the model's tone to be more formal
B. Teaching the model an entirely new, large vocabulary or writing system it has never seen
C. Making the model slightly more concise
D. LoRA performs identically regardless of the task

**V2.** Based on the Community perspective section, why does a team sometimes choose KTO over DPO for a specific dataset?
A. KTO needs paired accepted-and-rejected examples, same as DPO
B. KTO works with unpaired feedback, such as simple thumbs-up or thumbs-down signals, instead of requiring paired comparisons
C. KTO is identical to PPO
D. KTO cannot use a frozen reference model

**V3.** A 2026 safety study found that ORPO is more easily exploited to degrade model safety during misalignment attacks, while DPO is comparatively better at restoring safety during realignment. What does this suggest about the chapter's framing of ORPO as only a newer, simplified alternative to DPO?
A. ORPO is strictly better than DPO in every respect
B. The simplification ORPO offers, folding SFT and preference tuning into one step, comes with a safety trade-off the chapter does not mention
C. DPO stopped being used entirely since the chapter's publication
D. Safety considerations do not apply to preference-tuning method choice
