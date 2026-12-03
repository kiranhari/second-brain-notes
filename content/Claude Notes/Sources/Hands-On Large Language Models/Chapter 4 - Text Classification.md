---
title: "Chapter 4: Text Classification"
book: "[[Hands-On Large Language Models - MOC]]"
chapter: 4
tags: [book-notes, llm, classification, embeddings, bert, zero-shot]
status: done
---

# Chapter 4: Text Classification

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 4: "Text Classification." Source: user's uploaded PDF, pages 159 to 190.

> [!summary] One-line takeaway
> Text classification works with both representation models and generative models, and across a full spectrum of label availability: a task-specific pretrained model, a frozen embedding model plus a trained classifier, zero-shot classification with no labels at all, or prompting a generative model directly.

## Why this matters
This chapter opens Part II, applications built on pretrained models. It takes the representation-versus-generative split from Chapter 1, and the token and text embeddings from Chapter 2, and puts them to work on one concrete, measurable task: sentiment classification.

## Direct quotes from the source
> [!quote] On comparing against simple baselines
> "Although this book focuses on LLMs, it is highly advised to compare these examples against classic, but strong baselines such as representing text with TF-IDF and training a logistic regression classifier on top of that."

> [!quote] On how precision and recall differ
> "Precision measures how many of the items found are relevant, which indicates the accuracy of the relevant results. Recall refers to how many relevant classes were found, which indicates its ability to find all relevant results."

> [!quote] On the value of embeddings in zero-shot classification
> "As you will see throughout the book, embeddings can be found in most Language AI use cases and are often an underestimated but incredibly vital component."

## The chapter in full (so you never need to go back to the source)

### The task and the dataset
Text classification assigns a label to input text, for sentiment analysis, intent detection, entity extraction, and language detection, among other uses. The chapter uses the `rotten_tomatoes` dataset from the Hugging Face Hub: 8,530 training, 1,066 validation, and 1,066 test movie reviews, each labeled positive (1) or negative (0). This makes it a binary classification task. Throughout the chapter, every method gets evaluated on the same test split using the same `evaluate_performance` function, which prints a classification report of precision, recall, F1 score, and accuracy per class, plus weighted averages. The book consistently reads the weighted-average F1 score as its headline number, to treat both classes fairly.

### Reading a classification report
A confusion matrix captures four outcomes for any prediction: correctly predicted positive, correctly predicted negative, incorrectly predicted positive, and incorrectly predicted negative. From these four counts, **precision** measures how many of the items flagged as a given class are actually that class. **Recall** measures how many of the true instances of a class the model actually found. **Accuracy** measures overall correctness across every prediction. The **F1 score** balances precision and recall into one combined number. The book uses the weighted-average F1 score as its single comparison metric across every method in the chapter, since it is to equally reflect performance on both classes.

### Representation models: task-specific or embedding-based
A representation model fine-tuned for a specific task works directly: feed it text, get a label back. The chapter loads `cardiffnlp/twitter-roberta-base-sentiment-latest`, a RoBERTa model fine-tuned on tweet sentiment, through a Hugging Face `pipeline`, and runs it on every test review. Despite never training specifically on movie reviews, this task-specific model reaches a weighted F1 score of 0.80, evidence that a model trained on one text domain can still transfer reasonably to a related domain.

A second path skips the task-specific model entirely. Instead, a general-purpose embedding model (`sentence-transformers/all-mpnet-base-v2`) converts every review into a 768-value vector, kept frozen, with no fine-tuning. A simple, separately trained classifier, logistic regression here, learns to map these frozen embeddings to labels. This two-step split, frozen feature extraction plus a lightweight trainable classifier, reaches a weighted F1 score of 0.85, beating the task-specific model, while needing only CPU time to train the classifier itself (the embedding step still benefits from a GPU, or an external embedding API that removes the GPU dependency entirely).

### Zero-shot classification: no labeled data at all
What if no labeled dataset exists for the exact task? The chapter demonstrates **zero-shot classification** with embeddings: describe each label in plain language ("a negative movie review," "a positive movie review"), embed those label descriptions the same way as the documents, then assign each document to whichever label description its embedding sits closest to, measured by **cosine similarity**, the cosine of the angle between two vectors. This method needs zero labeled training examples, only the label names themselves (recast as short descriptions), and still reaches a weighted F1 score of 0.78, a strong result given it uses no labeled data whatsoever. The book notes this result can likely improve further by making label descriptions more specific, for example "a very negative movie review" rather than just "a negative review," so the embedding focuses more precisely on what the task is actually asking.

### Generative models: sequence-to-sequence classification
Generative models classify differently: they take text in and generate text out, rather than outputting a fixed class label directly. This means guiding them toward the right kind of output through the prompt itself, a practice the chapter calls **prompt engineering**.

**Flan-T5**, an encoder-decoder model, first pretrains with masked language modeling on spans of tokens (not single tokens), then fine-tunes on thousands of tasks, each one reframed as a sequence-to-sequence problem, following the approach from "Scaling instruction-finetuned language models." The chapter loads `google/flan-t5-small` through a `"text2text-generation"` pipeline, prefixes every review with "Is the following sentence positive or negative?", and maps the generated word ("positive" or "negative") back to a 1 or 0. This reaches a weighted F1 score of 0.84, with zero fine-tuning on the movie-review task itself, purely through prompting a model already trained to follow instructions across many tasks.

**ChatGPT (GPT-3.5)**, a closed-source, decoder-only model accessed only through OpenAI's API, reaches a weighted F1 score of 0.91, the highest of every method in the chapter. The book is explicit about an important caveat here: since GPT-3.5's training data is not public, there is no way to confirm the Rotten Tomatoes test set itself was not part of that training data, which would make this comparison less meaningful than the open-source comparisons earlier in the chapter. The chapter also walks through how ChatGPT itself got built: OpenAI first collected manually written instruction-and-output pairs (**instruction data**) to fine-tune an initial model, then had humans rank multiple outputs from that model best-to-worst to produce **preference data**, which further trained the final model. Preference data captures nuance instruction data alone cannot: the difference between a good output and a genuinely better one.

## Core concepts (quick-scan version)

| Concept | One-line definition | Appears in |
|---|---|---|
| Confusion matrix | The four outcome counts: true/false positive, true/false negative | n/a |
| Precision | Of the items flagged as a class, how many actually are that class | n/a |
| Recall | Of the true instances of a class, how many the model actually found | n/a |
| F1 score | A single number balancing precision and recall | n/a |
| Task-specific model | A representation model fine-tuned for one exact task | n/a |
| Frozen embedding plus classifier | Embed with one frozen model, classify with a separately trained, lightweight model | n/a |
| Zero-shot classification | Classifying with no labeled training data, using only label descriptions | n/a |
| Cosine similarity | The cosine of the angle between two vectors, used to compare embeddings | n/a |
| Prompt engineering | Iteratively adjusting a prompt to get a generative model's output closer to what you want | n/a |
| Sequence-to-sequence model | A model that takes text in and generates text out, like Flan-T5 or GPT | n/a |
| Instruction data | Manually written prompt-and-output pairs used for instruction fine-tuning | n/a |
| Preference data | Human rankings of multiple model outputs, from best to worst | n/a |

## Explain it in plain words (the Feynman test)
Imagine 4 different ways to sort movie reviews into "liked it" and "did not like it," from least to most work.

Way 1: hire someone who has already read thousands of tweets and learned to spot positive and negative tone. Hand them a movie review and trust their trained instinct, even though they never specifically studied movie reviews. That is the task-specific model.

Way 2: instead of trusting one expert's final judgment, have them first describe each review in a standard, detailed way (its "fingerprint"), then train a brand-new, much simpler assistant to read fingerprints and sort them. The expert never changes; only the simple assistant learns. That is the frozen-embedding-plus-classifier approach, and it beat way 1 in this chapter.

Way 3: skip training entirely. Write one short description of what a positive review looks like and one short description of a negative review. Fingerprint both descriptions the same way as the reviews, then match each review's fingerprint to whichever description's fingerprint it resembles most. No examples needed at all, just the two descriptions. That is zero-shot classification with embeddings.

Way 4: just ask a capable, well-read assistant directly, "is this review positive or negative?" and trust its answer. This works surprisingly well, since the assistant already learned a huge amount from reading practically everything, but you cannot fully verify it never specifically read this exact test beforehand, so the comparison gets murkier. That is prompting ChatGPT.

## First-principles breakdown
The chapter's central claim: a frozen embedding model plus a small, separately trained classifier reliably outperforms a task-specific fine-tuned model on an out-of-domain task, while costing far less compute to train.

**Ground truths this depends on.** First, an embedding model trained on general-purpose text captures a genuinely useful, broad notion of semantic similarity, one that transfers across many downstream tasks, not just the one it was originally built for. Second, a simple classifier like logistic regression needs orders of magnitude less data and compute to train than fine-tuning an entire representation model, since it only learns a small number of weights on top of an already-rich, fixed input (the embeddings), rather than adjusting millions of parameters throughout a whole network. Third, the task-specific model in this comparison (`twitter-roberta-base-sentiment-latest`) was fine-tuned on tweets, a genuinely different text domain from movie reviews (different length, structure, and vocabulary), so some of its learned specificity does not transfer perfectly to this new domain.

**What is backed by evidence versus asserted as fact.** The 0.85 versus 0.80 F1 score gap is a direct, measured result in this one specific comparison, not a universal law. The chapter does not claim the embedding-plus-classifier approach always beats a task-specific model; it only demonstrates this one result on this one dataset, with this one choice of task-specific model (trained on a different domain) and this one embedding model. A task-specific model fine-tuned directly on movie reviews can plausibly beat both approaches shown here, a possibility the chapter itself raises when it suggests trying `DistilBERT base uncased finetuned SST-2` for improvement.

**A hidden assumption worth flagging.** Zero-shot classification's 0.78 F1 score result depends entirely on the quality of the label descriptions chosen ("a negative review," "a positive review"), a detail easy to treat as incidental but which the chapter's own tip section flags as directly improvable. This means zero-shot classification's real-world reliability depends heavily on how carefully someone writes the label descriptions, a human design choice hiding inside what looks like a fully automatic method.

**A boundary condition.** The GPT-3.5 comparison's 0.91 F1 score needs an explicit caveat the chapter states directly: without visibility into the model's training data, you cannot rule out this exact test set, or something very similar to it, having leaked into training. This is a boundary on how much weight any single benchmark number deserves when comparing a fully open, inspectable pipeline against a closed, API-only model.

## Visual representation

![Representation and generative models both classify text, but their internal approaches differ](../Hands-On%20Large%20Language%20Models/Images/Fig4-4-task-specific-vs-embedding-classification.png)
*Figure 4-4 (original figure from the book): classifying directly with a task-specific model, versus indirectly through general-purpose embeddings.*

```mermaid
flowchart TD
    A[Movie review text] --> B{Which classification approach?}
    B -->|Task-specific model| C[Pretrained, fine-tuned representation model\noutputs a label directly]
    B -->|Frozen embedding plus classifier| D[Embedding model, frozen\nplus a separately trained classifier]
    B -->|Zero-shot| E[Compare document embedding\nto label-description embeddings, via cosine similarity]
    B -->|Generative model| F[Prompt a generative model\nand parse its text output into a label]
```

![Feature extraction and classification happen in two separate steps](../Hands-On%20Large%20Language%20Models/Images/Fig4-10-feature-extraction-classification-steps.png)
*Figure 4-10 (original figure from the book): embed first, train a lightweight classifier second, keeping the embedding model frozen throughout.*

![The T5 architecture: a full encoder-decoder Transformer](../Hands-On%20Large%20Language%20Models/Images/Fig4-19-t5-architecture.png)
*Figure 4-19 (original figure from the book): T5 stacks 12 encoders and 12 decoders, similar to the original Transformer.*

```mermaid
flowchart LR
    A[Document embedding] --> C[Cosine similarity]
    B1["'A negative movie review' embedding"] --> C
    B2["'A positive movie review' embedding"] --> C
    C --> D[Pick the label\nwith the highest similarity score]
```

## Worked example: built directly in your vault
A runnable copy of the chapter's frozen-embedding-plus-classifier approach sits at [Examples/ch4_embedding_classifier.py](../Hands-On%20Large%20Language%20Models/Examples/ch4_embedding_classifier.py). It loads the `rotten_tomatoes` dataset, embeds every review with `all-mpnet-base-v2`, trains a logistic regression classifier on the frozen embeddings, and prints a classification report, matching the book's own code exactly. Runs on CPU, no GPU required, though slower than the book's GPU-backed timing.

## Real-world implementation guide
1. Run [ch4_embedding_classifier.py](../Hands-On%20Large%20Language%20Models/Examples/ch4_embedding_classifier.py) and confirm your F1 score lands close to the book's 0.85.
2. Try the zero-shot approach: embed the two label descriptions, compute cosine similarity against the test embeddings you already have from step 1, and confirm your F1 score lands close to the book's 0.78.
3. Rewrite the zero-shot label descriptions to be more specific (for example, "a very negative movie review"), rerun the comparison, and confirm whether your F1 score improves, as the chapter's own tip suggests it can.
4. Pick a different embedding model from the MTEB leaderboard and rerun the frozen-embedding-plus-classifier pipeline. Compare the resulting F1 score against `all-mpnet-base-v2`'s.
5. Before moving to Chapter 5, state out loud, without looking back at this note, the four classification approaches covered in this chapter, in order from least to most labeled data needed.

- [ ] Ran the frozen-embedding-plus-classifier example and reproduced a result close to the book's F1 score
- [ ] Implemented zero-shot classification with cosine similarity
- [ ] Compared a different embedding model's F1 score against the book's choice

## What the source does not tell you: community perspective (2026)
- **The MTEB leaderboard the book implicitly points readers toward looks very different in 2026.** The book's own embedding model choice, `all-mpnet-base-v2`, is small and fast but sits well below the current state of the art. By late 2026, Qwen3-Embedding-8B scores near the top of the English MTEB leaderboard with over 95% zero-shot coverage (almost none of its training overlapped the test tasks), and Microsoft's harrier-oss-v1-27b leads the multilingual board. The chapter's "Model Selection" section, which points readers to the MTEB leaderboard as a starting point, remains sound advice. The specific top models it points to now are entirely different. (See [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard).)

## Deeper commentary: how this applies to your setup specifically
You indicated general LLM and NLP learning rather than a specific project. The practical lesson worth carrying forward from this chapter: before reaching for a generative model and prompt engineering, check whether a cheaper frozen-embedding-plus-classifier approach already solves your classification task well. This chapter's own numbers show this cheaper approach beating a task-specific pretrained model and landing within a few points of GPT-3.5, at a fraction of the cost.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State the four classification approaches covered in this chapter, and what each one needs in terms of labeled data.
- [ ] Explain precision, recall, accuracy, and F1 score from memory.
- [ ] Explain how zero-shot classification works with embeddings, with no labeled training data.
- [ ] Set up a working environment that runs [Examples/ch4_embedding_classifier.py](../Hands-On%20Large%20Language%20Models/Examples/ch4_embedding_classifier.py).

## Questions / things to decide for your own vault
- When you reach Chapter 11's coverage of fine-tuning representation models directly, come back and compare that approach's cost and performance against this chapter's frozen-embedding-plus-classifier approach.

## Practice
- Exercises: [[Chapter 4 - Exercises]], Answers: [[Chapter 4 - Exercises - Answers]]
- Quiz: [[Chapter 4 - Quiz]], Answers: [[Chapter 4 - Quiz - Answers]]
- First-principles assignments: [[Chapter 4 - First-Principles Assignments]], Answers: [[Chapter 4 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch4`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [MTEB Leaderboard (Hugging Face)](https://huggingface.co/spaces/mteb/leaderboard)

## Footnotes
Full chapter reference list, using the book's own numbering, selected key citations:
- Bo Pang and Lillian Lee (2005), "Seeing stars: Exploiting class relationships for sentiment categorization with respect to rating scales," arXiv:cs/0506075 (the Rotten Tomatoes dataset's source paper)
- Yinhan Liu et al. (2019), "RoBERTa: A thoroughly optimized BERT pretraining approach," arXiv:1907.11692
- Victor Sanh et al. (2019), "DistilBERT, a distilled version of BERT," arXiv:1910.01108
- Zhenzhong Lan et al. (2019), "ALBERT: A lite BERT for self-supervised learning of language representations," arXiv:1909.11942
- Pengcheng He et al. (2020), "DeBERTa: a BERT variant with decoding-side improvements and disentangled attention," arXiv:2006.03654
- Nils Reimers and Iryna Gurevych (2019), "Sentence-BERT," arXiv:1908.10084
- Colin Raffel et al. (2020), "Exploring the limits of transfer learning with a unified text-to-text transformer" (the T5 paper), Journal of Machine Learning Research 21.1
- Hyung Won Chung et al. (2022), "Scaling instruction-finetuned language models," arXiv:2210.11416 (the Flan-T5 paper)

## Claude's pick: what matters most
- The frozen-embedding-plus-classifier approach beating a task-specific pretrained model, at far lower training cost, is the single most practically useful result in this chapter.
- Zero-shot classification needing only label descriptions, not labeled examples, is worth remembering as a first thing to try whenever labeled data does not exist yet.
- The GPT-3.5 evaluation caveat, that an unknown training dataset makes benchmark comparisons against closed models genuinely uncertain, is a reasoning habit worth carrying into every closed-model benchmark you read from here on.

## Related
- Previous: [[Chapter 3 - Looking Inside Large Language Models]]
- Next: [[Chapter 5 - Text Clustering and Topic Modeling]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
