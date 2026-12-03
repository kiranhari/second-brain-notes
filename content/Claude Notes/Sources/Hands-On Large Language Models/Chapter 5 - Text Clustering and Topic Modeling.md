---
title: "Chapter 5: Text Clustering and Topic Modeling"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 5
tags: [book-notes, llm, nlp, clustering, topic-modeling, bertopic]
status: done
---

# Chapter 5: Text Clustering and Topic Modeling

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 5: "Text Clustering and Topic Modeling." Source: user's uploaded PDF, pages 191 to 232.

> [!summary] One-line takeaway
> A three-step pipeline, embed documents, reduce their dimensionality, then cluster them, groups similar text with no labels at all, and BERTopic extends this same pipeline into topic modeling by turning each cluster into a set of ranked keywords or an LLM-generated label.

## Why this matters
Classification needs labels. Clustering does not. This chapter shows how encoder embeddings, classic bag-of-words, and generative LLMs combine into one modular pipeline. Chapter 4 covered classification with labels. Chapter 6 moves from this chapter's LLM-generated topic labels into prompt engineering in general.

## Direct quotes from the source
> [!quote] On why clustering matters even in a classification-heavy field
> "Although supervised techniques, such as classification, have reigned supreme over the last few years in the industry, the potential of unsupervised techniques such as text clustering cannot be understated."

> [!quote] On the three-step clustering pipeline
> "1. Convert the input documents to embeddings with an embedding model. 2. Reduce the dimensionality of embeddings with a dimensionality reduction model. 3. Find groups of semantically similar documents with a cluster model."

> [!quote] On why dimensionality reduction loses information
> "Dimensionality reduction techniques, however, are not flawless. They do not perfectly capture high-dimensional data in a lower-dimensional representation. Information will always be lost with this procedure."

> [!quote] On BERTopic's modularity, in the authors' own words
> "You can think of this modularity as building with Lego blocks; each part of the pipeline is completely replaceable with another, similar algorithm."

> [!quote] On the limit of bag-of-words-based topic keywords
> "Words in the original model, like nmt (topic 3), which stands for neural machine translation, are removed as the model could not properly represent the entity. For domain experts, these abbreviations are highly informative."

## The chapter in full (so you never need to go back to the source)

### Clustering versus classification
Classification needs labeled data. Text clustering groups documents by meaning with no labels at all. This chapter runs its examples on 44,949 ArXiv abstracts from the cs.CL (Computation and Language) category, covering 1991 to 2024. Clustering supports several uses beyond basic grouping: finding outliers, speeding up manual labeling, and catching documents with the wrong label.

Topic modeling builds on clustering. It assigns each cluster a set of keywords, or ideally one overarching label, instead of leaving the user to read every document in a cluster by hand.

### The three-step clustering pipeline
**Step 1, embedding.** Each document becomes a vector that tries to capture its meaning. The book picks `thenlper/gte-small` from the MTEB leaderboard (introduced in Chapter 4), chosen for a strong clustering score plus small size for fast inference. Each of the 44,949 abstracts becomes a 384-value vector.

**Step 2, dimensionality reduction.** High-dimensional embeddings make clustering hard, since the number of possible value combinations grows fast as dimensions increase. This step compresses the embeddings into far fewer dimensions while preserving their overall structure as well as it can. The book picks UMAP (Uniform Manifold Approximation and Projection) over the older PCA (Principal Component Analysis), since UMAP handles nonlinear relationships better. The book reduces the 384 dimensions down to 5, the range the authors recommend for keeping global structure (5 to 10 dimensions). This step always loses some information. Nothing fully preserves a high-dimensional structure in fewer dimensions.

**Step 3, clustering.** The book picks a density-based algorithm, HDBSCAN (Hierarchical Density-Based Spatial Clustering of Applications with Noise), over a centroid-based algorithm like k-means. k-means needs you to set the number of clusters in advance. HDBSCAN finds the number of clusters on its own, and it marks documents that fit no cluster well as outliers rather than forcing them in. Running HDBSCAN on the ArXiv data produces 156 clusters. A smaller `min_cluster_size` setting produces more, smaller clusters.

### Inspecting and visualizing clusters
The book inspects cluster 0 by hand and finds it full of documents about sign language translation, confirming the pipeline grouped genuinely related work. To confirm the clustering at a larger scale, the book reduces the embeddings again, this time to 2 dimensions, and plots every document as a point, with outliers shown separately in gray. The authors stress that any 2D plot is an approximation. A visual plot can make clusters look closer together or further apart than they are. Reading the documents by hand stays part of real cluster analysis, not an optional extra step.

### From clustering to topic modeling with BERTopic
Traditional topic modeling, for example latent Dirichlet allocation (LDA), scores every word in the vocabulary against every topic using a word-frequency distribution built from plain bag-of-words. This approach ignores word order, context, and meaning entirely.

BERTopic takes a different two-step approach:
1. Run the same embed, reduce, cluster pipeline from earlier in the chapter to produce semantically similar document groups.
2. Represent each cluster as a topic using a bag-of-words count, but at the cluster level rather than the document level, called c-TF (class-based term frequency). The book then applies c-TF-IDF (class-based term frequency, inverse document frequency): it multiplies each word's c-TF value by an IDF weight that downweights words common across every cluster (stop words like "the") and upweights words specific to one cluster.

The two steps stay independent of each other. You can swap the embedding model, the dimensionality reduction method, or the clustering algorithm (for example trading HDBSCAN for k-means to remove outliers) with no change needed to the c-TF-IDF step. The authors describe every piece of the pipeline as a replaceable Lego block. BERTopic supports many pipeline variants built on this modularity: guided, semi-supervised, hierarchical, dynamic, multimodal, multi-aspect, online and incremental, and zero-shot topic modeling.

Running `BERTopic(...).fit(abstracts, embeddings)` on the ArXiv data and calling `get_topic_info()` produces 155 real topics plus one outlier bucket (labeled `-1`), each named by its top four c-TF-IDF keywords, for example `0_speech_asr_recognition_end`. `get_topic(0)` returns the full ranked keyword list for that topic, and `find_topics("topic modeling")` finds the most similar existing topic to a search phrase by embedding similarity.

### Fine-tuning topic representations: three "Lego blocks"
The plain c-TF-IDF keyword list has two weaknesses: it can still include near-duplicate words, and it says nothing about meaning. The book layers three representation models on top, each swappable with `update_topics()`, with no need to rerun clustering:

**KeyBERTInspired.** Compares each topic's average document embedding against the embeddings of candidate keywords, then reranks keywords by that similarity. This tends to clear out stop words well, but it can also drop meaningful domain-specific abbreviations (the book's own example: "nmt" for "neural machine translation" gets dropped, even though it is highly informative to an expert reader).

**Maximal marginal relevance (MMR).** Takes an initial, larger keyword set (for example 30) and iteratively picks a smaller, more diverse subset (for example 10), dropping near-duplicate words like having both "summary" and "summaries" in the same topic. A diversity parameter controls how aggressively it drops similar words.

**Text generation (LLM labeling).** Instead of reranking keywords, this approach prompts a generative model with a topic's keywords and a handful of its most representative documents, then asks the model to write a short label. The book tries this with Flan-T5-small first (mixed results, for example a vague "Science/Tech" label for a biomedical topic) and then with GPT-3.5-turbo (clearly better results, for example "Advancements in Aspect-Based Sentiment Analysis" for a sentiment topic). This step runs once per topic, not once per document, so it stays cheap even for a dataset with millions of documents and only hundreds of topics. The authors recommend generating multiple representations side by side (for example c-TF-IDF, KeyBERTInspired, and an LLM label together) rather than trusting any single representation alone.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter role |
|---|---|---|
| Text clustering | Grouping documents by meaning with no labels | The chapter's core unsupervised task |
| Embedding (clustering context) | A vector meant to capture a document's meaning, used as the clustering feature | Pipeline step 1 |
| Dimensionality reduction | Compressing a high-dimensional embedding into fewer dimensions while keeping overall structure | Pipeline step 2 |
| UMAP | A nonlinear dimensionality reduction method, preferred here over PCA | Used to reduce embeddings to 5 (or 2, for plotting) dimensions |
| HDBSCAN | A density-based clustering algorithm that finds its own cluster count and marks outliers | Pipeline step 3 |
| Outlier (clustering context) | A document that fits no cluster well, left unassigned rather than forced in | HDBSCAN's `-1` label |
| Topic modeling | Assigning keywords or a label to a cluster, to describe its shared theme | Builds on clustering |
| c-TF-IDF | Class-based term frequency, inverse document frequency, a cluster-level bag-of-words weighting | BERTopic's core topic representation |
| KeyBERTInspired | Reranks topic keywords by embedding similarity to the topic's average document | A representation model (Lego block) |
| Maximal marginal relevance (MMR) | Picks a diverse keyword subset, dropping near-duplicate words | A representation model (Lego block) |
| LLM topic labeling | Prompts a generative model with keywords and sample documents to write a short label | A representation model (Lego block) |

## Explain it in plain words (the Feynman test)
Picture a huge pile of unlabeled index cards, each with one article summary on it. You want to sort them into piles of similar articles, with no answer key to check against. First, you turn each card into a list of numbers that captures what the article is about, the embedding. Those lists are long, so you shrink them down to a handful of numbers each, keeping the overall shape of how the cards relate to each other, the dimensionality reduction step. Then you sort the shrunk number lists into piles of cards that sit close together, the clustering step. Afterward, you want a label for each pile. You could count which words show up most inside each pile, giving you a rough keyword tag, or you could hand a pile of cards and its top words to a smart assistant and ask it to write a short title for the pile. That is topic modeling: clustering, plus a label.

## First-principles breakdown
The chapter's central claim: a pipeline of embed, reduce, cluster groups documents by meaning better than a method built directly on raw word counts, and BERTopic's cluster-level bag-of-words, c-TF-IDF, describes those clusters well without needing labels.

**Ground truths this depends on.** First, a Transformer-based embedding captures more of a word's or document's meaning than a raw word count does, since the embedding model trained specifically to place semantically similar text close together in vector space (this is the same property Chapter 1 and Chapter 2 cover for word and sentence embeddings). Second, clustering algorithms generally perform worse as dimensionality grows, a real and well-documented property sometimes called the curse of dimensionality, so compressing before clustering is not just convenience, it changes whether the clustering step can find real structure at all. Third, a density-based method that can decline to assign a point to any cluster produces a more honest grouping than a method that forces every point into some cluster, specifically for messy, real-world text, where some documents genuinely do not belong to any tight group.

**What is backed by evidence versus asserted.** The book backs the "embeddings beat bag-of-words for finding semantic clusters" claim with a concrete example: the sign-language cluster the authors inspect by hand genuinely groups related documents, which plain word-count similarity likely misses, since these documents often use different specific vocabulary while sharing the same underlying topic. The claim that c-TF-IDF "describes" a cluster well is weaker, and the chapter itself admits the weakness directly: bag-of-words-based keyword labels can drop informative domain terms (the "nmt" example) and can read as redundant or vague, which is exactly why the authors add three further representation layers on top rather than treating raw c-TF-IDF as sufficient.

**A hidden assumption worth flagging.** The whole pipeline assumes that embedding similarity in vector space lines up with topical similarity as a human reader judges it. This usually holds, but it is an assumption, not a guarantee, and the book's own warning about 2D visualization, that a projection can push clusters artificially together or apart, is really a specific case of a bigger point: distance in an embedding space is a proxy for meaning, not meaning itself, and every step of this pipeline inherits whatever errors that proxy makes.

**A boundary condition.** This pipeline's reliance on an LLM for the final labeling step, as the Community perspective section below notes, trades determinism for readability. A plain c-TF-IDF label is reproducible: run it twice, get the same keywords. An LLM-generated label can vary between runs, since the underlying model is generative rather than deterministic. For a use case where you need the exact same topic label every time you rerun the pipeline, for example in a regulated reporting context, that trade-off can fail to fit.

## Visual representation

![Clustering unstructured text into groups](../Hands-On%20Large%20Language%20Models/Images/Fig5-1-clustering-overview.png)
*Figure 5-1 (original figure from the book): clustering groups unstructured documents by similarity with no labels.*

```mermaid
flowchart LR
    A[Documents] -->|Step 1: embed| B[Embeddings\n384 dimensions]
    B -->|Step 2: UMAP| C[Reduced embeddings\n5 dimensions]
    C -->|Step 3: HDBSCAN| D[Clusters\nplus outliers]
```

![Topics as keyword sets](../Hands-On%20Large%20Language%20Models/Images/Fig5-9-topic-keywords.png)
*Figure 5-9 (original figure from the book): a topic is traditionally represented as a ranked set of keywords, not a single label.*

![The full BERTopic pipeline](../Hands-On%20Large%20Language%20Models/Images/Fig5-16-bertopic-full-pipeline.png)
*Figure 5-16 (original figure from the book): BERTopic's two main stages, clustering, then topic representation with c-TF-IDF.*

```mermaid
flowchart TB
    subgraph Stage1["Stage 1: clustering"]
        A1[Embed] --> A2[Reduce dimensionality] --> A3[Cluster]
    end
    subgraph Stage2["Stage 2: topic representation"]
        B1[c-TF-IDF\ncluster-level bag-of-words] --> B2["Representation model\nKeyBERTInspired, MMR, or LLM labeling"]
    end
    A3 --> B1
```

![BERTopic's modular, swappable pipeline](../Hands-On%20Large%20Language%20Models/Images/Fig5-17-bertopic-modularity.png)
*Figure 5-17 (original figure from the book): every stage of BERTopic is a swappable Lego block, including the embedding model, the clustering algorithm, and the representation layer.*

![Using an LLM to label a topic from its keywords and documents](../Hands-On%20Large%20Language%20Models/Images/Fig5-23-text-generation-labeling.png)
*Figure 5-23 (original figure from the book): a prompt built from a topic's top documents and keywords, sent to a generative model to produce a short label.*

## Worked example: built directly in your vault
Saved a small runnable script at [Examples/ch5_bertopic_pipeline.py](Examples/ch5_bertopic_pipeline.py). It builds the full embed, reduce, cluster, c-TF-IDF pipeline on a tiny inline text sample (no ArXiv download needed), confirms it produces at least one real topic, and prints the resulting topic keywords. It needs `pip install bertopic umap-learn hdbscan sentence-transformers`.

## Real-world implementation guide
1. Install `bertopic`, `sentence-transformers`, `umap-learn`, and `hdbscan`.
2. Run [Examples/ch5_bertopic_pipeline.py](Examples/ch5_bertopic_pipeline.py) on a small text sample to confirm your environment runs the full pipeline end to end.
3. Swap in your own set of documents (for example your own notes, or a set of support tickets) and inspect `get_topic_info()` to see whether the clusters match your own intuition about what groups belong together.
4. Try KeyBERTInspired and MMR as representation models on the same data, using `update_topics()`, and compare the keyword lists side by side, the same way the chapter's `topic_differences()` helper does.
5. If you have access to an LLM API, try the text-generation labeling approach on one or two topics, and judge for yourself whether the generated label adds real clarity or just sounds confident while hiding real nuance (see Community perspective below).

- [ ] Ran the chapter's clustering pipeline end to end on sample data
- [ ] Inspected at least one cluster by hand and judged whether it made sense
- [ ] Compared at least two representation models (c-TF-IDF, KeyBERTInspired, or MMR) on the same topic

## What the source does not tell you: community perspective (2026)
- **BERTopic's embed, reduce, cluster backbone stayed the standard, with LLM labeling layered on top rather than replacing it.** As of 2026, the pipeline this chapter teaches, sentence-transformer embeddings, UMAP, HDBSCAN, then c-TF-IDF, remains the dominant backbone for large-scale, reproducible topic modeling. LLM-based representation models (the book's own text-generation Lego block) are now a well-established optional layer, not a replacement for the clustering stage.
- **A newer technique, LLM-assisted topic reduction, goes beyond labeling into merging topics.** Research moved past plain labeling of clusters into using an LLM to review an initial BERTopic run's keywords or labels, then iteratively identify and merge overlapping topics. This approach outperforms plain agglomerative merging on topic coherence and diversity, at a higher compute cost.
- **A newer, fully LLM-driven clustering approach exists for small corpora, trading determinism for readability.** Instead of embedding and clustering mathematically, some 2024-to-2026 approaches have an LLM group documents directly through prompting. This produces more readable groupings for small document sets, but the grouping can change between runs at a rate the statistical pipeline in this chapter never does, since the LLM step is generative rather than deterministic. This directly confirms the boundary condition flagged in the First-principles breakdown above.
- **A real caution on LLM labels applies directly to this chapter's GPT-3.5 example.** Current practitioner guidance treats LLM-written topic labels as assistive summaries, not as ground truth, since a generated label can sound precise and confident while flattening a real distinction the plain keyword list would have preserved. (See [Henkel Data and Analytics, "Topic Modeling in the Era of Embeddings and LLMs"](https://medium.com/henkel-data-and-analytics/topic-modeling-in-the-era-of-embeddings-and-llms-fb9c9fe8f1d0) and [arXiv, "LLM-Assisted Topic Reduction for BERTopic on Social Media Data"](https://arxiv.org/html/2509.19365v1).)

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The transferable habit from this chapter: whenever you cluster or label anything automatically, inspect a sample of the real underlying items by hand before trusting the automatic grouping or label, the same way the book inspects cluster 0's documents directly rather than trusting the 2D plot alone.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] State the three-step clustering pipeline from memory: embed, reduce, cluster.
- [ ] Explain the difference between c-TF-IDF and plain bag-of-words, and why the "class-based" part matters.
- [ ] Name at least two of BERTopic's three representation models (KeyBERTInspired, MMR, text generation) and when each one helps.
- [ ] Set up a working BERTopic pipeline on a small text sample, done via [Examples/ch5_bertopic_pipeline.py](Examples/ch5_bertopic_pipeline.py).

## Questions / things to decide for your own vault
- Do you have a real document set of your own, for example your own notes or a support-ticket archive, worth running through this pipeline as a hands-on exercise beyond the book's ArXiv example?

## Practice
- Exercises: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Exercises]], Answers: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Quiz]], Answers: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - First-Principles Assignments]], Answers: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch5`. See [[Hands-On Large Language Models - Flashcards]]

## Video
Maarten Grootendorst, this book's co-author and BERTopic's creator, maintains the official BERTopic documentation and tutorials. See the [BERTopic GitHub repository](https://github.com/MaartenGr/BERTopic) for the author's own usage guides and best-practices documentation referenced directly in this chapter.

## Sources (external, beyond the original material)
- [Henkel Data and Analytics: Topic Modeling in the Era of Embeddings and LLMs](https://medium.com/henkel-data-and-analytics/topic-modeling-in-the-era-of-embeddings-and-llms-fb9c9fe8f1d0)
- [arXiv: LLM-Assisted Topic Reduction for BERTopic on Social Media Data](https://arxiv.org/html/2509.19365v1)
- [BERTopic GitHub repository](https://github.com/MaartenGr/BERTopic)

## Footnotes
Full chapter reference list, using the book's own numbering:
- Hotelling (1933), "Analysis of a complex of statistical variables into principal components," Journal of Educational Psychology 24.6
- McInnes, Healy, and Melville (2018), "UMAP: Uniform Manifold Approximation and Projection for dimension reduction," arXiv:1802.03426
- McInnes, Healy, and Astels (2017), "hdbscan: Hierarchical density based clustering," Journal of Open Source Software 2.11
- Ester et al. (1996), "A density-based algorithm for discovering clusters in large spatial databases with noise," KDD'96
- Blei, Ng, and Jordan (2003), "Latent Dirichlet allocation," Journal of Machine Learning Research 3
- Grootendorst (2022), "BERTopic: Neural topic modeling with a class-based TF-IDF procedure," arXiv:2203.05794
- Grootendorst (2020), "KeyBERT: Minimal keyword extraction with BERT"

## Claude's pick: what matters most
- The modularity itself, every stage of BERTopic as a swappable block, is the single most reusable idea in this chapter. It generalizes well past topic modeling, to any pipeline built from an embedding step, a clustering or retrieval step, and a representation step.
- The "nmt" dropped-abbreviation example is a small but important warning: an automatic representation model can quietly remove exactly the detail a domain expert needed.
- The move from c-TF-IDF keywords to LLM-generated labels previews a pattern that shows up constantly later in the book, using a cheap, deterministic method first, then a more expensive, generative method to refine or summarize the result.

## Related
- Previous: [[Chapter 4 - Text Classification]]
- Next: [[Chapter 6 - Prompt Engineering]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
