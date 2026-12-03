---
title: "Chapter 1: An Introduction to Large Language Models"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 1
tags: [book-notes, llm, nlp, transformers, bert, gpt]
status: done
---

# Chapter 1: An Introduction to Large Language Models

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 1: "An Introduction to Large Language Models." Source: user's uploaded PDF, pages 22 to 65.

> [!summary] One-line takeaway
> Large language models are the newest stage in a long effort to turn text into numbers a computer can use. The stages run from counting words, to fixed embeddings, to attention-based Transformers that either represent text (encoder-only, like BERT) or generate text (decoder-only, like GPT).

## Why this matters
This chapter sets up the vocabulary for the rest of the book. It defines tokens, embeddings, attention, and the split between representation models and generative models. Chapter 2 covers tokenization and embeddings in depth. Chapter 3 looks inside the Transformer itself.

## Direct quotes from the source
> [!quote] On what "Language AI" means in this book
> "We use the term Language AI to encompass technologies that technically might not be LLMs but still have a significant impact on the field, like how retrieval systems can give LLMs superpowers."

> [!quote] On the moving definition of "large"
> "'Large' is arbitrary and what might be considered a large model today could be small tomorrow. ... to us, 'large language models' are also models that do not generate text and can be run on consumer hardware."

> [!quote] On the two-step training process
> "Creating LLMs, in contrast, typically consists of at least two steps: [pretraining, to learn] grammar, context, and language patterns... [and fine-tuning, to] adapt to specific tasks or to exhibit desired behavior."

> [!quote] On representation models versus generative models
> "Representation models mainly focus on representing language, for instance, by creating embeddings, and typically do not generate text. In contrast, generative models focus primarily on generating text and typically are not trained to generate embeddings."

> [!quote] On the book's target hardware
> "This book is for the GPU-poor! We will use models that users can run without the most expensive GPU(s) available or a big budget."[^15]

## The chapter in full (so you never need to go back to the source)

### Setting the stage
The authors treat 2023 as the year ChatGPT reshaped Language AI. Language AI is the authors' term for the field. It is close in meaning to NLP (natural language processing). ChatGPT reached 1 million users in 5 days and 100 million users in 2 months. The authors state that LLMs are more than a single model. The book covers the whole toolbox: bag-of-words, embeddings, encoder-only Transformers, and decoder-only Transformers. It does not cover only the newest generative chatbot.

John McCarthy gave a 2007 definition of artificial intelligence (AI). The book quotes it as "the science and engineering of making intelligent machines... not confined to methods that are biologically observable." The authors note that people apply the term AI loosely. For example, game characters that run on plain if-else logic also get called AI. Language AI is the subfield of AI for understanding, processing, and generating human language. The book uses the terms Language AI and NLP in the same way.

### A recent history of Language AI
The chapter walks through four stages for representing language as numbers.

**1. Bag-of-words (popular from the 2000s, first described in the 1950s).** This method splits text into words, builds a vocabulary of every unique word across the documents, then represents each document as a vector of word counts. The book calls this a representation model, since it turns text into vectors. It has no sense of meaning. It treats language as a literal bag of words with no connection between the words. The authors note that this method is not obsolete. Chapter 5 shows it working alongside modern models to label topic clusters.

**2. Dense vector embeddings: word2vec (2013).** Word2vec was one of the first successful attempts at embeddings that capture meaning rather than only counts. An embedding is a vector representation of data that tries to capture its meaning. Word2vec trains a neural network to predict whether two words are likely to appear next to each other in a sentence. Training starts from random vectors (for example 50 numbers per word) and updates them so that words that appear in similar contexts end up with similar embeddings. The individual numbers in an embedding do not map to single human concepts. The properties "newborn" and "human" in the book's example are a simplification used to explain the idea. Together, these numbers let you measure how similar two words are with a distance calculation. If you compress embeddings into two dimensions, words with similar meaning cluster together.

The book separates embeddings by **level**: bag-of-words creates one embedding per document. Word2vec creates one embedding per word. Later chapters also cover sentence- and document-level embeddings (Chapter 2), used for classification (Chapter 4), clustering (Chapter 5), and semantic search and retrieval-augmented generation (Chapter 8).

**3. Encoding and decoding context with attention: recurrent neural networks, 2014.** A static word2vec embedding cannot tell apart the two meanings of "bank" (a financial bank or a riverbank), because the embedding never changes with context. Recurrent neural networks (RNNs) solved part of this problem with an encoder and a decoder. The encoder reads an input sequence one token at a time and compresses it into one context embedding. The decoder then generates the output sequence one token at a time, feeding each generated token back in to produce the next one. The book's running example is a translation: "I love llamas" becomes "Ik hou van lama's."

A single fixed-size context embedding struggles to represent long sentences. Attention (Bahdanau et al., 2014) fixed this. Attention lets the decoder look back at all of the encoder's hidden states and weight them by relevance, instead of relying on one compressed vector. For example, when generating "lama's," attention gives the input word "llamas" a high weight and the word "I" a low weight. This made RNNs much better at handling long sequences. RNNs still process one token at a time. This blocks parallel computation across time steps during training.

**4. "Attention Is All You Need": the Transformer, 2017.** This paper removed recurrence entirely. The resulting architecture, the Transformer, uses only attention, built from stacked encoder and decoder blocks. Because there is no recurrence, training runs in parallel across the whole sequence. This parallel training is much faster than an RNN. Each encoder block pairs self-attention with a feedforward network. Self-attention differs from the earlier RNN-based attention in one key way: it attends to all positions in a single sequence in one pass, both earlier and later in the sequence, instead of moving through the sequence one token at a time. The decoder adds one extra attention layer that looks at the encoder's output. The decoder's own self-attention layer is masked, so it can attend only to earlier positions. It cannot see tokens that come later in the sequence while generating the current one.

### Two families split off the Transformer
**Representation models, encoder-only: BERT, 2018.** BERT (Bidirectional Encoder Representations from Transformers) keeps only the encoder stack. BERT-base stacks 12 encoders. It adds a special `[CLS]` token whose final representation stands in for the whole input. BERT trains with masked language modeling: the model hides part of the input and must predict the hidden part. This pretrain-then-fine-tune pattern defines transfer learning. A team first pretrains the model on a huge text corpus, for example all of Wikipedia, so it learns general language patterns. The team then fine-tunes that same model, cheaply, on one specific task, such as classification. BERT-style models produce useful embeddings at almost every layer. This makes them useful for feature extraction even without fine-tuning them on a specific task. The book calls encoder-only models **representation models** and marks them teal with a vector icon in its diagrams. The book uses them for classification (Chapter 4), clustering (Chapter 5), and semantic search (Chapter 8).

**Generative models, decoder-only: GPT, 2018.** GPT-1 stacks decoder blocks only. The team trained it on 7,000 books plus Common Crawl web data, producing a 117-million-parameter model. Scaling followed fast: GPT-2 reached 1.5 billion parameters and GPT-3 reached 175 billion parameters. The field commonly calls decoder-only models "LLMs," especially at large scale. These models work as **completion models**: given a prompt, the model predicts the text most likely to follow it. Fine-tuning a completion model into an "instruct" or "chat" model teaches it to answer questions instead of only continuing text. This fine-tuning step made products like ChatGPT possible. One key limit on a model's capacity is its **context length** or **context window**, the maximum number of tokens the model can process at once. Because generation is autoregressive, the active context grows as the model generates more tokens. In the book's diagrams, generative models are pink with a chat icon.

**2023, "The Year of Generative AI."** ChatGPT the product launched on the GPT-3.5 model, and later moved to GPT-4. The authors draw a clear line between the product (ChatGPT) and the underlying model (GPT-3.5, then GPT-4). Beyond the GPT line, both open and proprietary LLMs grew in number fast. Teams can fine-tune open base models, which the book calls **foundation models**, for further tasks. Two non-Transformer architectures, Mamba and RWKV, appeared as attempts to match Transformer performance while gaining longer context windows or faster inference. See the Community perspective section below for what happened to them since.

### Why "large language model" is a moving target
The authors push back against the common habit of treating "LLM" as only a large, generative, decoder-only model. They raise two test cases. First: take a model with GPT-3's capability but 10 times smaller. Does it stop being a "large" language model? Second: take a model as large as GPT-4 that classifies text accurately but never generates text. Does it stop being a "language model"? Their conclusion: a naming rule must not exclude capable models just because of its wording. For this book, the term "LLM" also covers non-generative representation models and models under 1 billion parameters that run on consumer hardware. This is a wider definition than common usage in the press.

### The two-step training process
Traditional machine learning trains one model for one task in a single step. Building an LLM takes at least two steps.

1. **Pretraining (language modeling).** This is the costly step. The model learns grammar, context, and language patterns from a huge text corpus. The model has no task-specific direction beyond predicting the next word, or the masked word for encoder models. The result is a **foundation model** or **base model**. A base model does not yet follow instructions. Llama 2 trained on 2 trillion tokens, a figure the book uses to show the scale involved.
2. **Fine-tuning (post-training).** This is a narrower, far cheaper second training phase. It adapts the pretrained model to a specific task, such as classification, or to a specific behavior, such as instruction-following. Chapter 12 covers fine-tuning methods in depth. Teams can stack further alignment steps, such as preference tuning, on top of fine-tuning.

### Applications, with five concrete examples
- Supervised classification, for example review sentiment: see Chapter 4 (pretrained models) and Chapter 11 (fine-tuned models).
- Unsupervised classification or topic discovery with no labels: see Chapter 5. This uses encoder models for clustering and decoder models for labeling the topics.
- Retrieval and semantic search over documents, with an optional custom embedding model: see Chapter 8 and Chapter 12.
- A chatbot that combines prompt engineering, retrieval-augmented generation, and fine-tuning: see Chapter 6, Chapter 8, and Chapter 12.
- Multimodal reasoning, for example writing a recipe from a photo of a fridge: see Chapter 9.

### Responsible development: five concerns the authors raise
1. **Bias and fairness.** Training data can carry biases that teams rarely disclose. A model can learn these biases and amplify them.
2. **Transparency and accountability.** A person often cannot tell whether they are talking to a human or an LLM. This matters in regulated settings, for example medical applications.
3. **Generating harmful content.** An LLM can state false information with high confidence. People can also use an LLM to generate misinformation at scale.
4. **Intellectual property.** It is unclear who owns LLM output. Without access to the training data, nobody can confirm whether the model reproduces copyrighted material.
5. **Regulation.** Governments started to regulate LLMs, for example through the EU AI Act, which covers foundation models.

### Hardware reality: the book targets the "GPU-poor"
VRAM, the memory on a GPU, sets the hard limit for training and running a model. Below a certain VRAM amount, some models cannot run at all. Training or fine-tuning at scale costs a large amount of money. The book estimates that training Llama 2 cost over $5,000,000, based on 3,311,616 GPU-hours at $1.50 per hour for A100-80GB GPUs. The book's target baseline is a free Google Colab T4 instance with 16GB of VRAM. Its main running example, **Phi-3-mini**, has 3.8 billion parameters, carries an MIT license, and runs under 8GB of VRAM (under 6GB with quantization, a compression method covered in Chapters 7 and 12).

### Proprietary models versus open models
**Proprietary (closed) models**, for example GPT-4 and Claude, keep their weights and architecture secret. Users access them only through an API. Benefits: no GPU needed, the provider handles hosting and scaling, and these models often perform better due to heavy investment from their providers. Drawbacks: ongoing cost, no way to fine-tune the model yourself, and your data goes to the provider.

**Open models**, for example Command R, the Mistral models, Phi, and Llama, share their weights and often their code. Licensing terms vary. Some "open" models restrict commercial use, which some in the field argue disqualifies them from the label "open source" (see Community perspective below). Benefits: full control over the model, local fine-tuning, no API dependency, and strong community tooling, for example Hugging Face. Drawbacks: you need real hardware, and more setup knowledge. The authors state a preference for open models wherever they can use them, since open models let a user inspect and change them.

The book focuses on **backend frameworks with no graphical interface**, for example llama.cpp, LangChain, and Hugging Face Transformers, rather than trying to cover every framework. The authors reason that a solid grasp of the fundamentals transfers to any framework a reader meets later. GUI-based local chat tools, for example text-generation-webui, KoboldCpp, and LM Studio, serve readers who want a chat interface without writing code.

### Generating the first text: the Phi-3-mini walkthrough
The Hugging Face Hub hosts over 800,000 models at the time of writing. It is the main source for finding and downloading open models. Loading an LLM means loading two parts: the model, and its tokenizer. The tokenizer splits text into tokens before the model processes it. The worked example loads `microsoft/Phi-3-mini-4k-instruct` with `AutoModelForCausalLM` and `AutoTokenizer`, then wraps both in a `pipeline("text-generation", ...)` call for convenience. Three parameters matter here.
- `return_full_text=False` returns only the generated continuation, not the echoed prompt.
- `max_new_tokens=500` caps the output length, so the model does not run until it exhausts its context window.
- `do_sample=False` sets greedy decoding: the model always picks the single most likely next token. Chapter 6 covers sampling methods that add controlled randomness to the output.

The example passes prompts as a list of role and content pairs, here a single `{"role": "user", "content": ...}` entry. This format matches the chat-message format used across the book and across most LLM APIs. The chapter's actual generated output, word for word: "Why don't chickens like to go to the gym? Because they can't crack the egg-sistence of it!"

## Core concepts (quick-scan version)

| Concept | One-line definition | First appears |
|---|---|---|
| Bag-of-words | Represents text as word-count vectors with no sense of meaning | 1950s, popular in the 2000s |
| Embedding | A vector representation that tries to capture meaning | word2vec, 2013 |
| word2vec | A neural network trained to predict neighboring words, producing word embeddings | 2013 |
| Attention | Lets a model weight which input parts matter most to the current output | 2014 (Bahdanau et al.) |
| Transformer | An attention-only architecture with no recurrence, trainable in parallel | 2017, "Attention Is All You Need" |
| Self-attention | Attention within one sequence, looking both earlier and later in one pass | Transformer encoder |
| Masked self-attention | Decoder-side attention limited to earlier positions only | Transformer decoder |
| BERT | An encoder-only Transformer, pretrained with masked language modeling, producing representations | 2018 |
| GPT-1 | A decoder-only Transformer, generating text one token at a time | 2018 |
| Representation model | The book's term for an encoder-only model focused on embeddings, not generation | n/a |
| Generative model | The book's term for a decoder-only model focused on generating text | n/a |
| Context length (context window) | The maximum number of tokens an LLM can process at once | n/a |
| Foundation model (base model) | The output of pretraining alone, before fine-tuning. It does not follow instructions | n/a |
| Pretraining | The large-scale, general, costly first training phase | n/a |
| Fine-tuning (post-training) | The cheaper, narrow second training phase for one task or behavior | n/a |
| GPU-poor | An informal term for lacking the GPU budget or VRAM for large-scale training | n/a |

## Explain it in plain words (the Feynman test)
A computer only understands numbers, but you want it to understand a sentence. The simplest trick: count how many times each word appears. This is **bag-of-words**. It works like describing a fruit salad only by counting how many pieces of each fruit sit in the bowl. You know what is in it, but nothing about how the pieces relate to each other.

**Embeddings** are a smarter trick. Instead of counting a word, you give it a list of numbers that is meant to capture its "meaning." A trait list can describe a person this way too: height, friendliness, how much they like dogs, instead of just their name. Words with similar meaning end up with similar number-lists. Two friendly dog-lovers land close together when you plot their trait-lists on a chart.

Here is the next problem. The word "bank" means something different in "I sat by the river bank" than in "I went to the bank." A plain embedding is stuck with one fixed meaning, like a dictionary entry that never looks at the sentence around it. **Attention** fixes this. It lets the computer look around the sentence and decide, word by word, which other words deserve the most focus right now, the same way you reread the words around "bank" to work out which meaning fits.

The **Transformer** is a machine built almost entirely from this "look around and decide what matters" trick. Because it does not have to read words strictly one at a time, like reading a book start to finish, it can run many parts of this calculation at once. This is like a hundred readers each looking at a different part of the sentence at the same time, instead of one reader moving word by word.

Last point: **BERT** is a Transformer built to understand a sentence, like a highly attentive reader who can summarize what they read. **GPT** is a Transformer built to continue a sentence, like a highly attentive writer who can keep a story going. This split between understanding and continuing shows up constantly for the rest of the book.

## First-principles breakdown
The chapter's central claim: attention-based Transformers beat earlier sequential architectures (RNNs) because Transformers represent context better and train faster. The analysis below breaks this claim down into what must be true for it to hold.

**Ground truths this depends on.** First, compressing an entire sentence into one fixed-size vector, the RNN's context embedding, loses information as the sentence grows longer. This is a hard capacity limit set by information theory, independent of the specific architecture. Second, matrix multiplication across all sequence positions at once runs in parallel on a GPU, while a recurrence, where each step needs the previous step's output, cannot run out of order. This is a property of the computation graph, not of attention on its own. Third, giving the decoder direct, weighted access to every encoder position, instead of one compressed summary, carries strictly more information than a single vector can hold. This gives the biggest benefit on long sequences specifically. The book frames attention's original purpose as fixing a long-sequence failure, not as a general accuracy boost on short sequences.

**What is backed by evidence versus stated as fact.** The parallel-training speed claim follows directly from removing sequential recurrence. Evidence supports it directly. The "better representation" claim needs more care than the chapter's text suggests. Attention's advantage grows largest on long or structurally complex sequences. On very short sequences, a well-tuned RNN with attention can match a Transformer. The chapter does not state how long a sequence must be before a Transformer wins. That remains an open empirical question the architecture description alone does not answer.

**A hidden assumption worth flagging.** The chapter, and the field in general around 2017, assumes that sequence length is the main bottleneck attention needs to solve. But self-attention's compute cost grows with the square of the sequence length, since every token attends to every other token. This is exactly why Chapter 3 covers "Recent Improvements to the Transformer Architecture," and why Mamba and RWKV (both mentioned in this chapter as linear-time alternatives) exist at all. In short, the chapter presents attention as a pure improvement. It actually traded one bottleneck (an RNN's sequential compute, which blocks parallel execution) for a different one (attention's compute and memory cost, which grows with the square of sequence length). The book has not introduced this trade-off yet at this point in the chapter.

**A boundary condition.** The "GPU-poor" framing and the VRAM-bound examples in this chapter apply only to running or fine-tuning a model of a given size. The underlying quadratic-cost limit of attention comes from the architecture, not from VRAM. This is why newer long-context work relies on linear-attention variants and hybrid Mamba-attention stacks (see Community perspective below), not only on bigger GPUs.

## Visual representation

![A peek into the history of Language AI](../Hands-On%20Large%20Language%20Models/Images/Fig1-1-history-of-language-ai.png)
*Figure 1-1 (original figure from the book): the historical path from bag-of-words through word2vec, RNN attention, Transformers, BERT and GPT, to modern LLMs.*

```mermaid
timeline
    title History of Language AI (per this chapter)
    1950s : Bag-of-words first described
    2000s : Bag-of-words becomes popular
    2013 : word2vec, dense trainable embeddings
    2014 : RNN encoder-decoder with attention
    2017 : Transformer, "Attention Is All You Need", attention only, parallel training
    2018 : BERT (encoder-only) and GPT-1 (decoder-only) split off the Transformer
    2019-2023 : GPT-2 through GPT-4, Llama, Mistral, Phi, and the Year of Generative AI
```

![The Transformer stacks encoder and decoder blocks](../Hands-On%20Large%20Language%20Models/Images/Fig1-16-transformer-encoder-decoder-stack.png)
*Figure 1-16 (original figure from the book): encoder blocks (teal) and decoder blocks (pink) stacked together, translating "I love llamas" into "Ik hou van lama's."*

```mermaid
flowchart TB
    subgraph Transformer["Transformer, 2017"]
        direction TB
        Enc["Encoder stack\nself-attention plus feedforward\nrepeated N times"]
        Dec["Decoder stack\nmasked self-attention, encoder-attention, feedforward\nrepeated N times"]
        Enc --> Dec
    end
    In["Input sequence"] --> Enc
    Dec --> Out["Output sequence, generated one token at a time"]

    BERT["BERT, 2018\nEncoder-only\nRepresentation model"] -.derived from.-> Enc
    GPT["GPT-1, 2018\nDecoder-only\nGenerative model"] -.derived from.-> Dec
```

![BERT: 12 stacked encoder blocks](../Hands-On%20Large%20Language%20Models/Images/Fig1-21-bert-architecture.png)
*Figure 1-21 (original figure from the book): BERT-base's 12-encoder stack, with the `[CLS]` token standing in for the whole input.*

![GPT-1: decoder-only stack](../Hands-On%20Large%20Language%20Models/Images/Fig1-24-gpt1-architecture.png)
*Figure 1-24 (original figure from the book): GPT-1's decoder-only architecture, with the encoder-attention block removed entirely.*

![Traditional ML (one step) compared with LLM training (pretrain then fine-tune)](../Hands-On%20Large%20Language%20Models/Images/Fig1-30-llm-training-paradigm.png)
*Figure 1-30 (original figure from the book): the two-step LLM training process, compared with the single-step process used in traditional machine learning.*

```mermaid
flowchart LR
    A[Internet-scale\ntext corpus] -->|Pretraining\npredict the next or masked token| B[Foundation model\nbase model, no instruction-following]
    B -->|Fine-tuning\non narrow task data| C[Task-specific model\nor instruct/chat model]
    C -->|optional further\nalignment, Chapter 12| D[Preference-tuned model]
```

## Worked example: built directly in your vault
The vault now holds a runnable copy of the chapter's Phi-3-mini text-generation example, at [Examples/ch1_first_generation.py](../Hands-On%20Large%20Language%20Models/Examples/ch1_first_generation.py). It matches the book's code: the model load, the tokenizer, and the pipeline call with `return_full_text=False`, `max_new_tokens=500`, and `do_sample=False`. It also adds a small step that confirms the pipeline returned non-empty text. Running it needs a CUDA GPU with at least 8GB of VRAM, or the book's companion Google Colab notebooks if you have no local GPU.

## Real-world implementation guide
1. Install `transformers`, `torch`, and `accelerate` in a fresh virtual environment, or open a free Google Colab notebook. Colab needs no local GPU.
2. Run [ch1_first_generation.py](../Hands-On%20Large%20Language%20Models/Examples/ch1_first_generation.py) as written to confirm your setup can load and run a 3.8-billion-parameter model end to end.
3. Swap in a different Hugging Face model ID, for example another small instruct model, to confirm that the pipeline pattern (`AutoModelForCausalLM`, `AutoTokenizer`, and `pipeline`) works across models with few changes, as the chapter states.
4. Set `do_sample=True` and add a `temperature` value (a preview of Chapter 6). Compare the outputs across repeated runs to feel the difference between greedy and sampled generation.
5. Before you move to another chapter, state out loud, without looking back at this note, the difference between a representation model and a generative model. Nearly every later chapter assumes you know this difference.

- [ ] Ran the chapter's exact example, locally or in Colab
- [ ] Swapped in a different Hugging Face model ID and reran it
- [ ] Compared greedy output (`do_sample=False`) with sampled output on the same prompt

## What the source does not tell you: community perspective (2025-2026)
- **Mamba and RWKV did not replace Transformers. Hybrid models did better.** As of 2025 and 2026, pure Transformers remain the default choice for most frontier reasoning and chat models. Hybrid architectures that mix Mamba or state-space layers with a minority of attention layers, for example AI21's Jamba, NVIDIA's Nemotron-H, and IBM's Granite 4.0, now win in production. IBM reports over 70% lower memory use and about 2 times faster inference for Granite 4.0. Pure state-space models still lag on precise in-context recall and complex reasoning, but they excel at very long context, 256K to over 1M tokens, and at edge or CPU inference. RWKV-7 ("Goose") and Mamba-3 (ICLR 2026) mark the current state of the art among pure state-space lines. This updates the chapter's framing of Mamba and RWKV as promising new architectures. The real 2026 story: these architectures mostly won by attaching to Transformers, not by replacing them. (See [Algorithmine, "Mamba, RWKV, and the Race to Replace Transformers: A 2026 Architecture Showdown"](https://algorithmine.com/learn/mamba-rwkv-vs-transformers-2026) and [Acing AI, "State Space Models in 2026"](https://acingai.com/articles/state-space-models-2026).)
- **"Open" and "open source" are now formally contested terms, not a licensing footnote.** The chapter's open-versus-proprietary section understates how contested "open" has become. The Open Source Initiative's OSAID (Open Source AI Definition 1.0) drew public criticism from Bruce Perens, author of the original Open Source Definition, who called it "openwashing." His objection: many "open" model releases share only the weights, not the training data or a reproducible training pipeline. Artificial Analysis now measures this gap directly with an "Openness Index," scoring Nvidia's Nemotron family at about 83% and several Chinese frontier open-weight releases under 50%. ([The Register, "Open weights are not open source"](https://www.theregister.com/columnists/2026/09/15/open-weights-are-not-open-source-why-ais-favorite-label-is-under-dispute/5295436))
- **The gap between open and closed model performance shrunk a great deal.** By 2026 the leading open-weight models reach close to parity with proprietary frontier models on many benchmarks. This complicates the chapter's 2024-era framing, which states that proprietary models "tend to be more performant" due to heavy investment. That gap was real when the authors wrote the book. The gap narrowed in the time since. ([KDnuggets, "Open Source vs. Proprietary LLMs: A 2026 Decision Framework"](https://www.kdnuggets.com/open-source-vs-proprietary-llms-a-decision-framework-for-2026))
- **Model scale kept climbing well past the GPT-4-era numbers in this chapter.** By mid-2026, the largest open-weight models, Moonshot AI's Kimi K3 at 2.8 trillion parameters and Alibaba's Qwen3.8 at 2.4 trillion parameters, dwarf the GPT-3 figure (175 billion parameters) this chapter uses as its largest concrete example. Treat every parameter count in this chapter as a snapshot in time, not a ceiling.

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. Treat this chapter as the vocabulary contract for the rest of the book. The terms representation versus generative, pretraining versus fine-tuning, and context length get referenced constantly with no further definition. If a later chapter's explanation feels like it assumes something you have not seen, it is almost certainly assuming one of these five terms.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State the four-stage history from memory: bag-of-words, word2vec, RNN with attention, Transformer. Explain why each stage got replaced, not only that it did.
- [ ] State the difference between a representation model and a generative model from memory.
- [ ] Set up a working Python environment, local GPU or Colab, that can run the chapter's Phi-3-mini example. Done, see [Examples/ch1_first_generation.py](../Hands-On%20Large%20Language%20Models/Examples/ch1_first_generation.py).
- [ ] Know the VRAM limit you are working under for the rest of the book's hands-on chapters.

## Questions / things to decide for your own vault
- Do you have local GPU access, and how much VRAM, or will you run every code example in this source's folder through Google Colab? Your answer decides whether to keep `Examples/` scripts as plain `.py` files, the current choice, or convert them to notebooks later.

## Practice
- Exercises: [[Chapter 1 - Exercises]], Answers: [[Chapter 1 - Exercises - Answers]]
- Quiz: [[Chapter 1 - Quiz]], Answers: [[Chapter 1 - Quiz - Answers]]
- First-principles assignments: [[Chapter 1 - First-Principles Assignments]], Answers: [[Chapter 1 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch1`. See [[Hands-On Large Language Models - Flashcards]]

## Video
Jay Alammar, this book's co-author, maintains "The Illustrated Transformer" and related visual guides that predate and parallel this chapter's own diagrams. See [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) for the author's own visual walkthrough of the architecture this chapter introduces. The chapter credits this guide as the basis for its Figure 1-16 style diagrams.

## Sources (external, beyond the original material)
- [Algorithmine: Mamba, RWKV, and the Race to Replace Transformers, A 2026 Architecture Showdown](https://algorithmine.com/learn/mamba-rwkv-vs-transformers-2026)
- [Acing AI: State Space Models in 2026, The Recall Gap, and What Finally Closed It](https://acingai.com/articles/state-space-models-2026)
- [The Register: Open weights are not open source](https://www.theregister.com/columnists/2026/09/15/open-weights-are-not-open-source-why-ais-favorite-label-is-under-dispute/5295436)
- [KDnuggets: Open Source vs. Proprietary LLMs, A Decision Framework for 2026](https://www.kdnuggets.com/open-source-vs-proprietary-llms-a-decision-framework-for-2026)
- [Jay Alammar: The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)

## Footnotes
[^15]: The models trained for 3,311,616 GPU hours. A GPU hour is training time multiplied by the number of GPUs used. This figure is the basis for the book's estimate that Llama 2 training cost over $5,000,000.

Full chapter reference list, using the book's own numbering:
- J. McCarthy (2007), "What is artificial intelligence?"
- Sebastiani (2002), "Machine learning in automated text categorization," ACM Computing Surveys 34.1
- Mikolov et al. (2013), "Efficient estimation of word representations in vector space," arXiv:1301.3781
- Bahdanau, Cho, and Bengio (2014), "Neural machine translation by jointly learning to align and translate," arXiv:1409.0473
- Vaswani et al. (2017), "Attention is all you need," NeurIPS 30
- Devlin et al. (2018), "BERT: Pre-training of deep bidirectional transformers for language understanding," arXiv:1810.04805
- Radford et al. (2018), "Improving language understanding by generative pre-training"
- Radford et al. (2019), "Language models are unsupervised multitask learners," OpenAI Blog 1.8
- Brown et al. (2020), "Language models are few-shot learners," NeurIPS 33
- OpenAI (2023), "GPT-4 technical report," arXiv:2303.08774
- Gu and Dao (2023), "Mamba: Linear-time sequence modeling with selective state spaces," arXiv:2312.00752
- Peng et al. (2023), "RWKV: Reinventing RNNs for the transformer era," arXiv:2305.13048
- Touvron et al. (2023), "Llama 2: Open foundation and fine-tuned chat models," arXiv:2307.09288
- Abdin et al. (2024), "Phi-3 technical report," arXiv:2404.14219

## Claude's pick: what matters most
- The split between representation models and generative models (encoder-only versus decoder-only) is the single most important distinction in this chapter. Nearly every later chapter's model choice traces back to it.
- The two-step pretrain-then-fine-tune process is worth learning early. Most of Part III (Chapters 10 through 12) builds on doing the fine-tuning step well.
- The quadratic attention-cost trade-off, flagged in the First-principles breakdown above, is not stated directly in this chapter. It is the reason Chapter 3's section on recent Transformer improvements exists. Watch for it when you get there.

## Related
- Previous: *(first chapter)*
- Next: [[Chapter 2 - Tokens and Embeddings]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
