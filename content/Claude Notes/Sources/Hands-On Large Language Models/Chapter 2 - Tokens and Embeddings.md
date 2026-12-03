---
title: "Chapter 2: Tokens and Embeddings"
book: "[[Hands-On Large Language Models - MOC]]"
chapter: 2
tags: [book-notes, llm, nlp, tokenization, embeddings, word2vec]
status: done
---

# Chapter 2: Tokens and Embeddings

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 2: "Tokens and Embeddings." Source: user's uploaded PDF, pages 66 to 114.

> [!summary] One-line takeaway
> A tokenizer turns raw text into token IDs using one of several methods (word, subword, character, or byte level), and a language model holds one embedding vector per token. Both design choices, the tokenizer and the embedding space, shape almost everything an LLM can do well or poorly.

## Why this matters
Chapter 1 named tokens and embeddings as core ideas. This chapter opens both up in depth. It sets up Chapter 3, which covers how the Transformer turns these token embeddings into generated text.

## Direct quotes from the source
> [!quote] On how models actually work, token by token
> "You may notice that a model does not produce its output response all at once; it actually generates one token at a time."

> [!quote] On why subword tokenization won out
> "This latter challenge is resolved by subword tokenization as it has a token for apolog, and then suffix tokens (e.g., -y, -ize, -etic, -ist) that are common with many other tokens, resulting in a more expressive vocabulary."

> [!quote] On the three design choices behind any tokenizer
> "There are three major factors that dictate how a tokenizer breaks down an input prompt... the tokenization method... tokenizer design choices like vocabulary size and what special tokens to use... the tokenizer needs to be trained on a specific dataset."

> [!quote] On what embeddings are for
> "They are the numeric representation space utilized to capture the meanings and patterns in language."

## The chapter in full (so you never need to go back to the source)

### Tokenizers turn text into token IDs, and back again
A generative LLM takes a prompt and gives a response, but it never sees raw text. A tokenizer breaks the prompt into pieces first. The book loads Phi-3-mini and its tokenizer, the same way as Chapter 1, then tokenizes the prompt "Write an email apologizing to Sarah for the tragic gardening mishap." The tokenizer returns `input_ids`, a list of integers, one per token. Each integer is a lookup key into the tokenizer's vocabulary table.

Decoding the IDs one at a time shows the pattern: some tokens are full words ("Write," "an," "email"), and some are word pieces ("apolog," "izing," "trag," "ic"). Punctuation gets its own token. The first token, ID 1, is a special `<s>` token that marks the start of the text. A partial token carries a hidden marker showing it connects to the token before it. A token without that marker is assumed to have a space in front of it. The tokenizer does the same job in reverse on the model's output: it turns generated token IDs back into readable text, one piece at a time.

### Three factors decide how a tokenizer breaks down text
First, the model's creator picks a tokenization method at design time. Byte pair encoding (BPE), used by GPT models, and WordPiece, used by BERT, are the two most common. Both aim to build an efficient token set for a text dataset, through different algorithms. Second, the creator sets tokenizer parameters: vocabulary size and which special tokens to include. Third, the tokenizer trains on a specific dataset. Two tokenizers built with the same method and parameters still end up different if trained on different data, for example English text versus source code versus multilingual text.

### Four token granularities: word, subword, character, byte
**Word tokens** split text on whitespace into whole words. Older methods like word2vec used this. It struggles with new words that appear after training and wastes vocabulary space on near-duplicate words like "apology," "apologize," "apologetic," and "apologist."

**Subword tokens**, the most common scheme today, keep full words when common and break rare words into word pieces. "Apolog" plus reusable suffixes like "-y," "-ize," "-etic," and "-ist" cover many words with far fewer vocabulary entries, and this scheme can represent a brand-new word by breaking it into familiar pieces.

**Character tokens** fall back on individual letters. This handles new words well, since every word reduces to letters the vocabulary already has, but it makes the model's job harder: it must learn to spell "play" as "p-l-a-y" instead of using one token. Character tokens also waste context length. A 1,024-token context holds roughly three times less text in characters than in subwords, since subword tokens average about three characters each.

**Byte tokens** break text into the raw bytes used to represent unicode characters. Papers like CANINE and ByT5 explore this "tokenization-free" approach, especially useful for multilingual text. Some subword tokenizers, including GPT-2's and RoBERTa's, keep bytes in their vocabulary only as a fallback for characters they cannot otherwise represent. That does not make them full byte-level tokenizers, since they use bytes for only a small subset of cases.

### A guided tour of real trained tokenizers
The book runs the same test string, containing capitalization, non-English characters, an emoji, Python code, whitespace, and numbers, through seven real tokenizers, oldest to newest.

- **BERT base (uncased, 2018)**: WordPiece, vocabulary of 30,522. Lowercases everything, drops newlines, replaces the emoji and Chinese characters with `[UNK]`. Splits "capitalization" into "capital" plus "##ization," where `##` marks a token glued to the one before it. Wraps every input in `[CLS]` (used for classification) and `[SEP]` (used to separate two input texts, for example in Chapter 8's reranking).
- **BERT base (cased, 2018)**: Same method, vocabulary of 28,996, keeps uppercase letters. "CAPITALIZATION" costs 8 tokens here versus 2 in the uncased version.
- **GPT-2 (2019)**: BPE, vocabulary of 50,257. Keeps newlines, represents "CAPITALIZATION" in 4 tokens, and needs 2 or 3 tokens to represent the emoji and 4-space indentation. The note on this: a model that needs several tokens for one run of whitespace has a harder time tracking code indentation, which hurts performance on code tasks.
- **Flan-T5 (2022)**: SentencePiece (supports BPE and a unigram language model), vocabulary of 32,100. Drops newline and whitespace tokens entirely. It replaces the emoji and Chinese characters with `<unk>`, so it is fully blind to both.
- **GPT-4 (2023)**: BPE, vocabulary a little over 100,000. Represents 4 spaces as a single token (it has a dedicated token for runs of up to 83 whitespace characters), gives Python's `elif` its own token, and needs fewer tokens overall for common words. Also adds fill-in-the-middle tokens that let the model generate text using context from both before and after a gap.
- **StarCoder2 (2024)**: BPE, vocabulary of 49,152, built for code generation. Encodes whitespace runs as single tokens, like GPT-4, but gives each individual digit its own token (so 600 becomes three tokens: 6, 0, 0), aiming for a more consistent number representation than GPT-2's, which tokenizes 870 as one token but 871 as two.
- **Galactica**: BPE, vocabulary of 50,000, built for scientific text. Adds special tokens for citations (`[START_REF]`, `[END_REF]`) and for chain-of-thought reasoning (`<work>`), and is the only tokenizer in the tour that assigns one token to a run of two tabs.
- **Phi-3 (reusing Llama 2's tokenizer)**: BPE, vocabulary of 32,000. Adds chat-specific tokens (`<|user|>`, `<|assistant|>`, `<|system|>`) that mark conversation turns and speaker roles, a response to the 2023 rise of chat-style LLMs.

### Tokenizer parameters an LLM designer chooses
Beyond the method, a designer sets the vocabulary size (30K and 50K are common, though 100K and up now appears too), which special tokens to include (beginning-of-text, end-of-text, padding, unknown, `[CLS]`, masking, or domain-specific tokens like Galactica's), and how to handle capitalization (lowercasing everything saves vocabulary space but destroys a real signal: capitalization often carries meaning, for example in names). Code-focused tokenizers benefit from representing indentation runs as single tokens, since this gives the model an easier job tracking indentation level.

### Token embeddings: one vector per vocabulary entry
Once a tokenizer trains, its language model holds one embedding vector for every token in that tokenizer's vocabulary. This is why a pretrained model and its tokenizer stay paired: swapping tokenizers after training breaks the model, since the embedding table no longer lines up with the new token IDs. Before training starts, this embedding matrix holds random values, like the rest of the model's weights. Training assigns it values that make the model's later behavior useful.

### Contextualized embeddings: the model improves on the raw lookup
A plain token embedding is static: the same vector every time that token appears, with no sense of surrounding context. Language models go further and produce **contextualized word embeddings**, where the same word gets a different vector depending on its context. The book demonstrates this with DeBERTa v3 (a small, efficient model for this purpose): tokenizing "Hello world" produces 4 tokens (`[CLS]`, "Hello," "world," `[SEP]`), and running the model produces one 384-value vector per token, each one shaped by the whole input, not just the single word. These contextualized vectors power named-entity recognition, extractive summarization, and, in a cross-modal form, the token sequences that back image-generation systems like DALL-E, Midjourney, and Stable Diffusion.

### Text embeddings: one vector for a whole sentence or document
Some tasks need a single vector for an entire sentence, paragraph, or document, not one vector per token. A common approach averages all the token embeddings a model produces for a document. Dedicated text-embedding models, trained specifically for this goal, tend to perform better than simple averaging. The book uses `sentence-transformers` to load `all-mpnet-base-v2` and embeds "Best movie ever!" into one 768-value vector, a single point in a space the model later chapters put to work in classification, semantic search, and retrieval-augmented generation.

### word2vec, revisited with its actual mechanism
Chapter 1 introduced word2vec at a high level. This chapter walks through how it actually trains. Word2vec treats embedding creation as a classification problem: given two words, predict whether they tend to appear near each other in real text. A sliding window moves across a sentence (for example, a window size of 2 looks at the 2 neighbors on either side of a center word) and generates one training example per neighbor pair. If the dataset held only true neighbor pairs, a model can cheat by always predicting "yes." So word2vec adds **negative examples**: random word pairs labeled as non-neighbors. This combination, called **skip-gram** (the method for picking real neighbor pairs) plus **negative sampling** (the method for generating fake ones), trains a model that takes two word vectors and predicts whether they are neighbors. Each vocabulary token starts with a random vector, and training updates these vectors based on whether each prediction was right or wrong, so that words appearing in similar contexts end up with similar final vectors. This same idea, a model trained to judge whether two things belong together, reappears directly in Chapter 10's contrastive training for sentence embeddings, and in a cross-modal form in Chapter 9's image-caption matching for multimodal models.

### Embeddings outside text: recommending songs
Embeddings work on any sequence of discrete items, not only words. The book builds a song-recommendation system by treating each song like a word and each human-made playlist like a sentence, training word2vec on a real dataset of playlists from US radio stations. Querying the trained model for songs similar to Michael Jackson's "Billie Jean" returns other Michael Jackson, Prince, and Madonna tracks. Querying for songs similar to 2Pac's "California Love" returns other rap and hip-hop tracks. Querying for Metallica's "Fade to Black" returns other heavy metal and hard rock tracks. The training step is a few lines of `gensim`'s `Word2Vec` class, called on the list of playlists directly, with no manual labeling involved: the playlists themselves supply the "these items appear together" signal that word2vec needs.

## Core concepts (quick-scan version)

| Concept | One-line definition | First appears |
|---|---|---|
| Tokenizer | Breaks raw text into tokens, and turns token IDs back into text | n/a |
| Token ID | An integer that looks up one entry in a tokenizer's vocabulary table | n/a |
| Byte pair encoding (BPE) | A subword tokenization method, used by GPT-family models | n/a |
| WordPiece | A subword tokenization method, used by BERT | n/a |
| SentencePiece | A tokenizer implementation supporting BPE or a unigram model, used by Flan-T5 | n/a |
| Word tokens | Whole-word tokenization, struggles with new or rare words | n/a |
| Subword tokens | Mix of full words and word pieces, the most common scheme today | n/a |
| Character tokens | One token per letter, handles new words but costs more context | n/a |
| Byte tokens | One token per raw byte, fully tokenization-free in its pure form | n/a |
| Special tokens | Non-text tokens with a role, for example `[CLS]`, `[SEP]`, `<s>`, chat-role tokens | n/a |
| Token embedding | One static vector per vocabulary token, held by the language model | n/a |
| Contextualized embedding | A token's vector, adjusted by the model to reflect its surrounding context | n/a |
| Text embedding | One vector representing a whole sentence or document | n/a |
| word2vec | Trains word embeddings by predicting whether two words are neighbors | 2013 |
| Skip-gram | The word2vec method for generating true neighbor-pair training examples | n/a |
| Negative sampling | The word2vec method for generating fake, non-neighbor training examples | n/a |

## Explain it in plain words (the Feynman test)
A tokenizer works like a word-chopping machine. You feed it a sentence, and it hands back a list of small pieces, sometimes whole words, sometimes word fragments, each piece tagged with a number. The machine learned its own chopping rules by studying a huge pile of text beforehand, so different machines chop the same sentence into different pieces.

Why not just use whole words as the pieces? New words keep showing up (brand names, slang, typos), and a whole-word machine gets stuck on anything it has not seen before. A word-piece machine avoids this. It keeps common chunks like "apolog" and reuses small endings like "-y" and "-ize," so it can still handle a brand-new word by breaking it into familiar pieces, the way you can sound out an unfamiliar word by reading its syllables.

An embedding is the number-list version of a token, the same trick from Chapter 1's trait-list example. A plain embedding gives one fixed number-list to a token no matter where it shows up. A smarter model builds a context-aware number-list instead: it looks at the whole sentence around the token first, then adjusts the number-list to fit, the way the meaning of "bank" shifts depending on the sentence it sits in.

word2vec trains these number-lists with a simple game: show it two words, and ask whether they tend to sit near each other in real sentences. Play this game millions of times, mixing in real neighbor pairs and made-up non-neighbor pairs, and the number-lists settle into place so that words that keep turning up together end up with similar number-lists. The same game works on songs in a playlist instead of words in a sentence, which is exactly how the chapter builds its song recommender.

## First-principles breakdown
The chapter's central claim: subword tokenization is the best general-purpose compromise among word, character, and byte tokenization. Breaking this down into what must be true for it to hold.

**Ground truths this depends on.** First, a tokenizer with a fixed, finite vocabulary must handle text it never saw during training, since real-world text always contains new words, names, and typos. Second, a Transformer's attention cost grows with the square of the number of tokens in a sequence (established in Chapter 1's first-principles breakdown), so a tokenization scheme that uses fewer tokens per unit of real text directly lowers compute cost for a given amount of content. Third, a vocabulary with many near-duplicate entries (like "apology," "apologize," "apologetic") wastes vocabulary capacity that could instead cover more distinct concepts.

**What is backed by evidence versus asserted as fact.** The book states subword tokenization resolves the new-word problem and the near-duplicate-vocabulary problem, and this follows directly from how BPE and WordPiece build their vocabularies, merging frequent character or word-piece pairs. This is a direct mechanical consequence of the algorithm, not an empirical claim needing separate verification. The claim that subword tokens fit about three times more text than character tokens in a fixed context length rests on one empirical fact stated in the book (subword tokens average about three characters each), which varies by language and dataset, so the "three times" multiplier is a rough average, not a law.

**A hidden assumption worth flagging.** The whole chapter implicitly assumes that a fixed, pre-trained vocabulary is worth the trade-off against a fully dynamic, vocabulary-free scheme. Byte-level tokenization removes the "new word" problem entirely, since every possible unicode character already has a byte-level representation, at the cost of needing more tokens (and therefore more compute, given the quadratic attention cost) to represent the same text. The book treats subword tokenization as the default and byte tokenization as a niche alternative, a reasonable choice for 2024 hardware and model scales, but not a universal law. See the Community perspective section below for how this trade-off looks in 2026.

**A boundary condition.** Code-focused tokenizers (StarCoder2, Galactica) diverge from general-text tokenizers specifically because code has different statistical structure: consistent indentation, individual digits that matter more than whole numbers, and cross-file references. This shows that "the best tokenizer" is not one fixed answer. It depends on the domain the dataset represents, exactly as the chapter's third design factor (the training dataset) predicts.

## Visual representation

![Four ways to tokenize text: word, subword, character, byte](../Hands-On%20Large%20Language%20Models/Images/Fig2-6-tokenization-methods.png)
*Figure 2-6 (original figure from the book): word, subword, character, and byte tokenization, compared on the same input text.*

```mermaid
flowchart TD
    A[Raw text] --> B{Tokenization method}
    B -->|Word| C[Whole words only\nstruggles with new words]
    B -->|Subword, BPE or WordPiece| D[Full words plus word pieces\nthe common default]
    B -->|Character| E[One token per letter\nhandles new words, costs context]
    B -->|Byte| F[One token per raw byte\nfully vocabulary-free]
    D --> G[Token IDs, looked up in a fixed vocabulary table]
```

![A language model holds one embedding vector per token](../Hands-On%20Large%20Language%20Models/Images/Fig2-7-embedding-matrix.png)
*Figure 2-7 (original figure from the book): the embeddings matrix, one row per vocabulary token.*

![The word2vec sliding window generates training examples from neighboring words](../Hands-On%20Large%20Language%20Models/Images/Fig2-11-skipgram-sliding-window.png)
*Figure 2-11 (original figure from the book): a sliding window produces skip-gram training pairs from a sentence.*

![Skip-gram and negative sampling, the two core word2vec ideas](../Hands-On%20Large%20Language%20Models/Images/Fig2-14-skipgram-negative-sampling.png)
*Figure 2-14 (original figure from the book): skip-gram picks real neighbor pairs, negative sampling adds fake non-neighbor pairs.*

```mermaid
flowchart LR
    A["Sentence: 'Thou shalt not make a machine...'"] --> B[Sliding window\npicks a center word and its neighbors]
    B --> C[Positive examples\nreal neighbor pairs]
    B --> D[Negative examples\nrandom, non-neighbor pairs]
    C --> E[Neural network\npredicts neighbor or not]
    D --> E
    E --> F[Updated embedding vectors\nfor every vocabulary token]
```

## Worked example: built directly in your vault
A runnable copy of the chapter's tokenizer walkthrough sits at [Examples/ch2_tokenizer_walkthrough.py](../Hands-On%20Large%20Language%20Models/Examples/ch2_tokenizer_walkthrough.py). It loads Phi-3-mini and its tokenizer, prints the input prompt's token IDs and their decoded pieces one at a time, then generates 20 tokens and prints the full decoded output, matching the book's own code exactly. Needs a CUDA GPU with at least 8GB of VRAM, or the book's companion Colab notebooks.

## Real-world implementation guide
1. Run [ch2_tokenizer_walkthrough.py](../Hands-On%20Large%20Language%20Models/Examples/ch2_tokenizer_walkthrough.py) and read through the printed token list. Confirm you can spot which pieces are whole words and which are word fragments.
2. Load a second tokenizer, for example `bert-base-uncased`, with `AutoTokenizer.from_pretrained`, and tokenize the same sentence. Compare the token count and the specific breakdown against Phi-3-mini's tokenizer.
3. Pick one word you expect to be rare in English text (a brand name, a made-up word) and tokenize it with both tokenizers. Confirm you can see it get broken into smaller pieces rather than failing outright.
4. Load `sentence-transformers/all-mpnet-base-v2` and embed two sentences with similar meaning but different wording. Compute their cosine similarity (`sklearn.metrics.pairwise.cosine_similarity`) and confirm it is high.
5. Before moving to Chapter 3, state out loud, without looking back at this note, why a fixed vocabulary size forces a design trade-off between a word-level tokenizer and a subword-level one.

- [ ] Ran the tokenizer walkthrough and inspected the token-by-token breakdown
- [ ] Compared two different tokenizers on the same sentence
- [ ] Computed cosine similarity between two text embeddings

## What the source does not tell you: community perspective (2026)
- **Byte-level, tokenization-free models remain a research frontier, not yet the production default.** The book frames byte tokens as a promising alternative worth knowing about. By 2026, architectures like BLT (Byte Latent Transformer), H-Net, and ByteFlow use dynamic or hierarchical byte chunking and now match or beat BPE-based Transformers on some benchmarks, with the largest gains showing up on Chinese text, code, and DNA sequences. A 2026 scaling study found that byte-level Transformers can outperform subword Transformers at larger parameter counts when combined with specific training techniques. Despite this, mainstream production models, including Llama 3.2, still rely on BPE-family tokenizers as of late 2026. The honest summary from one 2026 survey: static subword tokenization remains a cheap, mature default, while dynamic byte-level computation remains an active research direction rather than a replacement. (See [a 2026 tokenization survey](https://twist-shan.github.io/posts/2026/07/tokenization/) and [ByteFlow](https://arxiv.org/abs/2603.03583).)
- **The MTEB leaderboard the book implicitly points to (via sentence-transformers) looks very different by 2026.** The top embedding models by late 2026 include Qwen3-Embedding-8B (over 95% zero-shot on the English benchmark, meaning almost none of its training data overlapped the test tasks) and Microsoft's harrier-oss-v1-27b for multilingual tasks. Several widely used hosted models, including Voyage 4, Gemini Embedding 2, and Cohere Embed 5, have no complete current MTEB score at all, so any leaderboard-based comparison silently drops them. The book's own choice, `all-mpnet-base-v2`, remains a reasonable small, fast baseline, but it sits well below the 2026 state of the art on most MTEB tasks. (See [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard).)

## Deeper commentary: how this applies to your setup specifically
You indicated general LLM and NLP learning rather than a specific project. The practical habit worth building from this chapter: before you pick a pretrained model for any task, confirm what tokenizer it uses and what dataset trained that tokenizer. A code-focused tokenizer on a natural-language task, or vice versa, quietly costs you context length and model performance before you write a single line of model code.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State the three factors that decide a tokenizer's behavior: method, parameters, and training dataset.
- [ ] State the trade-off between word, subword, character, and byte tokenization from memory.
- [ ] Explain the difference between a static token embedding and a contextualized one.
- [ ] Set up a working environment that runs [Examples/ch2_tokenizer_walkthrough.py](../Hands-On%20Large%20Language%20Models/Examples/ch2_tokenizer_walkthrough.py).

## Questions / things to decide for your own vault
- When you reach Chapter 10's contrastive training and Chapter 9's multimodal models, come back and confirm you can trace the "predict whether these two things belong together" idea back to this chapter's word2vec explanation.

## Practice
- Exercises: [[Chapter 2 - Exercises]], Answers: [[Chapter 2 - Exercises - Answers]]
- Quiz: [[Chapter 2 - Quiz]], Answers: [[Chapter 2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2 - First-Principles Assignments]], Answers: [[Chapter 2 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch2`. See [[Hands-On Large Language Models - Flashcards]]

## Video
Jay Alammar's "The Illustrated Word2vec" is referenced directly in this chapter as the detailed companion explanation for the word2vec mechanism. See [The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/).

## Sources (external, beyond the original material)
- [A 2026 tokenization survey: from building BPE to tokenizer-free models](https://twist-shan.github.io/posts/2026/07/tokenization/)
- [ByteFlow: Language Modeling through Adaptive Byte Compression without a Tokenizer](https://arxiv.org/abs/2603.03583)
- [MTEB Leaderboard (Hugging Face)](https://huggingface.co/spaces/mteb/leaderboard)
- [Jay Alammar: The Illustrated Word2vec](https://jalammar.github.io/illustrated-word2vec/)

## Footnotes
[^1]: Nils Reimers and Iryna Gurevych (2019), "Sentence-BERT: Sentence embeddings using Siamese BERT-networks," arXiv:1908.10084. This is the paper behind the `sentence-transformers` package used in this chapter's text-embedding example.

## Claude's pick: what matters most
- Subword tokenization is the practical default for a reason: it is the only one of the four schemes that handles new words well without paying the context-length cost of character tokens.
- The pairing between a model and its own tokenizer is not optional. A pretrained model's embedding table only makes sense for the exact token IDs its own tokenizer produces.
- word2vec's "predict if these two things belong together" training game is worth remembering by name (skip-gram plus negative sampling), since the book reuses this exact idea in Chapter 9 (images and captions) and Chapter 10 (sentence embeddings).

## Related
- Previous: [[Chapter 1 - An Introduction to Large Language Models]]
- Next: [[Chapter 3 - Looking Inside Large Language Models]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
