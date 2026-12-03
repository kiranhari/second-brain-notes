---
title: "Chapter 11 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 11 - Quiz - Answers

Answer key and explanations for [[Chapter 11 - Quiz]].

## Medium

**M1. Correct: B.** This chapter lets the entire pretrained BERT model update during training, alongside the classification head, instead of keeping BERT frozen as Chapter 4 did. A, C, and D misstate what actually changed.

**M2. Correct: A.** Freezing all encoder blocks reached F1 0.63 in the chapter's own test, well below the 0.80 from partial freezing and the 0.85 from full fine-tuning.

**M3. Correct: B.** SetFit's first step samples in-class and out-class sentences to generate positive and negative pairs, which then feed the contrastive fine-tuning step. A, C, and D describe other steps or unrelated tasks.

**M4. Correct: B.** Continued pretraining adds an extra masked-language-modeling step on your own domain-specific text, between the original pretraining and the task-specific fine-tuning step. A, C, and D describe unrelated or incorrect steps.

**M5. Correct: B.** The `I-` prefix marks a token that continues a phrase already started by a `B-` token. A describes the `B-` prefix instead. C and D describe unrelated labels.

## Hard

**H1. Correct: A.** The last 2 blocks and the classification head remain trainable, so they adjust toward the task, which is why this setup lands close to full fine-tuning instead of close to the frozen-all score. B, C, and D state claims the chapter's own setup contradicts.

**H2. Correct: B.** SetFit's pair-generation step turns a small label count into many training pairs, and its embedding fine-tuning step starts from a model that already understands language broadly. A, C, and D misstate what the chapter's pipeline actually does.

**H3. Correct: A.** Since "homer" is not a named entity, both of its subword tokens get the "O" (no entity) label. B applies only when the word is a person entity. C is reserved for special tokens like `[CLS]` and `[SEP]`, not ordinary subwords. D is not how the chapter's alignment process works.

**H4. Correct: B.** The shift in fill-mask predictions, from general words to movie-specific words, shows the model's internal word associations moved toward the domain of its continued pretraining data. A overstates the claim beyond what one example shows. C and D misstate what the comparison demonstrates.

## Very Hard

**V1. Correct: B.** The Community perspective section states that SetFit becomes difficult to train once a dataset has more than roughly 10 categories, and that FastFit was built specifically to outperform SetFit in many-class settings like this 40-category example. A, C, and D ignore the research the Community perspective section cites.

**V2. Correct: B.** The First-principles breakdown states that SetFit's few-shot fine-tuning sharpens an existing separation in the pretrained embedding space, but cannot build a new one from only a handful of examples, so its advantage shrinks most when the starting embedding space does not already separate the target classes. A, C, and D misstate this boundary.

**V3. Correct: B.** If later layers encode more task-specific features, training the last, more specialized blocks moves the model further toward the target task per block trained than training the first, more general blocks does, for a similar compute budget. This matches the chapter's own finding that unfreezing later blocks closes most of the gap to full fine-tuning. A, C, and D contradict this reasoning.
