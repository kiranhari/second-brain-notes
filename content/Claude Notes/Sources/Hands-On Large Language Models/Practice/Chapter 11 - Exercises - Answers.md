---
title: "Chapter 11 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 11 - Exercises - Answers

Worked answers for [[Chapter 11 - Exercises]].

## 1. A layer-freezing plan under a tight compute budget
Follow the chapter's middle-ground result. Freeze the earlier encoder blocks and leave only the last few blocks, plus the classification head, trainable. The chapter's own test froze the first 10 of 12 blocks and reached F1 0.8, almost matching full fine-tuning's F1 0.85, at a fraction of the compute cost. The chapter also found that training just the first five blocks already captures most of the benefit, so a team under real time pressure can push the freeze point even earlier and still keep most of the accuracy gain.

## 2. Why SetFit works with only 16 examples per class
SetFit's first step generates far more training signal than the raw label count suggests. With 16 examples in one class, it builds 16 times 15 divided by 2, or 120, positive pairs from that class alone, plus negative pairs across classes. The second step fine-tunes a pretrained sentence-transformers model on these generated pairs using contrastive learning, the same technique from Chapter 10, so the embedding space shifts to match your specific classes using a pretrained model's existing broad semantic knowledge as a head start. The third step trains a simple classifier on the resulting embeddings. Since steps one and two multiply a small label count into many training pairs, and start from a model that already understands language broadly, the final classifier needs far less raw labeled data than training from scratch.

## 3. A plan for jargon-heavy support tickets
Add a continued pretraining step before fine-tuning. First, run masked language modeling with `bert-base-cased` directly on your own unlabeled support ticket text, using `DataCollatorForLanguageModeling`, so the model's subword representations shift toward your product's own vocabulary. Second, fine-tune this continued-pretrained model on your labeled ticket classification data, the same way the chapter fine-tunes `bert-base-cased` directly on Rotten Tomatoes. The chapter's own fill-in-the-blank test shows this approach works: a continued-pretrained model shifted its predictions from general words to domain-specific words after this extra step.

## 4. Label alignment for "Washington" split into two subword tokens
Following the chapter's `align_labels` process, the first subword token gets the original label, `B-LOC` for the start of a location entity. The second subword token, since it continues the same original word, gets the `I-LOC` version of that label instead, signaling it belongs to the same entity rather than starting a new one. This mirrors the chapter's own "Ma," "##arte," "##n" example, where the first subtoken got `B-PER` and the following subtokens got `I-PER`.

## 5. Against "always freeze everything for speed"
The chapter's own numbers contradict this claim directly. Freezing all encoder blocks reached F1 0.63, while freezing only the first 10 of 12 blocks reached F1 0.8, and full fine-tuning reached F1 0.85. Freezing everything is fastest, but it also gives up the most accuracy, since the base model's own representations never adjust toward the target task at all. The chapter's actual advice has a real trade-off built in: train as many layers as your compute budget allows. Only drop to freezing everything when compute is genuinely the binding constraint, not as a default first choice.
