---
title: "Chapter 11 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 11 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 11 - Exercises - Answers]].

1. A team has a strict compute budget and cannot afford full fine-tuning. Using this chapter's own results, design a layer-freezing plan that balances speed and accuracy.

2. Explain why SetFit can reach strong accuracy with only 16 labeled examples per class, tracing through its three steps.

3. A company wants to classify internal support tickets, which use a lot of product-specific jargon a general BERT model has never seen. Design a plan using continued pretraining before classification fine-tuning.

4. In NER, the word "Washington" splits into two subword tokens. Explain how the chapter's label alignment process assigns labels to each subword token, assuming "Washington" is a single-word location entity.

5. A colleague claims that freezing all encoder blocks and training only the classification head is always the best choice, since it trains fastest. Using this chapter's own F1 results, argue against that claim.
