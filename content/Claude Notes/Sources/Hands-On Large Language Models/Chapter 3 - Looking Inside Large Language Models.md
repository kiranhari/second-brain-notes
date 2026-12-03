---
title: "Chapter 3: Looking Inside Large Language Models"
book: "[[Hands-On Large Language Models - MOC]]"
chapter: 3
tags: [book-notes, llm, transformers, attention, rope]
status: done
---

# Chapter 3: Looking Inside Large Language Models

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 3: "Looking Inside Large Language Models." Source: user's uploaded PDF, pages 115 to 158.

> [!summary] One-line takeaway
> A Transformer LLM generates one token at a time, in a loop, by passing tokens through a tokenizer, a stack of Transformer blocks, and a language modeling head. Inside each block, a feedforward network stores learned patterns and an attention layer pulls in relevant context from earlier tokens.

## Why this matters
Chapters 1 and 2 named the pieces: tokens, embeddings, attention, Transformer blocks. This chapter opens the box and walks through the actual forward pass, step by step, with real code. It is the last conceptual chapter before Part II moves into applications.

## Direct quotes from the source
> [!quote] On how generation actually works
> "The model does not generate the text all in one operation; it actually generates one token at a time."

> [!quote] On why this style of model gets called autoregressive
> "There's a specific word used in machine learning to describe models that consume their earlier predictions to make later predictions... They're called autoregressive models."

> [!quote] On the two parts of a Transformer block
> "A Transformer block is made up of two successive components: 1. The attention layer is mainly concerned with incorporating relevant information from other input tokens and positions. 2. The feedforward layer houses the majority of the model's processing capacity."

> [!quote] On what attention actually decides
> "For the model to predict what comes after 'it,' it needs to know what 'it' refers to. Does it refer to the dog or the squirrel?"

## The chapter in full (so you never need to go back to the source)

### Generation is a loop, one token at a time
A Transformer LLM looks, from the outside, like a system that reads a prompt and writes a response. In reality, it writes one token, appends that token to the input, and repeats. Each repeat is one **forward pass**: the inputs flow once through the whole network to produce one output. Software wraps this forward pass in a loop that keeps extending the generated text until it stops. A model that consumes its own earlier output as input for the next step is called **autoregressive**. This is the key term that separates text-generation models, which are autoregressive, from representation models like BERT, which process a whole input at once and are not.

### Three components: tokenizer, Transformer stack, LM head
A Transformer LLM has three major parts. The **tokenizer** breaks text into token IDs (Chapter 2). The **stack of Transformer blocks** does the actual processing. The **language modeling head (LM head)**, a simple neural network layer, turns the stack's final output into a probability score for every token in the vocabulary. Printing the Phi-3 model object shows this directly: an `embed_tokens` layer holding 32,064 token embeddings of 3,072 values each, 32 stacked `Phi3DecoderLayer` blocks (each containing a self-attention layer and a feedforward "mlp" layer), and a final `lm_head` that maps a 3,072-value vector to 32,064 probability scores, one per vocabulary token.

### Picking one token: decoding strategies
The LM head's output is a probability score for every token in the vocabulary. The simplest way to pick one token is **greedy decoding**: always take the highest-scoring token. In practice, this rarely gives the best results. A better approach samples from the probability distribution itself, so a token with a 40% probability has a 40% chance of being chosen, not a guarantee. Greedy decoding is what happens when you set an LLM's temperature parameter to zero (Chapter 6 covers temperature and other sampling parameters in depth). The book demonstrates this directly: feeding "The capital of France is" through the model body (`model.model(input_ids)`) and then the LM head (`model.lm_head(...)`) produces a score for every vocabulary token, and taking the highest-scoring one (`argmax`) decodes to "Paris."

### Parallel processing and the meaning of context length
Each input token flows through its own computation track, or stream, largely independent of the other tracks except where attention connects them. A model's **context length** is the number of these streams it can run at once, which caps how many tokens it can process in a single forward pass. For text generation, only the final stream's output, corresponding to the last token, actually gets used by the LM head to predict the next token. The earlier streams still matter: their intermediate outputs feed into the attention calculations that shape the final stream's result, even though their own final outputs go unused.

### Caching keys and values speeds generation up a great deal
Generating a second token repeats the forward pass with one more token appended. Without optimization, this means recomputing every earlier token's processing from scratch each time. Caching the results of the attention mechanism's **keys and values**, so only the newest token's stream needs fresh computation, is called the **keys and values (kv) cache**. The book measures this directly on a Colab T4 GPU: generating 100 tokens takes 4.5 seconds with the cache enabled and 21.8 seconds with it disabled, nearly a 5 times difference. This speed gap is also why LLM APIs stream output token by token as it generates, rather than making a user wait for the full response.

### Inside a Transformer block: feedforward network and attention
A Transformer block has two parts in sequence. The **feedforward neural network** holds most of the model's learned knowledge: facts, patterns, and associations memorized from training data, for example completing "The Shawshank" with "Redemption." The book stresses that this is not simple lookup: the same machinery that memorizes also interpolates between data points, letting the model generalize to inputs it never saw during training.

The **attention layer** pulls in context the feedforward layer alone cannot supply. Given "The dog chased the squirrel because it," only context tells you whether "it" refers to the dog or the squirrel. Attention incorporates information from earlier tokens into the representation of the token currently being processed, based on patterns the model learned during training (for example, an earlier mention of "she" referring to the dog makes "it" more likely to mean the squirrel).

### How attention is calculated: queries, keys, and values
Attention runs in two steps. First, it scores how relevant each earlier token is to the token currently being processed. Second, it combines information from earlier tokens, weighted by those relevance scores, into one output vector. Training produces three projection matrices per attention head: a **query** matrix, a **key** matrix, and a **value** matrix. Multiplying the layer's inputs by these three matrices produces three new matrices, named after the projections: queries, keys, and values.

**Relevance scoring** multiplies the current position's query vector against the keys matrix, then applies softmax so the resulting scores sum to 1. **Combining information** multiplies each earlier token's value vector by its relevance score, then sums the results into the attention layer's output for the current position. To give the model more attention capacity, this whole process runs multiple times in parallel, each copy called an **attention head**, with results from all heads combined at the end.

### Recent improvements to the Transformer architecture
Since the original Transformer, several architectural refinements have become common in newer models like Llama 2 and 3.

- **Local and sparse attention.** Limiting how many earlier tokens a block can attend to reduces the cost of the (quadratic) attention calculation. GPT-3 interleaves full-attention blocks with sparse-attention blocks rather than using sparse attention everywhere, since quality degrades badly if every block sees only a few earlier tokens. Decoder blocks can only attend to earlier tokens, which this book calls autoregressive or causal masking. BERT's encoder, by contrast, attends in both directions. This is what the "B" in BERT, bidirectional, refers to.
- **Multi-query and grouped-query attention.** The original Transformer gives every attention head its own query, key, and value matrices. Multi-query attention shares one keys matrix and one value matrix across all heads, keeping only the queries matrix unique per head, which saves memory but can hurt quality as models scale up. Grouped-query attention is a middle ground: it shares keys and values matrices across groups of heads rather than across every head, trading a little of multi-query's efficiency for a real quality gain. Llama 2 and 3 use grouped-query attention.
- **Flash Attention.** A method and implementation that speeds up both training and inference by optimizing how data moves between a GPU's fast, small shared memory (SRAM) and its larger, slower high-bandwidth memory (HBM), rather than changing the attention calculation's mathematical result.
- **Block-level tweaks.** Newer Transformer blocks apply layer normalization before the attention and feedforward layers (pre-normalization) rather than after, which reduces required training time. They also tend to use RMSNorm, simpler and more efficient than the original LayerNorm, and SwiGLU activation functions in place of the original ReLU.
- **Rotary positional embeddings (RoPE).** The original Transformer marks token position with absolute positional embeddings (first token is position 1, second is position 2, and so on), either computed with fixed geometric functions or learned during training. This causes a real problem at scale: training batches often pack several short, unrelated documents into one context window to avoid wasting space, and telling a document starting mid-batch that it starts at, for example, position 50 wrongly suggests unrelated earlier context belongs to it. RoPE instead encodes position by rotating a token's vector in its embedding space, and mixes this positional information into the queries and keys matrices specifically in the attention step, rather than only once at the very start of the forward pass. This naturally captures both a token's absolute and relative position.

## Core concepts (quick-scan version)

| Concept | One-line definition | Appears in |
|---|---|---|
| Forward pass | One full pass of inputs through the network, producing one output | n/a |
| Autoregressive model | A model that feeds its own earlier output back in as input for the next step | n/a |
| Language modeling head (LM head) | The final layer that scores every vocabulary token's probability | n/a |
| Greedy decoding | Always picking the single highest-scoring next token | n/a |
| Context length | The number of token streams a model can process in one forward pass | n/a |
| Keys and values (kv) cache | Storing earlier attention calculations so they are not repeated each step | n/a |
| Feedforward network | The Transformer block part that stores learned patterns and facts | n/a |
| Attention layer | The Transformer block part that pulls in relevant context from earlier tokens | n/a |
| Query, key, value matrices | The three learned projections that drive the attention calculation | n/a |
| Attention head | One parallel copy of the attention calculation | n/a |
| Sparse or local attention | Attention limited to a smaller set of earlier tokens, for efficiency | n/a |
| Multi-query attention | Attention sharing one keys and values matrix across all heads | n/a |
| Grouped-query attention | Attention sharing keys and values matrices across groups of heads | n/a |
| Flash Attention | An implementation that speeds up attention by optimizing GPU memory movement | n/a |
| RoPE (rotary positional embeddings) | Position encoding mixed into queries and keys during attention itself | n/a |

## Explain it in plain words (the Feynman test)
Picture a writer who can only add one word at a time, and who must read everything written so far, including their own last word, before choosing the next one. That is exactly how a Transformer LLM writes. Each single round of "read everything, pick the next word" is a forward pass. A model that works this way, feeding its own last word back in as part of the input, gets called autoregressive, a fancy word for "it uses its own earlier output to decide what comes next."

Inside the writer's head, two things happen. One part works like a vast memory of facts and patterns the writer studied beforehand, so if you say "The Shawshank," this part is primed to suggest "Redemption." The other part works like a spotlight the writer shines back over everything written so far, to figure out which earlier words matter right now. If the sentence says "the dog chased the squirrel because it," the spotlight decides whether "it" should point back at the dog or the squirrel, based on patterns learned from reading millions of real sentences.

The spotlight itself works in two steps. First, it scores how much attention each earlier word deserves right now. Second, it blends information from those earlier words together, weighted by those scores, into one combined answer. Running several spotlights side by side, instead of just one, lets the writer notice several different kinds of relationships at once, for example one spotlight tracking who "it" refers to while another tracks verb tense.

Finally, since the writer re-reads everything from scratch every single time it adds one word, that gets slow fast. Caching, remembering the spotlight's earlier work instead of redoing it from scratch each round, is the trick that makes real-time chat with an LLM possible at all.

## First-principles breakdown
The chapter's central claim: splitting a Transformer block into a feedforward layer and an attention layer, run in that order, gives the model both memorized knowledge and contextual flexibility that neither part alone can supply.

**Ground truths this depends on.** First, a function that maps a fixed input to a fixed output, which is what a feedforward layer is, can only encode patterns it has already seen enough times during training to memorize or interpolate. It has no mechanism to pull in information from a different position in the current input. Second, resolving an ambiguous reference (what "it" refers to) requires comparing the current token against specific other tokens in the same input, which is a fundamentally different kind of computation from recalling a fixed pattern. Third, running this comparison-and-combination step (attention) and this fixed-pattern-recall step (feedforward) as two separate layers, rather than merging them into one, lets each specialize, since gradient-based training tends to shape a layer toward whatever specific job it consistently needs to do.

**What is backed by evidence versus asserted as fact.** The claim that the feedforward layer stores most of the model's memorized knowledge rests on interpretability research the chapter references informally (the Shawshank Redemption example) rather than derives from first principles. It is a widely supported empirical finding in the field, not a logical necessity of the architecture. The claim that attention resolves reference ambiguity follows more directly from the mechanism itself: attention's relevance-scoring step is mathematically built to compare the current token's query against every earlier token's key, so resolving a reference is close to what the mechanism was built to compute, not just an emergent side effect.

**A hidden assumption worth flagging.** The chapter frames attention and the feedforward layer as a clean division of labor, context-handling versus knowledge-storage, but real trained models mix these roles more than the clean story suggests. Some factual recall depends partly on attention retrieving relevant earlier context before the feedforward layer can act on it, and some attention patterns themselves get shaped by patterns the model effectively memorized during training. The two-part split is a strong simplifying model, useful for building an intuition, not a strict, cleanly separable division inside a trained network.

**A boundary condition.** The efficiency techniques in this chapter, sparse attention, multi-query attention, grouped-query attention, Flash Attention, all target the same underlying problem flagged in Chapter 1 and Chapter 2's first-principles breakdowns: full self-attention's cost grows with the square of sequence length. Each technique makes a different trade-off along that same cost curve. None of them removes the quadratic relationship entirely. That requires a different kind of architecture altogether, for example the Mamba and RWKV alternatives raised in Chapter 1's Community perspective section.

## Visual representation

![The three major components of a Transformer LLM](../Hands-On%20Large%20Language%20Models/Images/Fig3-4-transformer-llm-components.png)
*Figure 3-4 (original figure from the book): tokenizer, stack of Transformer blocks, and language modeling head.*

```mermaid
flowchart LR
    A[Prompt text] --> B[Tokenizer\nbreaks text into token IDs]
    B --> C[Stack of Transformer blocks\nattention plus feedforward, repeated]
    C --> D[LM head\nscores every vocabulary token]
    D --> E[Decoding strategy\ngreedy or sampled]
    E --> F[One new token]
    F -->|appended to prompt| A
```

![A Transformer block: self-attention followed by a feedforward network](../Hands-On%20Large%20Language%20Models/Images/Fig3-12-transformer-block.png)
*Figure 3-12 (original figure from the book): a Transformer block's two parts, stacked N times.*

![Queries, keys, and values matrices drive the attention calculation](../Hands-On%20Large%20Language%20Models/Images/Fig3-19-query-key-value-matrices.png)
*Figure 3-19 (original figure from the book): the query, key, and value matrices, produced by projecting the layer's inputs.*

```mermaid
flowchart TD
    A[Input vectors\ncurrent plus earlier positions] --> B[Project with learned matrices]
    B --> C[Queries]
    B --> D[Keys]
    B --> E[Values]
    C --> F[Relevance scoring\nquery dot keys, then softmax]
    D --> F
    F --> G[Combine information\nscores times values, summed]
    E --> G
    G --> H[Output vector for the current position]
```

![Grouped-query attention shares keys and values across groups of heads](../Hands-On%20Large%20Language%20Models/Images/Fig3-28-grouped-query-attention.png)
*Figure 3-28 (original figure from the book): a middle ground between full multi-head attention and multi-query attention.*

![A modern Transformer block, with pre-normalization, RMSNorm, and rotary embeddings](../Hands-On%20Large%20Language%20Models/Images/Fig3-30-modern-transformer-block.png)
*Figure 3-30 (original figure from the book): a 2024-era Transformer block, as used in Llama 3.*

## Worked example: built directly in your vault
A runnable copy of the chapter's forward-pass and kv-cache timing example sits at [Examples/ch3_forward_pass_and_cache.py](../Hands-On%20Large%20Language%20Models/Examples/ch3_forward_pass_and_cache.py). It runs the model body and LM head directly on "The capital of France is" to confirm the predicted next token, then times text generation with the keys-and-values cache turned on and off, matching the book's own comparison. Needs a CUDA GPU with at least 8GB of VRAM.

## Real-world implementation guide
1. Run [ch3_forward_pass_and_cache.py](../Hands-On%20Large%20Language%20Models/Examples/ch3_forward_pass_and_cache.py) and confirm the model predicts "Paris" for "The capital of France is."
2. Compare the timed generation with `use_cache=True` against `use_cache=False` on your own hardware, and confirm the gap the book reports on its own Colab T4.
3. Print the loaded model object directly (`print(model)`) and find the attention layer and feedforward (`mlp`) layer inside one Transformer block, matching the structure this chapter walks through.
4. Set the pipeline's `do_sample` to `True` with different `temperature` values and compare the outputs to the greedy (`do_sample=False`) output from Chapter 1, to feel the difference between greedy and sampled decoding directly.
5. Before moving to Chapter 4, state out loud, without looking back at this note, why generation is slow without a keys-and-values cache, in terms of what gets recomputed on every new token.

- [ ] Ran the forward-pass and kv-cache timing example
- [ ] Found the attention and feedforward layers inside the printed model structure
- [ ] Compared greedy versus sampled decoding on the same prompt

## What the source does not tell you: community perspective (2026)
- **Grouped-query attention has become close to universal, and new attention variants have already overtaken it in some frontier models.** The chapter presents grouped-query attention as a recent improvement used by Llama 2. By 2026, GQA has become the default across essentially every flagship open-weight model family, including Llama, Qwen, Mistral, and DeepSeek. Beyond GQA, DeepSeek's Multi-head Latent Attention (MLA) compresses keys and values into a much smaller latent representation before caching, cutting kv-cache size by over 90% compared to standard multi-head attention, and hybrid linear-attention designs (Qwen3-Next, Kimi Linear) now mix in non-attention layers at ratios like 3-to-1 against full attention. (See [Grouped-Query Attention overview](https://zeroentropy.dev/concepts/grouped-query-attention/) and [attention optimization in 2026](https://samanvya.dev/blog/attention-optimization-flashattention-and-beyond).)
- **Flash Attention has moved well past the version current when the book was written.** The chapter references the original FlashAttention and FlashAttention-2 papers. By 2026, FlashAttention-3 targets Hopper-generation GPUs specifically. A newer FlashAttention-4, built in a different programming framework, CuTe-DSL, compiles 20 to 30 times faster and uses more of the newest hardware's capacity. Specialized kernels now even split by inference phase, with FlashAttention-3 tuned for prefill and other kernels like FlashInfer tuned for the decode step. (See [the evolution of FlashAttention](https://iclr-blogposts.github.io/2026/blog/2026/the-evolution-of-flashattention/).)

## Deeper commentary: how this applies to your setup specifically
You indicated general LLM and NLP learning rather than a specific project. The habit worth building from this chapter: when you read about a new "faster" or "more efficient" attention variant in the future, ask specifically which cost it is trading, memory, quality, or raw compute, since every technique in this chapter's "Recent Improvements" section makes one of these three trade-offs rather than escaping the underlying quadratic cost entirely.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State the three major components of a Transformer LLM, and what each one does, from memory.
- [ ] Explain the two steps inside attention: relevance scoring, then combining information.
- [ ] Explain why caching keys and values speeds up generation, in terms of what work it avoids repeating.
- [ ] Set up a working environment that runs [Examples/ch3_forward_pass_and_cache.py](../Hands-On%20Large%20Language%20Models/Examples/ch3_forward_pass_and_cache.py).

## Questions / things to decide for your own vault
- When you reach Chapter 6's coverage of temperature and sampling parameters, come back and connect it to this chapter's greedy-versus-sampled decoding explanation.

## Practice
- Exercises: [[Chapter 3 - Exercises]], Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]], Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]], Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch3`. See [[Hands-On Large Language Models - Flashcards]]

## Video
Jay Alammar's "The Illustrated Transformer" is the chapter's own referenced companion for the full queries-keys-values attention walkthrough. See [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/).

## Sources (external, beyond the original material)
- [Grouped-Query Attention: shrinking the KV cache](https://zeroentropy.dev/concepts/grouped-query-attention/)
- [Attention optimization in 2026: FlashAttention, MLA, sparse and linear attention](https://samanvya.dev/blog/attention-optimization-flashattention-and-beyond)
- [The Evolution of FlashAttention (ICLR Blogposts 2026)](https://iclr-blogposts.github.io/2026/blog/2026/the-evolution-of-flashattention/)
- [Jay Alammar: The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)

## Footnotes
Full chapter reference list, using the book's own numbering, selected key citations:
- Vaswani et al. (2017), "Attention is all you need"
- "Generating long sequences with sparse transformers" (sparse attention)
- "Longformer: The long-document transformer" (sliding window attention)
- "GQA: Training generalized multi-query transformer models from multi-head pretrained models"
- "Fast transformer decoding: One write-head is all you need" (multi-query attention)
- "FlashAttention: Fast and memory-efficient exact attention with IO-awareness"
- "FlashAttention-2: Faster attention with better parallelism and work partitioning"
- "On layer normalization in the Transformer architecture"
- "Root mean square layer normalization" (RMSNorm)
- "GLU Variants Improve Transformer" (SwiGLU)
- "RoFormer: An improved Transformer with rotary position embedding" (RoPE)

## Claude's pick: what matters most
- The autoregressive loop, generate one token, append it, repeat, is the single idea every later chapter's code examples assume you already understand.
- The two-part Transformer block (feedforward for memorized knowledge, attention for context) is a genuinely useful mental model, with the caveat flagged in First-principles breakdown that real trained models blur this division more than the clean story suggests.
- Every efficiency technique in "Recent Improvements" trades one cost for another. None of them escapes the quadratic attention cost first flagged in Chapter 1.

## Related
- Previous: [[Chapter 2 - Tokens and Embeddings]]
- Next: [[Chapter 4 - Text Classification]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
