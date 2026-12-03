---
title: "Chapter 11 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 11 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 11 - Quiz - Answers]].

## Medium

**M1.** What changed between Chapter 4's approach and this chapter's full fine-tuning approach?
A. Chapter 4 used a bigger model
B. This chapter lets the pretrained BERT model update during training, not just the classification head
C. Chapter 4 used no classification head at all
D. This chapter removes the classification head entirely

**M2.** In the chapter's own test, what F1 score did freezing all encoder blocks reach?
A. 0.63
B. 0.80
C. 0.85
D. 0.95

**M3.** What is the main purpose of SetFit's first step?
A. Train a classifier directly on raw text
B. Generate positive and negative sentence pairs from in-class and out-class selection
C. Remove all labeled data
D. Fine-tune a decoder-only model

**M4.** What does continued pretraining add to the usual pretrain-then-fine-tune pipeline?
A. A third, final alignment step
B. An extra masked-language-modeling step on domain-specific text, before task fine-tuning
C. A step that removes the classification head
D. A step that only applies to NER tasks

**M5.** In NER, what does the `I-` prefix on an entity label mean?
A. The token starts a brand-new entity
B. The token continues an entity phrase that already started
C. The token is a special token like `[CLS]`
D. The token has no entity at all

## Hard

**H1.** A team freezes the first 10 of 12 BERT encoder blocks and trains the rest. Why does this reach F1 0.8, close to full fine-tuning's 0.85, rather than something close to the frozen-all score of 0.63?
A. The last 2 blocks and the classification head still get to adjust toward the task
B. Freezing never actually changes which weights update
C. BERT only has 2 meaningful layers to begin with
D. The dataset changed between experiments

**H2.** Why does SetFit need far less labeled data than full fine-tuning to reach competitive accuracy?
A. It uses a larger base model
B. Its pair-generation step multiplies a small label count into many training pairs, and it starts from a pretrained embedding model's existing knowledge
C. It skips training entirely
D. It only works on binary classification tasks

**H3.** A tokenizer splits the word "homer" into "home" and "##r." Per the chapter's label alignment process, what label does "##r" receive if "homer" is not a named entity?
A. The same "O" (no entity) label as "home"
B. `B-PER`
C. -100, since it is a special token
D. A random label

**H4.** Why does the chapter's fill-mask comparison, general BERT predicting "idea" or "dream" versus continued-pretrained BERT predicting "movie" or "film," matter as evidence?
A. It proves the continued-pretrained model is strictly more accurate on every task
B. It shows the model's internal word associations shifted toward the fine-tuning domain's own vocabulary
C. It proves masked language modeling no longer works
D. It shows the vocabulary size changed

## Very Hard

**V1.** A team builds a classifier for 40 distinct product categories, each with about 20 labeled examples. Using the Community perspective section, what do most 2026 practitioners recommend over plain SetFit?
A. Full fine-tuning on a dataset that size
B. FastFit, since SetFit becomes difficult to train once a dataset has many classes
C. Zero-shot classification only
D. Continued pretraining alone, with no classifier at all

**V2.** Based on the first-principles reasoning in this chapter's note, under what condition does SetFit's few-shot advantage most likely shrink?
A. When the dataset has very few classes
B. When the pretrained embedding model's existing space does not already separate the target classes before any fine-tuning
C. When you use more than 16 examples per class
D. SetFit's advantage never shrinks under any condition

**V3.** Combine this chapter's layer-freezing results with the first-principles claim that later Transformer layers encode more task-specific features. What is the most likely outcome of freezing the first 2 blocks and training the remaining 10, compared to freezing the first 10 and training the remaining 2?
A. No difference at all between the two setups
B. The second setup, training only the last 2, more specialized blocks, likely reaches closer to full fine-tuning accuracy than training the first 10, more general blocks, for similar total compute
C. Freezing early blocks always destroys all model performance
D. Training more blocks always lowers accuracy
