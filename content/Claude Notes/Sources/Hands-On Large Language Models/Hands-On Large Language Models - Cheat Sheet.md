---
title: "Hands-On Large Language Models - Cheat Sheet"
tags: [book-notes, cheat-sheet]
---

# Hands-On Large Language Models - Cheat Sheet

One dense page of every named term, method, and metric from this source, organized by chapter. Each row links back to the chapter note where it gets the full treatment.

## Chapter 1: An Introduction to Large Language Models
See [[Chapter 1 - An Introduction to Large Language Models]].

| Term | One-line definition |
|---|---|
| Bag-of-words | Word-count vectors, no sense of meaning |
| Embedding | A vector that tries to capture meaning |
| word2vec (2013) | Predicts neighboring words to learn word embeddings |
| Attention (2014) | Weights which input parts matter most to the current output |
| Transformer (2017) | Attention-only architecture, no recurrence, trainable in parallel |
| Self-attention | Attends to all positions in one sequence, in one pass |
| Masked self-attention | Decoder attention limited to earlier positions only |
| BERT (2018) | Encoder-only, masked language modeling, a representation model |
| GPT-1 (2018) | Decoder-only, autoregressive generation, a generative model |
| Context length (context window) | Maximum tokens an LLM processes at once |
| Foundation model (base model) | Pretrained only, does not follow instructions |
| Pretraining | Large-scale, general, costly first training phase |
| Fine-tuning (post-training) | Cheaper, narrow second training phase |
| GPU-poor | Lacking the GPU budget or VRAM for large-scale training |

## Chapter 2: Tokens and Embeddings
See [[Chapter 2 - Tokens and Embeddings]].

| Term | One-line definition |
|---|---|
| Tokenizer | Breaks text into tokens, turns token IDs back into text |
| Token ID | An integer index into a tokenizer's vocabulary table |
| Byte pair encoding (BPE) | Subword tokenization, used by GPT-family models |
| WordPiece | Subword tokenization, used by BERT |
| SentencePiece | Tokenizer supporting BPE or unigram, used by Flan-T5 |
| Subword tokens | Mix of full words and pieces, the common scheme today |
| Special tokens | Non-text tokens with a role, for example `[CLS]`, chat-role tokens |
| Token embedding | One static vector per vocabulary token |
| Contextualized embedding | A token's vector, adjusted to reflect surrounding context |
| Text embedding | One vector representing a whole sentence or document |
| Skip-gram | word2vec method generating true neighbor-pair examples |
| Negative sampling | word2vec method generating fake, non-neighbor examples |

## Chapter 3: Looking Inside Large Language Models
See [[Chapter 3 - Looking Inside Large Language Models]].

| Term | One-line definition |
|---|---|
| Forward pass | One full pass of inputs through the network |
| Autoregressive model | Feeds its own earlier output back in as the next input |
| LM head | Final layer scoring every vocabulary token's probability |
| Greedy decoding | Always picks the single highest-scoring next token |
| KV cache | Stores earlier attention calculations to skip recomputing them |
| Query, key, value matrices | The three learned projections behind attention |
| Multi-query attention | Shares one keys/values matrix across all heads |
| Grouped-query attention | Shares keys/values matrices across groups of heads |
| Flash Attention | Speeds up attention by optimizing GPU memory movement |
| RoPE | Position encoding mixed into queries and keys during attention |

## Chapter 4: Text Classification
See [[Chapter 4 - Text Classification]].

| Term | One-line definition |
|---|---|
| Confusion matrix | The four outcome counts: true/false positive, true/false negative |
| Precision | Of items flagged as a class, how many actually are |
| Recall | Of true instances of a class, how many got found |
| F1 score | A single number balancing precision and recall |
| Frozen embedding plus classifier | Embed with one frozen model, classify with a separate lightweight model |
| Zero-shot classification | Classifying with no labeled data, only label descriptions |
| Cosine similarity | The cosine of the angle between two vectors |

## Chapter 5: Text Clustering and Topic Modeling
See [[Chapter 5 - Text Clustering and Topic Modeling]].

| Term | One-line definition |
|---|---|
| Text clustering pipeline | Embed documents, reduce dimensionality, cluster the reduced embeddings |
| UMAP | Nonlinear dimensionality reduction, preferred here over PCA |
| HDBSCAN | Density-based clustering, finds its own cluster count, marks outliers |
| c-TF-IDF | Class-based term weighting, BERTopic's core topic representation |
| KeyBERTInspired | Reranks topic keywords by embedding similarity |
| Maximal marginal relevance (MMR) | Picks a diverse keyword subset, drops near-duplicates |
| LLM topic labeling | Prompts a generative model to write a short topic label |

## Chapter 6: Prompt Engineering
See [[Chapter 6 - Prompt Engineering]].

| Term | One-line definition |
|---|---|
| Temperature | Controls how much weight less-probable tokens get |
| top_p (nucleus sampling) | Restricts choice to the smallest set reaching a probability threshold |
| top_k | Restricts choice to a fixed number of top tokens |
| In-context learning | Gives the model input-output examples instead of only a description |
| Chain prompting | Splits a task across multiple prompts, feeding outputs forward |
| Chain-of-thought | Prompts the model to reason step by step before answering |
| Self-consistency | Samples a prompt multiple times, takes the majority answer |
| Tree-of-thought | Explores and votes on multiple reasoning paths at each step |
| Grammar (constrained sampling) | Restricts which tokens the model can generate, enforcing a format |

## Chapter 7: Advanced Text Generation Techniques and Tools
See [[Chapter 7 - Advanced Text Generation Techniques and Tools]].

| Term | One-line definition |
|---|---|
| Quantization | Reduces the bits used to store parameters, trades precision for speed |
| Chain (LangChain) | A connection between an LLM and another component |
| ConversationBufferMemory | Appends the full raw history to every new prompt |
| ConversationBufferWindowMemory | Keeps only the last `k` conversation turns |
| ConversationSummaryMemory | Uses a second LLM call to summarize history |
| Agent | An LLM-driven system that decides which actions or tools to use |
| ReAct | A Thought, Action, Observation reasoning-and-acting loop |

## Chapter 8: Semantic Search and Retrieval-Augmented Generation
See [[Chapter 8 - Semantic Search and Retrieval-Augmented Generation]].

| Term | One-line definition |
|---|---|
| Dense retrieval | Search by embedding similarity between a query and an archive |
| Reranking | A second-stage model reorders a candidate shortlist by relevance |
| RAG | Retrieval plus generation, an LLM answers using retrieved context |
| Grounded generation | Prompts an LLM to answer using only the provided context |
| Chunking | Splits a long document into smaller pieces, each with its own embedding |
| Hybrid search | Combines keyword search and dense retrieval |
| Mean average precision (MAP) | Search-quality metric averaging precision across test queries |
| nDCG | Ranking metric supporting graded relevance |
| Multi-hop RAG | A chain of dependent retrieval steps |
| Agentic RAG | The LLM decides what, where, and whether to search |
| LLM-as-a-judge | A capable LLM scores generated answers automatically |

## Chapter 9: Multimodal Large Language Models
See [[Chapter 9 - Multimodal Large Language Models]].

| Term | One-line definition |
|---|---|
| Vision Transformer (ViT) | Splits an image into patches, feeds them to a Transformer like text tokens |
| Patch embedding | A linear projection of one image patch into a vector |
| CLIP | Embeds images and text into one shared vector space |
| Contrastive learning | Pulls matched pairs together, pushes mismatched pairs apart |
| BLIP-2 | Bridges a frozen vision encoder and a frozen LLM with a small connector |
| Querying Transformer (Q-Former) | BLIP-2's trainable bridge module |
| Soft visual prompt | Q-Former's projected image embeddings, fed to the LLM as context |

## Chapter 10: Creating Text Embedding Models
See [[Chapter 10 - Creating Text Embedding Models]].

| Term | One-line definition |
|---|---|
| Cross-encoder | Processes two sentences together, outputs one score, no reusable embedding |
| Bi-encoder (SBERT) | Processes sentences independently, each produces a reusable embedding |
| STSB | Human-labeled sentence-pair similarity benchmark |
| MTEB | Broad benchmark spanning 8 task types, 58 datasets, 112 languages |
| MNR (multiple negatives ranking) loss | Ranks the correct positive among batch candidates |
| Hard negative | A wrong answer still closely related to the question |
| Augmented SBERT | Uses a cross-encoder to label extra bi-encoder training data |
| TSDAE | Unsupervised training, reconstructs a damaged sentence from its embedding |

## Chapter 11: Fine-Tuning Representation Models for Classification
See [[Chapter 11 - Fine-Tuning Representation Models for Classification]].

| Term | One-line definition |
|---|---|
| Full fine-tuning | The whole model and the classification head update together |
| Layer freezing | Keeps some encoder blocks fixed, trains only the rest |
| SetFit | Sample pairs, fine-tune embeddings via contrastive learning, train a classifier |
| Zero-shot SetFit | Generates synthetic training examples straight from label names |
| Continued pretraining | An extra masked-language-modeling step on domain-specific text |
| NER (named-entity recognition) | Classifies individual tokens, for example person or location |
| B- / I- label prefixes | Mark the start and continuation of the same entity phrase |
| -100 label | Marks a token to skip during loss calculation |

## Chapter 12: Fine-Tuning Generation Models
See [[Chapter 12 - Fine-Tuning Generation Models]].

| Term | One-line definition |
|---|---|
| Supervised fine-tuning (SFT) | Adapts a base model to follow instructions with labeled pairs |
| Preference tuning | Aligns output to human or safety preferences |
| LoRA | Approximates large weight matrices with a pair of small matrices |
| QLoRA | Quantization combined with LoRA |
| Perplexity, ROUGE, BLEU, BERTScore | Word-level metrics comparing text to a reference |
| LLM-as-a-judge | A separate LLM scores or compares generations |
| Chatbot Arena | Crowdsourced, anonymous, head-to-head human voting |
| Goodhart's Law | A measure that becomes a target stops being a good measure |
| Reward model | Scores a generation with one number, trained on accepted-versus-rejected pairs |
| PPO | Reinforcement learning fine-tuning using a reward model |
| DPO | Compares the model against a frozen reference, no reward model needed |
| ORPO | Combines SFT and DPO-style tuning into one training process |

## If you are trying to do X, see technique Y

| Goal | Technique | Chapter |
|---|---|---|
| Classify text with no labeled data | Zero-shot classification, zero-shot SetFit | 4, 11 |
| Discover topics in an unlabeled text archive | BERTopic clustering and topic modeling | 5 |
| Control an LLM's output format exactly | Grammar-constrained sampling | 6 |
| Get more reliable reasoning from a prompt | Chain-of-thought, self-consistency, tree-of-thought | 6 |
| Build a multi-step LLM workflow | Chains, memory, agents | 7 |
| Answer questions from your own documents | Semantic search, RAG | 8 |
| Reason over an image and text together | CLIP, BLIP-2 | 9 |
| Train your own embedding model | Contrastive learning, MNR loss, TSDAE | 10 |
| Classify text with very few labeled examples | SetFit | 11 |
| Fine-tune a large model on limited hardware | LoRA, QLoRA | 12 |
| Align a model's output to human preference | PPO, DPO, ORPO | 12 |
