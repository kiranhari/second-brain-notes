---
title: "Hands-On Large Language Models - Flashcards"
tags: [book-notes, flashcards]
---

# Hands-On Large Language Models - Flashcards

A running spaced-repetition deck for this source, in the card syntax used by the community plugin **Obsidian Spaced Repetition** (`st3v3nmw/obsidian-spaced-repetition`). Install it from Settings, Community plugins, to get daily scheduling. The cards below work as plain Markdown even without the plugin.

## Chapter 1 #flashcards/hands-on-llm/ch1

Bag-of-words represents text at what level, document or word?::Document level. It counts words across a whole document and has no notion of word meaning.

word2vec represents text at what level, document or word?::Word level. It learns one embedding per word.

What year did word2vec introduce dense, trainable word embeddings?::2013

What problem does attention (2014) solve that static word2vec embeddings cannot?::It lets a word's effective meaning change with context, since it is not stuck with one fixed embedding regardless of context.

What architecture did "Attention Is All You Need" (2017) introduce?::The Transformer, built only from attention, with no recurrence.

Why does removing recurrence make the Transformer train faster than an RNN?::Training can run in parallel across the whole sequence, since no step depends on the output of the step before it.

What is self-attention, as distinct from the earlier RNN-based attention?::Attention within a single sequence, attending to all positions, both earlier and later, in one pass.

Why is the decoder's self-attention layer masked?::So it can only attend to earlier positions, and cannot see tokens that come later in the sequence while generating the current one.

What architecture choice makes BERT (2018) encoder-only?::It keeps only the encoder stack and removes the decoder entirely.

What is the `[CLS]` token in BERT used for?::A pooled representation that stands in for the whole input, often used for fine-tuning on classification.

What training method does BERT use to learn language patterns?::Masked language modeling, hiding part of the input and predicting it.

What does this book call an encoder-only model, focused on embeddings rather than generation?::A representation model.

What does this book call a decoder-only model, focused on generating text?::A generative model.

What architecture choice makes GPT-1 (2018) decoder-only?::It stacks only decoder blocks and removes the encoder-attention block.

How many parameters did GPT-1 have?::117 million.

What is the "context length" or "context window" of an LLM?::The maximum number of tokens the model can process at once.

What are the two steps in the book's LLM training process?::Pretraining (learning general language patterns from a huge corpus) and fine-tuning (adapting the pretrained model to a specific task or behavior).

What is a foundation model, or base model?::The output of pretraining alone, before fine-tuning. It does not yet follow instructions.

Per this book's own definition, does "large language model" require the model to generate text?::No. The book's definition also covers non-generative representation models and small models that run on consumer hardware.

What term describes a lack of GPU budget or VRAM for large-scale LLM work?::GPU-poor.

What is the main benefit of a proprietary (closed) model over an open model?::No GPU needed locally, since the provider hosts and runs the model, and these models often perform well due to heavy provider investment.

What is the main benefit of an open model over a proprietary model?::Full control: local fine-tuning, no API dependency, and the ability to inspect and change the model.

What does `do_sample=False` do in a Hugging Face text-generation pipeline?::Sets greedy decoding, so the model always picks the single most likely next token.

What does `max_new_tokens` control in a text-generation pipeline?::The maximum number of new tokens the model generates, capping output length.

What compute-cost relationship does self-attention have with sequence length, per this chapter's first-principles breakdown?::Quadratic. Cost grows with the square of the sequence length, since every token attends to every other token.

As of 2025-2026, did Mamba and RWKV replace Transformers in production, per the Community perspective research?::No. Hybrid architectures that mix a minority of attention layers with Mamba or state-space layers won in production, since pure state-space models still lag on precise in-context recall and complex reasoning.

## Chapter 2 #flashcards/hands-on-llm/ch2

What does a tokenizer's `input_ids` output contain?::A list of integers, each one a lookup key into the tokenizer's vocabulary table.

What are the three factors that decide how a tokenizer breaks down text?::The tokenization method, the tokenizer's parameters (vocabulary size, special tokens), and the dataset the tokenizer trains on.

What problem does word tokenization have with new words?::It cannot represent a word that was not in its training vocabulary.

What problem does subword tokenization solve that word tokenization cannot?::It can represent a new word by breaking it into smaller, already-known pieces.

What is the main cost of character tokenization compared to subword tokenization?::It needs roughly 3 times more tokens to represent the same text, since subword tokens average about 3 characters each.

What does a `##` prefix mean in BERT's WordPiece tokenizer output?::The token is a partial word piece, connected to the token right before it.

What does the `[CLS]` token in BERT stand for and get used for?::Classification. Its final representation is often used as the pooled input for fine-tuning on classification tasks.

What does the `[SEP]` token in BERT do?::Separates two input texts passed to the model together, for example a query and a candidate document.

Why can a pretrained model never use a different tokenizer without retraining?::The model's embedding table holds one vector per token ID from its own tokenizer. A different tokenizer produces different IDs that do not match.

What is the difference between a static token embedding and a contextualized one?::A static embedding is the same vector every time a token appears. A contextualized embedding changes based on the token's surrounding context.

What two ideas make up the word2vec training method?::Skip-gram (picking real neighbor-word training pairs) and negative sampling (adding random, non-neighbor pairs).

In word2vec, what problem does negative sampling solve?::Without it, a model can trivially predict "neighbor" for every pair and still score well on a dataset with no negative examples.

As of 2026, do production LLMs mostly use byte-level, tokenizer-free models or BPE-family subword tokenizers?::BPE-family subword tokenizers remain the mainstream production default, while byte-level models remain an active research direction.


## Chapter 3 #flashcards/hands-on-llm/ch3

What does "autoregressive" mean for a text-generation model?::It feeds its own earlier predictions back in as input to produce later predictions.

What are the three major components of a Transformer LLM?::The tokenizer, the stack of Transformer blocks, and the language modeling head (LM head).

What does the LM head output at the end of a forward pass?::A probability score for every token in the vocabulary.

What is greedy decoding?::Always picking the single highest-scoring next token, rather than sampling from the probability distribution.

What is a model's context length?::The number of token streams, and therefore tokens, it can process in one forward pass.

What does the keys-and-values (kv) cache avoid recomputing?::Earlier tokens' attention calculations, so only the newest token's stream needs fresh computation on each new generation step.

What are the two parts of a Transformer block?::An attention layer and a feedforward neural network.

What job does the feedforward layer mostly do?::Stores and recalls memorized patterns and facts learned during training.

What job does the attention layer do that the feedforward layer cannot?::Pulls in and weighs relevant information from other positions in the current input.

What are the two steps inside attention?::Relevance scoring (how much each earlier token matters right now) and combining information (blending earlier tokens' values, weighted by those scores).

What do the query, key, and value matrices do in attention?::They project the layer's inputs into three spaces used to score relevance and combine information.

What is grouped-query attention?::An attention variant that shares keys and values matrices across groups of heads, trading some of multi-query attention's efficiency for better quality.

What problem does RoPE (rotary positional embeddings) solve that absolute positional embeddings cannot?::It avoids wrongly telling a packed, mid-window document that unrelated earlier context belongs to it, by encoding position inside the attention step itself.

As of 2026, what attention variant does DeepSeek use to cut kv-cache size by over 90%?::Multi-head Latent Attention (MLA), which compresses keys and values into a smaller latent representation before caching.


## Chapter 4 #flashcards/hands-on-llm/ch4

What does precision measure in a classification report?::Of the items flagged as a given class, how many actually are that class.

What does recall measure in a classification report?::Of the true instances of a class, how many the model actually found.

What does the F1 score represent?::A single number that balances precision and recall.

What stays frozen in the frozen-embedding-plus-classifier approach, and what gets trained?::The embedding model stays frozen. Only a small, separate classifier, like logistic regression, gets trained on top of its output.

What does zero-shot classification need, at minimum?::A short description of each label. It needs no labeled training examples at all.

How does zero-shot classification with embeddings assign a label to a document?::It embeds the document and each label description, then assigns whichever label's embedding has the highest cosine similarity to the document's embedding.

What is cosine similarity?::The cosine of the angle between two vectors, used to measure how similar two embeddings are.

What is prompt engineering?::Iteratively adjusting a prompt to get a generative model's output closer to what you actually want.

What architecture does Flan-T5 use, and how does that differ from GPT?::An encoder-decoder (sequence-to-sequence) architecture, unlike GPT's decoder-only architecture.

What is instruction data, in the context of training ChatGPT?::Manually written prompt-and-output pairs, used to fine-tune a model to follow instructions.

What is preference data, and what does it add beyond instruction data?::Human rankings of several model outputs, from best to worst. It teaches the model to tell a good output apart from a genuinely better one.

Why is evaluating GPT-3.5 on a public benchmark harder to interpret than evaluating an open model?::GPT-3.5's training data is not public, so nobody can rule out the test set having leaked into training.

As of 2026, which embedding model leads the English MTEB leaderboard with over 95% zero-shot coverage?::Qwen3-Embedding-8B.


## Chapter 5 #flashcards/hands-on-llm/ch5

What are the three steps in the book's text-clustering pipeline?::Embed documents, reduce dimensionality, cluster the reduced embeddings.

What does dimensionality reduction do before clustering?::Compresses a high-dimensional embedding into fewer dimensions while keeping its overall structure, since high dimensionality makes clustering harder.

What dimensionality reduction method does the chapter prefer over PCA, and why?::UMAP, since it handles nonlinear relationships and structures better than PCA.

What makes HDBSCAN different from k-means for clustering?::HDBSCAN finds the number of clusters on its own and marks points as outliers, instead of needing a fixed cluster count and forcing every point into a cluster.

What does the `-1` label mean in an HDBSCAN clustering result?::An outlier: a document that did not fit any cluster well, left unassigned rather than forced in.

What is topic modeling, as distinct from plain clustering?::Assigning keywords or a label to each cluster, to describe its shared theme.

What is c-TF-IDF?::Class-based term frequency, inverse document frequency. A cluster-level bag-of-words weighting that upweights words specific to one cluster and downweights words common across all clusters.

Why does BERTopic compute term frequency at the cluster level (c-TF) rather than the document level?::Because the goal is a cluster-level, topic-level representation, not a single document's representation.

What problem does KeyBERTInspired solve in BERTopic?::It reranks topic keywords by embedding similarity, removing low-meaning words like stop words that plain c-TF-IDF can leave in.

What problem does maximal marginal relevance (MMR) solve in BERTopic?::It removes redundant, near-duplicate keywords, picking a smaller, more diverse keyword set.

What is the main risk when using KeyBERTInspired to rerank keywords?::It can drop a domain-specific abbreviation, like "nmt" for neural machine translation, that is highly informative to an expert even though the embedding model represents it poorly.

Why does BERTopic run its LLM-based labeling step once per topic, not once per document?::Because the number of topics is far smaller than the number of documents, keeping the step affordable at scale.

Why can GPT-3.5-generated topic labels be a poor fit for a regulated compliance report?::Because the label can vary between reruns, since a generative model is not deterministic, unlike a plain c-TF-IDF keyword list.

What does the book call every stage of the BERTopic pipeline, since each one is swappable?::A Lego block. The embedding model, dimensionality reduction method, clustering algorithm, and representation model are all replaceable.

As of 2026, did LLM-based clustering or labeling replace BERTopic's core embed, reduce, cluster backbone, per the Community perspective research?::No. The statistical backbone remains standard for scale and reproducibility, with LLM labeling layered on top as an optional step.


## Chapter 6 #flashcards/hands-on-llm/ch6

What does setting temperature to 0 do?::It always selects the single most probable next token, giving the same, deterministic output every run.

What does top_p (nucleus sampling) control?::The smallest set of tokens whose combined probability reaches a chosen threshold. Only tokens in that set can get selected.

What does top_k control?::A fixed number of top tokens the model can choose from when generating the next token.

What two basic components does the chapter build a first prompt from?::Instruction and data: the task itself, and the text the task applies to.

What is an output indicator in a prompt, and what does it do?::Text like "Sentiment:" placed before the expected output, which primes the model toward a specific output shape.

Name three advanced prompt components the chapter adds beyond instruction and data.::Persona, context, format, audience, and tone (any three count).

What is in-context learning?::Giving the model examples of the exact input-output pattern wanted, instead of only describing the task in words.

What is the difference between zero-shot, one-shot, and few-shot prompting?::Zero-shot gives no examples, one-shot gives one example, and few-shot gives two or more examples of the pattern wanted.

What is chain prompting?::Splitting a task across multiple prompts, where one prompt's output becomes the next prompt's input.

What does chain-of-thought prompting ask the model to do before its final answer?::Show its reasoning step by step, rather than answering directly with no shown work.

What is zero-shot chain-of-thought?::Triggering step-by-step reasoning with a phrase like "Let's think step-by-step," with no worked examples given.

What is self-consistency?::Running the same prompt multiple times and taking the majority answer, to counteract randomness from sampling.

What is the main cost trade-off of self-consistency?::It costs roughly n times the compute and time for n samples.

What is tree-of-thought?::Exploring multiple candidate reasoning paths at each step, voting on the most promising ones, and pruning the rest, instead of following one linear reasoning chain.

What is grammar-constrained sampling?::Restricting which tokens a model can generate next, so its output always matches a defined format or set of allowed values.

Why does the chapter avoid claiming LLMs truly "reason" like humans?::Because, at the time of writing, this reasoning-like behavior is generally considered to come from memorization of training data and pattern matching, not confirmed human-style reasoning.

As of 2026, does chain-of-thought prompting still meaningfully help dedicated reasoning models, per the Community perspective research?::Mostly no. Gains shrink close to zero on dedicated reasoning models, since they already perform extended internal reasoning, while chain-of-thought still helps more on smaller, non-reasoning models.


## Chapter 7 #flashcards/hands-on-llm/ch7

What does quantization do to a model's parameters?::Reduces the number of bits used to store each parameter, trading some precision for speed and lower VRAM use.

Why does a raw LangChain `LlamaCpp` model return an empty string on a plain prompt?::Because it never received the model's required prompt template (unlike transformers.pipeline, LangChain does not apply this automatically).

What is a LangChain "chain," in its simplest form?::A connection between an LLM and another component, most often a prompt template.

What is the benefit of a chain with multiple prompts over one large prompt?::Each step stays simpler, and each intermediate output (like a title alone) is directly accessible, not buried inside one combined block of text.

Why does an LLM forget a name given earlier in the same conversation, with no memory added?::Because the model is stateless. It carries no information between separate calls on its own.

What does ConversationBufferMemory do, and what is its main downside?::Appends the full raw conversation history to every new prompt. The prompt grows with every turn, eventually exceeding the context window.

What does ConversationBufferWindowMemory do, and what is its main downside?::Keeps only the last k conversation turns. It discards any turn older than that window, even if it held important information.

What does ConversationSummaryMemory do, and what is its main downside?::Uses a second LLM call to summarize the conversation into a running summary. This costs an extra call per turn and can lose exact wording through paraphrasing.

What is the three-way memory trade-off the chapter names?::Speed, token cost, and accuracy: full history is accurate but token-hungry, a window caps tokens but drops information, and a summary saves tokens but costs an extra call and can lose detail.

What is an agent, as distinct from a chain?::A system where the LLM itself decides which actions or tools to use and in what order, instead of following a fixed, developer-defined path.

What does a "tool" give an agent the ability to do?::Act on something outside the model itself, like running a calculation or searching the web, since the model alone can only generate text.

What are the three steps in the ReAct loop, in order?::Thought, then Action, then Observation, repeated until the model has enough information for a final answer.

Why did the book switch from its small local Phi-3 model to GPT-3.5 for the ReAct agent example?::Because the small local model was not reliable enough to follow the complex, multi-step ReAct instruction format.

What risk does the book raise directly about autonomous agent behavior?::With no human in the loop at each intermediate step, nobody checks whether a given thought, action, or observation is correct before the agent moves on.

As of 2026, what replaced LangChain's AgentExecutor and create_react_agent as the standard agent runtime, per the Community perspective research?::LangGraph, which models an agent as a stateful, resumable graph, addressing AgentExecutor's inability to pause a run and resume it later.


## Chapter 8 #flashcards/hands-on-llm/ch8

What does dense retrieval use to find relevant documents for a query?::Embedding similarity. It embeds the query and the archive, then returns the nearest documents in vector space.

What is a reranker's job in a two-stage search pipeline?::It takes a shortlist of candidate results from a first-stage retriever and reorders them by relevance.

What does RAG add to a search system?::A generative LLM step at the end, which answers the question using the retrieved documents as context.

What is "grounded generation"?::Prompting an LLM to answer using only the context provided by retrieved documents, instead of relying purely on its training-time memory.

Why does dense retrieval perform poorly outside its training domain?::It never learned the target domain's specific semantic relationships, so its embeddings fail to capture meaning accurately there.

Why does chunking a document into multiple vectors usually beat one averaged vector?::Each chunk's vector can represent one specific concept, while averaging dilutes the whole document's detail into one blurred vector.

What does "hybrid search" combine?::Keyword search and dense retrieval, covering both exact-phrase matching and semantic matching.

What architecture does a cross-encoder reranker use, per the monoBERT paper?::It feeds the query and one candidate document to the model together, so it can compare them directly before scoring relevance from 0 to 1.

What is mean average precision (MAP)?::A metric that averages each test query's average precision score across a whole test suite, used to compare search systems.

What does average precision reward that a simple "did it retrieve any relevant result" count does not?::Placing a relevant result at an earlier position in the ranked results.

What does nDCG add beyond mean average precision?::Support for graded, non-binary relevance, where one document can be more relevant than another rather than only relevant or not.

What is query rewriting in a RAG pipeline?::Using an LLM to turn a verbose or conversational user message into a cleaner query before the retrieval step runs.

What is the difference between multi-query RAG and multi-hop RAG?::Multi-query RAG runs independent queries in parallel for separate pieces of one question. Multi-hop RAG runs queries in sequence, where a later query depends on an earlier query's result.

What is agentic RAG?::A RAG design where the LLM itself decides what to search, which data source (tool) to use, and whether search is needed at all.

What are citation recall and citation precision?::Citation recall is the share of factual claims that have full citation support. Citation precision is the share of citations that actually support their attached claim.

What is LLM-as-a-judge?::Using a capable LLM to automatically score generated answers along evaluation axes, instead of relying only on human evaluation.

As of 2026, is RAG's hallucination-reduction benefit considered well established?::Yes, when the retrieval corpus contains relevant evidence. The harder open problem shifted to evaluating faithfulness and judge reliability correctly.


## Chapter 9 #flashcards/hands-on-llm/ch9

What is a "modality," as this chapter uses the word?::One type of data a model handles, for example text, images, audio, or video.

What problem does ViT's patch-embedding trick solve?::It turns an image into Transformer-ready input, since images have no natural word-like units for a text tokenizer to split.

Why can an image patch not get a fixed vocabulary ID, unlike a text token?::Image patches rarely repeat exactly across different images, unlike a fixed vocabulary of recurring words.

What is CLIP?::A model that embeds images and text into the same vector space, using contrastive learning, so image and text embeddings become directly comparable.

What is contrastive learning, as CLIP uses it?::Training that pulls a matched image-caption pair's embeddings closer together and pushes a mismatched pair's embeddings farther apart.

Why do CLIP's image embedding and text embedding need to be the same length?::So a valid cosine similarity or dot product comparison between the two is possible at all.

What replaces BERT's `[CLS]` token in CLIP's design?::The image embedding itself serves as the pooled representation, so CLIP's text tokenizer has no `[CLS]`-style token.

What is BLIP-2's core strategy for reaching multimodal generation?::Bridge a frozen, pretrained vision encoder and a frozen, pretrained LLM with a small trainable connector, instead of training a multimodal model from scratch.

What is the Querying Transformer (Q-Former)?::BLIP-2's trainable bridge module, the only part of the pipeline that actually trains, connecting the frozen vision encoder and the frozen LLM.

What are BLIP-2's two training stages called?::Stage 1, representation learning, and Stage 2, generative learning.

What three objectives train the Q-Former in Stage 1?::Image-text contrastive learning, image-text matching, and image-grounded text generation.

What is a "soft visual prompt"?::The Q-Former's projected image embeddings, fed to the frozen LLM as extra context instead of text, conditioning its generation on the image.

Why does BLIP-2's bridge strategy cost far less compute than training a multimodal model from scratch?::Only the small Q-Former receives gradient updates during training, since the large vision encoder and LLM both stay frozen.

What does BLIP-2's image processor do to a very wide or tall input image?::It resizes the image into a fixed square, which risks distorting the image's original proportions.

What is visual question answering?::Giving a model both an image and a question about that image, answered together in one step, rather than only generating a caption.

By 2026, what architectural shift moved past CLIP-style bridging and BLIP-2's Q-Former?::Native multimodal pretraining, where one shared trunk processes text, images, and other modalities from the start, with some newer designs dropping the separate vision encoder entirely.


## Chapter 10 #flashcards/hands-on-llm/ch10

What does a cross-encoder output, given two sentences?::A single similarity score for the pair. It does not produce a reusable embedding for either sentence on its own.

What does a bi-encoder (SBERT) output, given a sentence?::A fixed-size embedding for that sentence alone, usable for fast comparison against any other sentence's embedding.

Why is a bi-encoder faster than a cross-encoder at large-collection scale?::It encodes each item once, then compares embeddings with a fast vector operation, instead of running a full model pass for every pair.

What three NLI labels does the chapter use to generate contrastive training pairs?::Entailment (positive pair), contradiction (negative pair), and neutral (also treated as negative for cosine similarity loss).

What benchmark, and what score, does the chapter use as its main running evaluation?::STSB, scored with pearson_cosine, the correlation between the model's cosine similarity and human similarity labels.

Rank the chapter's three loss functions by STSB score, lowest to highest.::Softmax loss (0.59), cosine similarity loss (0.72), multiple negatives ranking loss (0.80).

What score did fine-tuning a pretrained sentence-transformers model with MNR loss reach?::0.85 pearson_cosine, the highest score in the chapter.

What is a hard negative?::A wrong answer that is still closely related to the question or anchor sentence, forcing the model to learn a finer distinction.

What are the four steps of Augmented SBERT?::Fine-tune a cross-encoder on a small gold dataset, generate new sentence pairs, label them with the cross-encoder to create a silver dataset, then train a bi-encoder on gold plus silver data.

What does TSDAE stand for, and what does it need for training?::Transformer-based Sequential Denoising Auto-Encoder. It needs no labels at all.

How does TSDAE training work?::Remove words from a sentence to damage it, encode the damaged sentence into one embedding, then have a decoder reconstruct the original sentence from that embedding.

Why does TSDAE use `[CLS]`-token pooling instead of mean pooling?::Mean pooling loses position information, which the TSDAE paper found works worse for this specific method.

What are the two stages of domain adaptation described in this chapter?::Adaptive pretraining, an unsupervised method like TSDAE on in-domain text, followed by a supervised or Augmented SBERT fine-tuning stage.

As of 2026, has the open-weight embedding model gap with closed APIs closed or widened, per the Community perspective research?::Closed. Open-weight models such as Qwen3-Embedding-8B and NV-Embed-v2 now match or beat leading closed embedding APIs on MTEB v2.


## Chapter 11 #flashcards/hands-on-llm/ch11

What changed between Chapter 4's classification approach and this chapter's full fine-tuning approach?::The pretrained BERT model itself updates during training, alongside the classification head, instead of staying frozen.

What F1 score did freezing all BERT encoder blocks reach in this chapter's test?::0.63, well below full fine-tuning's 0.85.

What F1 score did freezing only the first 10 of 12 encoder blocks reach?::0.8, nearly matching full fine-tuning at a fraction of the compute cost.

What is few-shot classification?::Training a classifier using only a small number of labeled examples per class.

What are SetFit's three steps?::Sample positive and negative sentence pairs, fine-tune an embedding model with contrastive learning, then train a classifier on the resulting embeddings.

What F1 score did SetFit reach using only 32 labeled documents (16 per class)?::0.84, matching performance from training on the full labeled dataset in an earlier chapter.

What is zero-shot SetFit, and how does it generate training data?::Classification with no labeled examples at all. It generates synthetic examples directly from the label names.

What is continued pretraining?::An extra masked-language-modeling step on your own domain-specific text, run between general pretraining and task-specific fine-tuning.

What evidence shows continued pretraining shifted a model toward a specific domain?::A fill-mask test: the base model predicted general words like "idea" and "dream," while the continued-pretrained model predicted movie-specific words like "movie" and "film."

What is the difference between token masking and whole-word masking?::Token masking randomly masks 15 percent of individual tokens. Whole-word masking masks entire words, generally harder and slower to converge, but often producing better representations.

What does NER stand for, and what does it classify?::Named-entity recognition. It classifies individual tokens, for example as a person, organization, or location, instead of classifying a whole document.

What do the B- and I- prefixes mean in NER labeling?::B- marks the beginning of an entity phrase. I- marks a token that continues that same phrase.

What label does the chapter assign to special tokens like [CLS] and [SEP] during NER training?::-100, meaning ignore this token during loss calculation.

As of 2026, what alternative to SetFit handles many-class classification better, per the Community perspective research?::FastFit, built specifically to outperform SetFit once a dataset has more than roughly 10 categories.


## Chapter 12 #flashcards/hands-on-llm/ch12

What are the three steps to creating a high-quality LLM, per this chapter?::Pretraining (language modeling), supervised fine-tuning (instruction following), and preference tuning (alignment to human preference).

What does a base (foundation) model typically fail to do, before any fine-tuning?::Follow instructions reliably. It tends to continue or complete text rather than directly answer a question.

What does full fine-tuning update, compared to a parameter-efficient method?::Every parameter in the model, instead of only a small added or restructured subset.

What is the core trick behind LoRA?::Approximate a large weight matrix's update with the product of two much smaller matrices, training only those smaller matrices.

In the chapter's own example, how many parameters does a 10x10 matrix need, versus two smaller matrices that approximate it?::100 parameters for the full matrix, versus 20 parameters combined for the two smaller matrices.

What does quantization do to a model's weights?::Reduces the numeric precision used to store them, for example from 16-bit down to 4-bit, cutting memory use.

What problem does blockwise, distribution-aware quantization solve?::It prevents distinct high-precision values from collapsing onto the same low-precision value, which happens with naive, uniform quantization.

What does QLoRA combine?::Quantization of the base model's weights with LoRA's low-rank trainable adapter matrices.

What VRAM change did the chapter observe when loading TinyLlama with 4-bit quantization?::About 4GB without quantization down to about 1GB with 4-bit quantization.

What does Goodhart's Law state, as quoted in this chapter?::"When a measure becomes a target, it ceases to be a good measure."

What does a reward model output, compared to the original instruction-tuned model it is copied from?::A single quality score for a generation, instead of a token-by-token text distribution.

What is the key difference between PPO and DPO?::PPO needs a separately trained reward model and reinforcement learning. DPO compares the trainable model directly against a frozen reference copy of itself, with no reward model.

What does ORPO combine into a single training process?::Supervised fine-tuning and DPO-style preference optimization.

As of 2026, what safety trade-off did research find for ORPO compared to DPO?::ORPO is more easily exploited to degrade model safety during misalignment attacks, while DPO is comparatively better at restoring safety during realignment.

What is KTO, and when is it preferred over DPO, per the Community perspective research?::A preference-tuning method that works with unpaired feedback, such as thumbs-up or thumbs-down signals, instead of DPO's paired accepted-and-rejected examples.

