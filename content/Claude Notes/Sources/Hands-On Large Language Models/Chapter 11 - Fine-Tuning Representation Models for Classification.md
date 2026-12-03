---
title: "Chapter 11: Fine-Tuning Representation Models for Classification"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 11
tags: [book-notes, llm, bert, classification, fine-tuning, setfit, ner]
status: done
---

# Chapter 11: Fine-Tuning Representation Models for Classification

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 11: "Fine-Tuning Representation Models for Classification." Source: user's uploaded PDF, pages 445 to 486.

> [!summary] One-line takeaway
> Letting a pretrained BERT model update during training, instead of keeping it frozen, generally improves classification accuracy, and this chapter walks through four ways to do that: full fine-tuning, layer freezing for speed, few-shot fine-tuning with SetFit, and token-level fine-tuning for named-entity recognition.

## Why this matters
Chapter 4 used frozen pretrained models for classification. This chapter updates that approach by letting the model itself train, and it reuses Chapter 10's contrastive learning directly inside SetFit. Chapter 12 continues the fine-tuning theme but moves to generative, decoder-only models instead.

## Direct quotes from the source
> [!quote] On why fine-tuning helps
> "If we have sufficient data, fine-tuning tends to lead to some of the best-performing models possible."

> [!quote] On layer freezing's trade-off
> "We got an F1 score of 0.8, which is much higher than our previous score of 0.63 when freezing all layers. It demonstrates that although we generally want to train as many layers as possible, you can get away with training less if you do not have the necessary computing power."

> [!quote] On SetFit's core idea
> "Only a few labeled examples are needed for this framework to be competitive with fine-tuning a BERT-like model on a large, labeled dataset."

> [!quote] On continued pretraining
> "Instead of having to pretrain an entire model from scratch, we can simply continue pretraining before fine-tuning it for classification. This also helps the model to adapt to a certain domain or even the lingo of a specific organization."

## The chapter in full (so you never need to go back to the source)

### From frozen models to trainable models
Chapter 4 used a pretrained BERT model and a separate embedding model, both kept frozen (not trainable), with only a small classification head trained on top. This chapter takes the next step: let the BERT model itself update during training, alongside the classification head, as one single architecture. The backward pass during training starts at the classification head and flows back through the entire BERT model, so every layer gets a chance to adjust toward the target task.

### Full fine-tuning with BERT
The worked example fine-tunes `bert-base-cased` on the Rotten Tomatoes dataset (5,331 positive and 5,331 negative movie reviews), the same dataset used in Chapter 4. The pipeline uses `AutoModelForSequenceClassification`, a `DataCollatorWithPadding` to pad sentences to the same length within a batch, and Hugging Face's `Trainer` with `TrainingArguments`. After one epoch of training, the model reaches an F1 score of 0.85, clearly above the 0.80 F1 the frozen task-specific model reached in Chapter 4. This result is the chapter's central point: letting the whole model train, not just a classification head, tends to produce a better classifier, and training only costs a few minutes here.

### Freezing layers for speed
Full fine-tuning updates every parameter, which costs the most compute. The chapter tests the opposite extreme: freeze the entire BERT model (12 encoder blocks of attention heads, dense layers, and layer normalization) and train only the classification head. This reaches an F1 score of 0.63, a steep drop from 0.85, since the base model's own representations never adjust to the task. As a middle ground, the chapter freezes only the first 10 of 12 encoder blocks, training block 11, block 12, and the classification head. This reaches F1 0.8, almost matching full fine-tuning at a fraction of the compute cost. A further sweep shows that training just the first five encoder blocks already gets close to the performance of training all of them, so performance gains from unfreezing more layers level off well before you reach full fine-tuning. The chapter's rule of thumb: put frozen layers before trainable layers, not interleaved. The freeze-versus-speed trade-off matters more as the number of training epochs grows.

### Few-shot classification with SetFit
**Few-shot classification** trains a classifier from only a handful of labeled examples per class, which matters when large labeled datasets are not available. **SetFit** is the chapter's framework for this, built on top of sentence-transformers, and runs in three steps:
1. **Sample training data**: generate positive pairs from sentences in the same class, and negative pairs from sentences in different classes. With 16 examples in one class, SetFit can generate 16 times 15 divided by 2, or 120, positive pairs from that class alone.
2. **Fine-tune an embedding model**: use the generated pairs and contrastive learning (the exact technique from Chapter 10) to fine-tune a pretrained sentence-transformers model, so its embeddings line up with the classification task's actual class structure.
3. **Train a classifier**: embed every sentence with the fine-tuned model, then train a simple classifier, logistic regression by default, on those embeddings.

In the chapter's worked example, SetFit samples only 16 examples per class (32 documents total) from the Rotten Tomatoes dataset, fine-tunes `sentence-transformers/all-mpnet-base-v2` for 3 epochs, generating 1,280 sentence pairs from those 32 examples, and reaches an F1 score of 0.84. This matches performance the book got in Chapter 2 using a logistic regression trained on the full dataset's embeddings, using only a tiny fraction of the labeled data. SetFit also extends to **zero-shot classification**: when no labeled examples exist at all, SetFit generates synthetic examples directly from label names (for example "The example is happy" for the label "happy") to bootstrap training data.

### Continued pretraining with masked language modeling
The usual pipeline is two steps: pretrain a model on broad, general data, then fine-tune it for a specific task. This chapter adds an optional middle step: **continued pretraining**, taking an already-pretrained BERT model and continuing masked language modeling (MLM) on your own, domain-specific text before fine-tuning for the actual task. This moves subword representations toward vocabulary the original pretrained model rarely saw, for example turning a general BERT model into something closer to a domain-specific "BioBERT," before a further fine-tuning step adapts it to a specific task like medication classification.

The worked example continues pretraining `bert-base-cased` on the unlabeled text of the Rotten Tomatoes reviews, using `DataCollatorForLanguageModeling` to mask 15 percent of tokens. Comparing the base model's and the continued-pretrained model's fill-in-the-blank predictions for "What a horrible [MASK]!" is telling: the base model predicts general words like "idea," "dream," and "day," while the continued-pretrained model predicts movie-specific words like "movie," "film," and "comedy." This shows the model absorbed the review domain's own vocabulary bias. The chapter notes two masking strategies: **token masking** (randomly masks 15 percent of tokens, used in the example, faster to converge) and **whole-word masking** (masks entire words, not just subword pieces, generally harder and slower to converge, but often produces better representations).

### Named-entity recognition (NER)
NER classifies individual tokens within a document, for example marking "Dean Palmer" as a person, rather than classifying the whole document at once. The worked example uses the CoNLL-2003 dataset, with entity types person (PER), organization (ORG), location (LOC), miscellaneous (MISC), and no entity (O). Each entity label is prefixed with **B** (beginning of a phrase) or **I** (inside, continuing a phrase already started), so "Dean" gets `B-PER` and "Palmer" gets `I-PER`, signaling they belong to the same single entity.

A key preprocessing challenge: NER labels apply at the word level, but a tokenizer can split one word into multiple subword tokens (for example "homer" becomes "home" plus "##r"). The chapter's `align_labels` function resolves this by giving the first subtoken of a split word the original `B-` or `I-` label, and every following subtoken of that same word the `I-` version, while special tokens like `[CLS]` and `[SEP]` get a label of -100, meaning "ignore this token during loss calculation." Training uses `AutoModelForTokenClassification`, a `DataCollatorForTokenClassification`, and the `seqeval` package's token-level F1 metric. Run on a real sentence afterward, the fine-tuned model correctly tags "Maarten" and its subtokens ("Ma", "##arte", "##n") all as `B-PER` plus `I-PER`, `I-PER`.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter's result (F1) |
|---|---|---|
| Frozen model + classification head (Chapter 4 baseline) | Pretrained model does not update, only a small head trains on top | 0.80 |
| Full fine-tuning | The whole BERT model and the classification head update together | 0.85 |
| Freeze all encoder blocks | Only the classification head trains, BERT's own weights stay fixed | 0.63 |
| Freeze first 10 of 12 blocks | A middle ground, trains the last 2 blocks plus the head | 0.80 |
| Few-shot classification | Training a classifier from only a handful of labeled examples per class | n/a |
| SetFit | A three-step framework: sample pairs, fine-tune embeddings via contrastive learning, train a classifier | 0.84 (32 labeled documents) |
| Zero-shot SetFit | Generates synthetic training examples directly from label names, with no labeled data | n/a |
| Continued pretraining | An optional extra masked-language-modeling step on domain-specific text, before task fine-tuning | n/a |
| Token masking | Randomly masks 15 percent of individual tokens | n/a |
| Whole-word masking | Masks entire words, not just subword pieces, generally harder to converge | n/a |
| NER (named-entity recognition) | Classifies individual tokens, for example person, organization, or location | n/a |
| B- / I- label prefixes | Mark the beginning and the continuation of the same entity phrase | n/a |
| -100 label | Signals a token to ignore during loss calculation, used for special tokens and split subwords | n/a |

## Explain it in plain words (the Feynman test)
Picture a new employee who already knows general office skills, but has never worked at your specific company. Keeping the employee "frozen" means only training them on one narrow checklist and never letting their broader instincts adjust, which works, but caps how good they can get. Full fine-tuning means letting them absorb the whole job, adjusting everything they know toward your company's specific needs, which usually works better but takes more of their time and yours.

Freezing layers is like only sending the newest part of their training to a refresher course, while trusting that their older, more general skills, learned early, still mostly apply. Freezing all but the last couple of "skills modules" and retraining only those gets most of the benefit of a full retrain, at a fraction of the cost.

SetFit is like teaching someone to sort letters into two piles using only 16 real examples per pile, then asking them to notice what made letters within a pile similar to each other, and different from letters in the other pile. From that small set of comparisons, they build a general sense of "similar versus different" good enough to sort new letters they have never seen.

Continued pretraining is like having that new employee shadow your team for a week, picking up company slang and shorthand, before you ever hand them an actual task. By the time real training starts, they already speak the local dialect.

## First-principles breakdown
The chapter's central claim: letting a pretrained model's own weights update, fully or partially, during fine-tuning produces a better classifier than keeping those weights frozen.

**Ground truths this depends on.** First, a pretrained BERT model's weights encode general-purpose language patterns learned from broad text, not patterns specific to your exact task (for example movie-review sentiment). A frozen model can only express task-specific behavior through its classification head, a comparatively small, shallow component, which caps how precisely it can separate your specific classes. Second, gradient-based training updates parameters in proportion to how much they contribute to the current error, so unfreezing more of the model gives the optimizer more parameters it can adjust toward the target task, generally raising the accuracy ceiling. Third, later layers in a Transformer encode more task-specific, abstract features, while earlier layers encode more general, reusable features (a pattern the chapter's own block-freezing results bear out directly: freezing the first 10 of 12 blocks nearly matches full fine-tuning, but freezing all 12 drops accuracy sharply).

**What is backed by evidence versus asserted.** The chapter's own numbers (0.63 frozen, 0.80 freezing 10 blocks, 0.85 full fine-tuning) directly support the general unfreezing-helps-accuracy pattern, measured on one dataset and one base model. The claim that whole-word masking "tends to be more complicated" and produces better representations than token masking is stated without a matched, head-to-head score comparison inside this chapter, unlike the carefully matched loss-function comparison in Chapter 10.

**A boundary worth flagging.** SetFit's three-step pipeline assumes that a pretrained sentence-transformers model's existing embedding space already groups your target classes in a roughly separable way, before any fine-tuning starts, since contrastive fine-tuning with only 16 examples per class can sharpen an existing separation but cannot build an entirely new one from so little data. For a classification task whose classes depend on a distinction the pretrained embedding model never learned at all, for example extremely fine-grained legal subcategories, SetFit's few-shot advantage likely shrinks, since the starting embedding space itself does not already separate those categories.

## Visual representation

![Task-specific model: a pretrained BERT model with a classification head, both trainable](../Hands-On%20Large%20Language%20Models/Images/Fig11-3-task-specific-model-architecture.png)
*Figure 11-3 (original figure from the book): a pretrained representation model, such as BERT, paired with a classification head, both fine-tuned together as one architecture.*

```mermaid
flowchart TB
    Input[Input text] --> BERT["BERT encoder\n(12 blocks)"]
    BERT --> Head["Classification head"]
    Head --> Out[Predicted class]
    Head -.backward pass.-> BERT
```

![Freezing the first 10 of 12 encoder blocks](../Hands-On%20Large%20Language%20Models/Images/Fig11-6-freeze-first-10-encoder-blocks.png)
*Figure 11-6 (original figure from the book): the first 10 encoder blocks stay frozen, while the last 2 blocks and the classification head remain trainable.*

```mermaid
flowchart LR
    A["All 12 blocks frozen\nF1 = 0.63"] --> B["First 10 blocks frozen\nF1 = 0.80"] --> C["No blocks frozen\nfull fine-tuning\nF1 = 0.85"]
```

![SetFit's three main steps](../Hands-On%20Large%20Language%20Models/Images/Fig11-13-setfit-three-steps.png)
*Figure 11-13 (original figure from the book): sample positive and negative pairs, fine-tune a sentence-transformers model with contrastive learning, then train a classifier on the resulting embeddings.*

```mermaid
flowchart LR
    S1["Step 1\nSample in-class and\nout-class sentence pairs"] --> S2["Step 2\nFine-tune embedding model\nwith contrastive learning"]
    S2 --> S3["Step 3\nTrain a classifier\non the embeddings"]
```

![Token-level classification for named-entity recognition](../Hands-On%20Large%20Language%20Models/Images/Fig11-19-token-level-classification.png)
*Figure 11-19 (original figure from the book): during NER fine-tuning, the model classifies individual tokens, not whole words or whole documents.*

## Worked example: built directly in your vault
Saved a trimmed, runnable version of the chapter's full fine-tuning example at [Examples/ch11_finetune_classifier.py](../Hands-On%20Large%20Language%20Models/Examples/ch11_finetune_classifier.py). It loads the Rotten Tomatoes dataset, tokenizes it, and fine-tunes `bert-base-cased` for sequence classification with Hugging Face's `Trainer`, matching the chapter's own full fine-tuning path, with a small assert that the final F1 score computes without error.

## Real-world implementation guide
1. Install `transformers`, `datasets`, and `evaluate`, then run [ch11_finetune_classifier.py](../Hands-On%20Large%20Language%20Models/Examples/ch11_finetune_classifier.py) with a single epoch to confirm the full fine-tuning pipeline runs end to end before scaling up.
2. If you are compute-constrained, try freezing the first several encoder blocks before freezing all of them, following this chapter's own 10-of-12 experiment, to find a speed-versus-accuracy point that fits your hardware.
3. If you have fewer than a few hundred labeled examples per class, use SetFit instead of full fine-tuning. It reuses Chapter 10's contrastive learning approach and needs far less labeled data.
4. If your text domain uses vocabulary a general pretrained model rarely saw (medical, legal, or internal company language), add a continued-pretraining step with masked language modeling on your own unlabeled text, before fine-tuning for your actual task.
5. If your task needs per-token labels (names, locations, product codes) rather than one label per document, set up the NER pipeline instead of a document classifier, and remember to align subword tokens back to their original word-level labels.

- [ ] Ran the chapter's full fine-tuning example end to end
- [ ] Compared full fine-tuning against freezing all layers, and noted the F1 difference
- [ ] Can explain, from memory, SetFit's three steps and why it needs so few labeled examples

## What the source does not tell you: community perspective (2026)
- **SetFit remains actively used in 2026, but a newer alternative targets its weak spot: many classes.** Recent work finds SetFit becomes intractable to train once a dataset has more than roughly 10 categories, and a newer package, FastFit, was built specifically to outperform SetFit, standard Transformer fine-tuning, and even much larger LLMs on classification tasks with many classes, in both English and multilingual settings. A 2026 analysis sums up the trade-off directly: choose SetFit for a production classifier with only a few dozen labeled examples and few classes, but switch to FastFit, or to a simple TF-IDF or linear model, once you have thousands of labeled examples or many target classes. ([arXiv, "When LLMs are Unfit Use FastFit"](https://arxiv.org/html/2404.12365); [Extend, "Few-Shot Document Classification"](https://www.extend.ai/resources/few-shot-document-classification))
- **SetFit has also been tested with newer base encoders beyond the original sentence-transformers models the chapter uses.** Research combining SetFit with ModernBERT-based embeddings found it significantly outperforms a standard ModernBERT baseline in few-shot settings, and also outperforms SetFit paired with the older BGE-base encoder, showing that SetFit's own three-step recipe keeps improving as better base embedding models become available. ([Medium, "New results on SetFit + ModernBERT for text classification with few-shot training"](https://moshewasserblat.medium.com/new-results-on-setfit-modernbert-for-text-classification-with-few-shot-training-53c154df7c0e))

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The most transferable idea from this chapter is the freeze-versus-train trade-off itself: before assuming you need full fine-tuning, or assuming a frozen model is "good enough," this chapter's own sweep (freeze all, freeze most, freeze none) is a cheap experiment worth running on any new classification task to find where your specific accuracy-versus-compute point actually sits.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State from memory the F1 progression across freeze-all, freeze-most, and freeze-none, and explain why it levels off rather than keeps climbing linearly.
- [ ] State from memory SetFit's three steps, and why its first step (pair sampling) is what lets it work with so few labeled examples.
- [ ] Set up a working environment that can run [ch11_finetune_classifier.py](../Hands-On%20Large%20Language%20Models/Examples/ch11_finetune_classifier.py).
- [ ] Know the difference between B- and I- entity labels, and why the -100 label exists for special and split tokens.

## Questions / things to decide for your own vault
- For a classification task you expect to work on, how many labeled examples per class do you realistically expect to have? Your answer decides whether full fine-tuning, layer freezing, or SetFit fits best.

## Practice
- Exercises: [[Chapter 11 - Exercises]], Answers: [[Chapter 11 - Exercises - Answers]]
- Quiz: [[Chapter 11 - Quiz]], Answers: [[Chapter 11 - Quiz - Answers]]
- First-principles assignments: [[Chapter 11 - First-Principles Assignments]], Answers: [[Chapter 11 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch11`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [arXiv: When LLMs are Unfit Use FastFit, Fast and Effective Text Classification with Many Classes](https://arxiv.org/html/2404.12365)
- [Extend: Few-Shot Document Classification](https://www.extend.ai/resources/few-shot-document-classification)
- [Medium: New results on SetFit + ModernBERT for text classification with few-shot training](https://moshewasserblat.medium.com/new-results-on-setfit-modernbert-for-text-classification-with-few-shot-training-53c154df7c0e)

## Footnotes
[^1]: Full chapter reference list, using the book's own numbering:
- Jacob Devlin et al., "BERT: Pre-training of deep bidirectional transformers for language understanding," arXiv:1810.04805 (2018)
- Lewis Tunstall et al., "Efficient few-shot learning without prompts," arXiv:2209.11055 (2022)
- Chi Sun et al., "How to fine-tune BERT for text classification?" Chinese Computational Linguistics, CCL 2019
- Erik F. Sang and Fien De Meulder, "Introduction to the CoNLL-2003 shared task: Language-independent named entity recognition," arXiv:cs/0306050 (2003)
- Jingjing Liu et al., "Asgard: A portable architecture for multilingual dialogue systems," IEEE ICASSP (2013)

## Claude's pick: what matters most
- The freeze-all (0.63), freeze-most (0.80), freeze-none (0.85) progression is the clearest concrete demonstration in the book of a practical compute-versus-accuracy trade-off you can tune yourself.
- SetFit's reuse of Chapter 10's contrastive learning, applied to classification instead of pure embedding quality, shows how one core technique (contrastive learning) keeps reappearing across very different-looking tasks throughout the book.
- The boundary flagged in the First-principles breakdown, that SetFit depends on the pretrained embedding model already separating your classes reasonably well before fine-tuning, is worth checking before trusting SetFit on an unusual or highly specialized classification task.

## Related
- Previous: [[Chapter 10 - Creating Text Embedding Models]]
- Next: [[Chapter 12 - Fine-Tuning Generation Models]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
