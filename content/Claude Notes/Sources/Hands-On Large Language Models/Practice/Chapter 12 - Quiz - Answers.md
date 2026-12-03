---
title: "Chapter 12 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 12 - Quiz - Answers

Answer key and explanations for [[Chapter 12 - Quiz]].

## Medium

**M1. Correct: B.** Pretraining, then supervised fine-tuning, then preference tuning, is the chapter's own three-step order. A, C, and D scramble this order or substitute unrelated steps.

**M2. Correct: B.** SFT teaches a base model to follow instructions, using labeled instruction-response pairs. A describes pretraining instead. C and D describe unrelated processes this chapter does not cover here.

**M3. Correct: B.** LoRA trains a pair of small matrices that approximate an update to the original weights, instead of training the full weight matrices directly. A, C, and D misstate what LoRA actually touches.

**M4. Correct: B.** Quantization reduces the numeric precision used to store model weights, for example from 16-bit down to 4-bit. A, C, and D describe unrelated properties of a model or its training data.

**M5. Correct: B.** Goodhart's Law states that a measure stops being a good measure once it becomes the target you optimize directly. A, C, and D misstate the quote.

## Hard

**H1. Correct: A.** The chapter's own example shows a 10x10 matrix (100 weights) approximated by two smaller matrices that together need only 20 weights, a fifth of the original count. B, C, and D contradict the chapter's own numbers.

**H2. Correct: A.** PPO needs a separately trained reward model to supply a reward signal for reinforcement learning, while DPO compares the trainable model directly against a frozen reference copy of itself, with no separate reward model. B, C, and D misstate the chapter's own distinction.

**H3. Correct: B.** Direct mapping from high to low precision can collapse multiple distinct original values onto the same reduced-precision value, losing the information that separated them. Blockwise, distribution-aware quantization avoids this. A, C, and D state claims the chapter does not make.

**H4. Correct: B.** The chapter states directly that no one metric is perfect for all use cases, so strong performance on a math-focused benchmark like GSM8k does not guarantee strong performance on a different task like coding. A, C, and D contradict this stated position.

## Very Hard

**V1. Correct: B.** LoRA's low-rank assumption works best when the needed update is already close to low-rank, which is more often true for a narrow stylistic or behavioral shift than for an entirely new, large vocabulary or writing system, a genuinely large, less redundant change. A, C, and D describe narrower adjustments that fit LoRA's assumption well, or misstate the trade-off entirely.

**V2. Correct: B.** The Community perspective section states that KTO works with unpaired feedback, such as simple thumbs-up or thumbs-down signals, instead of DPO's requirement for paired accepted-and-rejected examples. A contradicts this directly. C and D misstate what KTO is or does.

**V3. Correct: B.** The safety study cited in the Community perspective section found ORPO more exploitable during misalignment attacks, specifically because of the trade-off that comes with folding SFT and preference tuning into a single, simplified process, a cost the chapter's brief, purely efficiency-focused mention of ORPO does not cover. A, C, and D contradict or ignore this finding.
