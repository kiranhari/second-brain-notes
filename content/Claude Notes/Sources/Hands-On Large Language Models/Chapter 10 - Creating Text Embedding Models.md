---
title: "Chapter 10: Creating Text Embedding Models"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 10
tags: [book-notes, llm, embeddings, contrastive-learning, sbert]
status: done
---

# Chapter 10: Creating Text Embedding Models

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 10: "Creating Text Embedding Models." Source: user's uploaded PDF, pages 398 to 445.

> [!summary] One-line takeaway
> Embedding models learn to place similar text close together in vector space mainly through contrastive learning, and the sentence-transformers framework (SBERT) makes this practical to train, fine-tune, and even bootstrap with almost no labeled data.

## Why this matters
This chapter explains how the embedding models used across Chapter 4, Chapter 5, and Chapter 8 actually get built. Chapter 11 reuses this chapter's contrastive learning idea directly inside SetFit, so the two chapters connect tightly.

## Direct quotes from the source
> [!quote] On what makes an embedding "accurate"
> "Typically, we want to capture the semantic nature—the meaning—of documents. If we can capture the core of what the document communicates, we hope to have captured what the document is about."

> [!quote] On contrastive learning
> "Contrastive learning is a technique that aims to train an embedding model such that similar documents are closer in vector space while dissimilar documents are further apart."

> [!quote] On the cross-encoder's overhead problem
> "The number of computations rises quickly when you want to find the highest pair in a collection of 10,000 sentences. That would require n·(n−1)/2 = 49,995,000 inference computations and therefore generates significant overhead."

> [!quote] On hard negatives
> "Instead, we would like to have negatives that are very related to the question but not the right answer. These negatives are called hard negatives."

## The chapter in full (so you never need to go back to the source)

### What an embedding model does
Raw text is hard for a computer to use directly. An embedding model converts text, such as a document, sentence, or phrase, into a numeric vector called an embedding. A good embedding model places documents with similar meaning close together in vector space, and places documents with different meaning far apart. The chapter notes that "similar" does not have to mean "semantically similar." You can also train an embedding model to group text by sentiment instead, so that negative movie reviews cluster together and positive reviews cluster separately, even when their topics overlap. The target property, semantic similarity, sentiment, or something else, comes entirely from the training examples you give the model.

### Contrastive learning
Contrastive learning is the main technique behind most embedding model training. The model learns to pull similar document pairs together in vector space and push dissimilar pairs apart. The chapter frames this through contrastive explanation: a question like "why did the robber rob a bank" makes more sense as "why did he rob a bank instead of obeying the law." Giving a model an alternative, a contrast, teaches it which features matter and which do not. Word2vec (Chapter 1 and Chapter 2) is an early, well-known example of contrastive learning: it treats nearby words as a positive pair and randomly sampled words as a negative pair.

### SBERT and the bi-encoder
Before sentence-transformers, teams built sentence embeddings using a **cross-encoder**: two sentences go into BERT at the same time, separated by a `<SEP>` token, and the model outputs one similarity score. A cross-encoder gives strong accuracy but does not produce reusable embeddings, and it does not scale. Finding the most similar pair among 10,000 sentences needs about 50 million pairwise comparisons.

**Sentence-transformers** (SBERT) solves this with a **bi-encoder**: two identical BERT models, sharing the same weights (a Siamese architecture), each encode one sentence independently into a fixed-size embedding through mean pooling over the token embeddings. Since the weights are shared, you really only need to run one BERT model, once per sentence, and you can compare any two embeddings afterward with a fast vector operation like cosine similarity. During training, the two sentence embeddings and their difference feed into a softmax classifier that gets optimized against the task labels. A bi-encoder is much faster for large-scale comparison, though a cross-encoder generally scores higher when you only need one single comparison at a time.

### Generating training data from NLI datasets
Contrastive learning needs labeled pairs. The chapter uses natural language inference (NLI) datasets, specifically the MNLI corpus inside the GLUE benchmark, which labels sentence pairs as **entailment** (the second sentence follows from the first), **contradiction** (the two sentences conflict), or **neutral** (neither). Entailment pairs become positive examples, and contradiction or neutral pairs become negative examples. The code example loads 50,000 of MNLI's 392,702 pairs to keep training time short, and flags that smaller datasets make training less stable, so a larger dataset is preferable when the data quality holds up.

### Training a model from scratch
The worked example trains an embedding model from a base `bert-base-uncased` checkpoint using `sentence_transformers`'s `SentenceTransformer`, `SentenceTransformerTrainer`, and `SentenceTransformerTrainingArguments` classes. It evaluates the model with the **Semantic Textual Similarity Benchmark (STSB)**, a set of human-labeled sentence pairs scored 1 to 5 (rescaled to 0 to 1 for training). The key output metric is **pearson_cosine**, the Pearson correlation between the model's cosine similarity scores and the human similarity labels. With softmax loss, the first loss function the chapter tries, the model scores 0.59 on this metric. This serves as the chapter's running baseline.

For a full, standardized comparison beyond STSB, the chapter introduces the **Massive Text Embedding Benchmark (MTEB)**: 8 task types across 58 datasets and 112 languages, with a public leaderboard. Running the full MTEB can take hours per model, so the chapter sticks to the lighter STSB benchmark for its own illustrations and only uses MTEB to make the point that broad, standardized evaluation exists.

### Loss functions change performance a great deal
The chapter compares three loss functions on the same MNLI-derived data, holding the base model and training setup fixed:
- **Softmax loss**: an early sentence-transformers loss. Scored 0.59 pearson_cosine in this chapter's test.
- **Cosine similarity loss**: converts entailment to a similarity label of 1, and neutral or contradiction to 0, then directly optimizes the cosine similarity between sentence pairs against that label. Scored 0.72, a large jump over softmax loss.
- **Multiple negatives ranking (MNR) loss**, also called InfoNCE or NTXentLoss: builds anchor-positive-negative triplets (using MNLI's entailment pairs as anchor-positive, plus a randomly sampled hypothesis as the negative), then treats the task as picking the right positive out of a batch of candidates using cross-entropy loss. Scored 0.80, the best of the three, because the ranking task forces the model to learn finer distinctions. The chapter notes that MNR loss benefits from larger batch sizes, since a bigger batch makes the "pick the right match" task harder and more informative.

The chapter distinguishes three qualities of negative examples for ranking losses: **easy negatives** (randomly sampled, usually unrelated), **semi-hard negatives** (found by embedding similarity, related in topic but not a true match), and **hard negatives** (closely related to the question, but still the wrong answer). Hard negatives force the model to learn more precise representations, and generally give the biggest performance gain, at the cost of being harder to generate.

### Fine-tuning instead of training from scratch
Training from scratch is costly. Fine-tuning an existing sentence-transformers model, for example `all-MiniLM-L6-v2`, on your own data is usually cheaper and often performs better, since the starting model already carries broad semantic knowledge. In the chapter's own test, fine-tuning this pretrained model with MNR loss reached 0.85 pearson_cosine, the highest score in the chapter, though the authors flag that the comparison is not entirely fair: that pretrained model was already trained on the full MNLI dataset, not the 50,000-row subset used here.

### Augmented SBERT: fine-tuning with very little labeled data
Many embedding models train on over a billion sentence pairs, a scale most teams cannot gather themselves. **Augmented SBERT** addresses this with a four-step process: (1) fine-tune a slow but accurate cross-encoder on a small labeled "gold" dataset, (2) generate new, unlabeled sentence pairs, (3) label those new pairs using the fine-tuned cross-encoder, producing a larger "silver" dataset, (4) train a fast bi-encoder on the combined gold plus silver data. In the chapter's test, using only 10,000 gold-labeled rows (20 percent of the earlier 50,000-row experiment) plus cross-encoder-labeled silver data reached 0.71 pearson_cosine, nearly matching the 0.72 score the earlier experiment got from the full 50,000 labeled rows. This shows that a cross-encoder's labeling effort can substitute for a large amount of human labeling.

### Unsupervised training with TSDAE
Not every project has labeled pairs at all. **TSDAE** (Transformer-based Sequential Denoising Auto-Encoder) trains an embedding model with no labels. It removes a percentage of words from an input sentence to create a "damaged" version, encodes the damaged sentence into one embedding (using `[CLS]`-token pooling rather than mean pooling, since mean pooling loses position information), then a decoder tries to reconstruct the original, undamaged sentence from that single embedding. A more accurate embedding produces a more accurate reconstruction, so this reconstruction pressure teaches the encoder to compress meaning efficiently. The chapter's TSDAE test reached 0.70 pearson_cosine, a strong result given that it used no labels at all. The encoder's weights are tied to the decoder's weights during training, so updating one updates the other.

### Domain adaptation
When a pretrained embedding model's training data does not match your actual data's vocabulary or subject matter, an unsupervised method like TSDAE can first adapt the model to your target domain (**adaptive pretraining**), before a second fine-tuning step, supervised or Augmented SBERT, adapts it further to the target task. Out-of-domain fine-tuning data still helps at this second step, since the first, unsupervised step already exposed the model to the target domain's vocabulary.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter score (STSB pearson_cosine) |
|---|---|---|
| Cross-encoder | Two sentences processed together, outputs one similarity score, no reusable embedding | n/a |
| Bi-encoder (SBERT) | Two sentences processed independently with shared weights, each produces a reusable embedding | n/a |
| Contrastive learning | Trains a model by contrasting similar and dissimilar pairs | n/a |
| NLI (entailment, contradiction, neutral) | Labels describing whether one sentence follows from, conflicts with, or is unrelated to another | n/a |
| STSB | A human-labeled benchmark of sentence-pair similarity scores, used as the chapter's main evaluation | n/a |
| MTEB | A broad benchmark spanning 8 task types, 58 datasets, and 112 languages | n/a |
| Softmax loss | An early sentence-transformers loss function | 0.59 |
| Cosine similarity loss | Optimizes cosine similarity directly against a 0 to 1 similarity label | 0.72 |
| MNR (multiple negatives ranking) loss | Ranks the correct positive among candidates in a batch using cross-entropy | 0.80 |
| Fine-tuned pretrained model with MNR loss | Starts from an existing sentence-transformers model instead of base BERT | 0.85 |
| Hard negative | A wrong answer that is still closely related to the question | n/a |
| Augmented SBERT | Uses a cross-encoder to label extra data for bi-encoder training | 0.71 (with 20 percent of the labeled data) |
| TSDAE | Unsupervised training by reconstructing a "damaged" sentence from its embedding | 0.70 (no labels) |
| Domain adaptation | Updating an embedding model to a new subject area or vocabulary | n/a |

## Explain it in plain words (the Feynman test)
Picture a librarian who needs to shelve every book by topic, without reading the whole book. The librarian's trick: hold up two books at a time and ask, "do these belong near each other, or far apart?" After doing this thousands of times, the librarian builds an instinct, a mental map where similar books land close together. That instinct is what an embedding model learns, and each pair of books is what contrastive learning calls a positive or negative pair.

A cross-encoder is like asking a very careful expert to compare two specific books side by side every single time, which gives a great answer but does not scale if you have 10,000 books. A bi-encoder is like giving every book its own fixed "shelf code" once, so you can compare any two books instantly afterward just by comparing their codes.

Hard negatives work like a tricky quiz question. A question that pairs "capital of France" with "capital of Germany" teaches more than one that pairs "capital of France" with "a recipe for soup," because the model has to learn the actual distinguishing detail, not just notice two completely unrelated topics.

TSDAE is like a word puzzle. You rip some words out of a sentence, and a model has to guess the sentence back from what is left. The only way to guess well, over and over, is to actually understand what the sentence means, and that understanding is exactly what ends up stored in the embedding.

## First-principles breakdown
The chapter's central claim: contrastive learning, specifically with harder negatives and ranking-style losses, produces better embeddings than naive labeled-pair training, and this holds even with little or no labeled data.

**Ground truths this depends on.** First, a model only receives a learning signal where its current predictions are wrong or uncertain. A negative pair the model already places far apart gives almost no gradient signal, since the model already "knows" the answer. A hard negative, one the model currently places close by mistake, forces a real update. This explains why hard negatives outperform easy negatives: they are the pairs that carry the most information per training step. Second, a ranking task (pick the right match among several candidates) is strictly harder than a binary task (is this pair similar or not), so it demands a finer-grained embedding space to solve correctly. This explains the pattern softmax loss (0.59) to cosine similarity loss (0.72) to MNR ranking loss (0.80): each step adds a harder, more informative training signal. Third, a pretrained model already encodes general-purpose semantic structure from a much larger, broader training run. Fine-tuning that structure toward a narrower target needs less new data than building the same structure from nothing, which is the mechanism behind the fine-tuned model's 0.85 score and behind Augmented SBERT's near-full performance using only 20 percent of the labeled data.

**What is backed by evidence versus asserted.** The chapter's own numbers directly support the loss-function ranking (0.59, 0.72, 0.80) and the fine-tuning advantage (0.85), since these come from matched experiments on the same data. The claim that hard negatives "generally" improve performance more than easy negatives is stated as a rule of thumb, with one concrete illustrative example (Amsterdam population), rather than measured head to head inside this chapter with a controlled comparison.

**A boundary worth flagging.** TSDAE's reconstruction task assumes that a sentence's meaning can be recovered from a single fixed-size embedding, the same compression limit flagged in the Chapter 1 note for RNN context vectors. For a long or information-dense sentence, a single embedding has less room to capture every detail, so TSDAE's unsupervised signal likely degrades on longer or denser sentences in a way the chapter's short, simple MNLI-derived examples would not reveal. The chapter does not test this boundary directly.

## Visual representation

![Contrastive learning teaches similarity and dissimilarity through grouped examples](../Hands-On%20Large%20Language%20Models/Images/Fig10-4-contrastive-learning.png)
*Figure 10-4 (original figure from the book): contrastive learning presents groups of similar and dissimilar documents to teach a model what distinguishes them.*

```mermaid
flowchart LR
    A[Anchor sentence] -->|similar to| P[Positive example]
    A -->|dissimilar to| N[Negative example]
    P --> Pull[Pulled closer in vector space]
    N --> Push[Pushed farther in vector space]
```

![SBERT's Siamese bi-encoder architecture](../Hands-On%20Large%20Language%20Models/Images/Fig10-7-sbert-siamese-biencoder.png)
*Figure 10-7 (original figure from the book): two identical, weight-sharing BERT models each encode one sentence, producing embeddings that get compared afterward.*

```mermaid
flowchart TB
    subgraph Cross["Cross-encoder"]
        S1[Sentence 1] --> CE["BERT\n(both sentences together)"]
        S2[Sentence 2] --> CE
        CE --> Score["One similarity score\nno reusable embedding"]
    end
    subgraph Bi["Bi-encoder, SBERT"]
        T1[Sentence 1] --> B1["BERT (shared weights)"]
        T2[Sentence 2] --> B2["BERT (shared weights)"]
        B1 --> E1["Embedding 1\nreusable"]
        B2 --> E2["Embedding 2\nreusable"]
        E1 --> Cos["Cosine similarity\ncomputed later, fast"]
        E2 --> Cos
    end
```

![Augmented SBERT: gold data trains a cross-encoder that labels silver data](../Hands-On%20Large%20Language%20Models/Images/Fig10-12-augmented-sbert-pipeline.png)
*Figure 10-12 (original figure from the book): a small gold dataset trains a cross-encoder, which then labels a larger unlabeled set to produce a silver dataset, and both train the final bi-encoder.*

![TSDAE reconstructs a damaged sentence from its own embedding](../Hands-On%20Large%20Language%20Models/Images/Fig10-13-tsdae-architecture.png)
*Figure 10-13 (original figure from the book): a sentence with words removed is encoded, then a decoder tries to reconstruct the original sentence from that single embedding.*

```mermaid
flowchart LR
    Gold["Gold dataset\nsmall, fully labeled"] -->|step 1| CE["Train cross-encoder"]
    CE -->|step 2, 3| Silver["Label new pairs\nSilver dataset"]
    Gold --> Combined["Gold + Silver"]
    Silver --> Combined
    Combined -->|step 4| BiEnc["Train bi-encoder (SBERT)"]
```

## Worked example: built directly in your vault
Saved a runnable, trimmed version of the chapter's cosine similarity loss training example at [Examples/ch10_embedding_training.py](../Hands-On%20Large%20Language%20Models/Examples/ch10_embedding_training.py). It loads a small MNLI slice, maps entailment versus neutral/contradiction labels to a 0 to 1 similarity score, and trains `bert-base-uncased` with `CosineSimilarityLoss`, matching the chapter's own code path. Needs `sentence-transformers`, `datasets`, and a GPU for a reasonable run time, though the script runs (slowly) on CPU too for a quick correctness check with a tiny row count.

## Real-world implementation guide
1. Install `sentence-transformers` and `datasets`, then run [ch10_embedding_training.py](../Hands-On%20Large%20Language%20Models/Examples/ch10_embedding_training.py) with a small `num_train_epochs` and a reduced row count, to confirm the full pipeline (data, loss, trainer, evaluator) runs end to end before scaling up.
2. Swap `losses.CosineSimilarityLoss` for `losses.MultipleNegativesRankingLoss` and compare the resulting STSB `pearson_cosine` score, to see the chapter's own softmax-to-cosine-to-MNR improvement for yourself.
3. If you have a specific domain (legal text, medical notes, internal product documentation), do not train from scratch. Start from a pretrained sentence-transformers model and fine-tune it on a small labeled sample from your domain, following the chapter's fine-tuning section.
4. If you have very little labeled data, apply Augmented SBERT: label a small gold set by hand, train a cross-encoder on it, then use that cross-encoder to label a larger unlabeled set before training your final bi-encoder.
5. If you have no labeled data at all, start with TSDAE for adaptive pretraining on your raw, in-domain text, then apply one of the supervised methods above as a second fine-tuning step.

- [ ] Ran the chapter's cosine similarity loss example end to end
- [ ] Compared cosine similarity loss against MNR loss on the same data
- [ ] Can explain, from memory, why hard negatives improve embedding quality more than easy negatives

## What the source does not tell you: community perspective (2026)
- **The open-weight embedding gap closed, and the leaderboard itself grew more specialized.** As of November 2026, the MTEB leaderboard split into three separate boards (English, Multilingual MMTEB, and a retrieval-focused RTEB). Open-weight models such as Qwen3-Embedding-8B, NV-Embed-v2, and GTE-Qwen2-7B now match or beat leading closed embedding APIs on MTEB v2, including Gemini's embedding model and OpenAI's text-embedding-3 line. This updates the chapter's framing of MTEB as a single unified benchmark. A Hacker News commenter quoted in this research also warned that MTEB rankings can be gamed and do not always reflect real-world retrieval performance, a caution worth carrying into any benchmark score, including the chapter's own STSB numbers. (See [Ailog RAG, "MTEB 2026: State of the Embeddings Benchmark"](https://app.ailog.fr/en/blog/news/rag-benchmark-mteb-2026) and [Hugging Face, MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard).)
- **Augmented SBERT's core idea, using a strong model to generate training labels for a faster model, is now a standard pattern, not a niche technique.** The underlying logic the chapter introduces here (a slow, accurate model labels data for a fast, deployable model) reappears constantly in 2026 under names like "LLM-as-a-labeler" or synthetic data distillation, now often using a general-purpose LLM instead of a fine-tuned cross-encoder as the labeling model.

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The one idea from this chapter worth carrying forward regardless of project: a labeled-pair budget of a few thousand gold examples, combined with Augmented SBERT or a strong pretrained starting model, gets you most of the way to a model trained on vastly more labeled data. That changes the calculation of when a small team can reasonably attempt to build a custom embedding model at all.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State from memory why a bi-encoder scales to large collections better than a cross-encoder, and why a cross-encoder still wins on raw accuracy for a single comparison.
- [ ] State from memory the three negative-example qualities (easy, semi-hard, hard) and why hard negatives generally help the most.
- [ ] Set up a working environment that can run [ch10_embedding_training.py](../Hands-On%20Large%20Language%20Models/Examples/ch10_embedding_training.py).
- [ ] Know which of the four training paths (from scratch, fine-tune a pretrained model, Augmented SBERT, TSDAE) fits your own data situation: large labeled data, small labeled data, or no labeled data.

## Questions / things to decide for your own vault
- Do you expect to train or fine-tune an embedding model for a specific domain soon? If so, note which of the four training paths in this chapter (from scratch, fine-tune, Augmented SBERT, TSDAE) matches your current labeled-data budget.

## Practice
- Exercises: [[Chapter 10 - Exercises]], Answers: [[Chapter 10 - Exercises - Answers]]
- Quiz: [[Chapter 10 - Quiz]], Answers: [[Chapter 10 - Quiz - Answers]]
- First-principles assignments: [[Chapter 10 - First-Principles Assignments]], Answers: [[Chapter 10 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch10`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [Ailog RAG: MTEB 2026, State of the Embeddings Benchmark](https://app.ailog.fr/en/blog/news/rag-benchmark-mteb-2026)
- [Hugging Face: MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard)

## Footnotes
[^1]: Full chapter reference list, using the book's own numbering:
- Alan Garfinkel, "Forms of Explanation: Rethinking the Questions in Social Theory," Yale University Press (1982)
- Tim Miller, "Contrastive explanation: A structural-model approach," The Knowledge Engineering Review 36 (2021): e14
- Nils Reimers and Iryna Gurevych, "Sentence-BERT: Sentence embeddings using Siamese BERT-networks," arXiv:1908.10084 (2019)
- Jeffrey Pennington, Richard Socher, and Christopher D. Manning, "GloVe: Global vectors for word representation," EMNLP (2014)
- Niklas Muennighoff et al., "MTEB: Massive Text Embedding Benchmark," arXiv:2210.07316 (2022)
- Matthew Henderson et al., "Efficient natural language response suggestion for smart reply," arXiv:1705.00652 (2017)
- Aaron van den Oord, Yazhe Li, and Oriol Vinyals, "Representation learning with contrastive predictive coding," arXiv:1807.03748 (2018)
- Ting Chen et al., "A simple framework for contrastive learning of visual representations," ICML (2020)
- Nandan Thakur et al., "Augmented SBERT: Data augmentation method for improving bi-encoders for pairwise sentence scoring tasks," arXiv:2010.08240 (2020)
- Tianyu Gao, Xingcheng Yao, and Danqi Chen, "SimCSE: Simple contrastive learning of sentence embeddings," arXiv:2104.08821 (2021)
- Fredrik Carlsson et al., "Semantic re-tuning with Contrastive Tension," ICLR (2021)
- Kexin Wang, Nils Reimers, and Iryna Gurevych, "TSDAE: Using Transformer-based Sequential Denoising Auto-Encoder for unsupervised sentence embedding learning," arXiv:2104.06979 (2021)
- Kexin Wang et al., "GPL: Generative Pseudo Labeling for unsupervised domain adaptation of dense retrieval," arXiv:2112.07577 (2021)

## Claude's pick: what matters most
- The loss-function comparison (softmax 0.59, cosine similarity 0.72, MNR 0.80, fine-tuned MNR 0.85) is the clearest, most concrete demonstration in the whole book of how much a training choice, separate from model size or architecture, can move a result.
- Augmented SBERT's gold-plus-silver pattern is worth remembering well beyond embeddings. It is a general recipe for stretching a small labeled dataset using a slower, more accurate model as the labeler.
- The boundary flagged in the First-principles breakdown, TSDAE's reliance on a single fixed-size embedding to reconstruct a whole sentence, connects directly back to the compression limit discussed in the Chapter 1 note for RNN context vectors.

## Related
- Previous: [[Chapter 9 - Multimodal Large Language Models]]
- Next: [[Chapter 11 - Fine-Tuning Representation Models for Classification]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
