---
title: "Chapter 9: Multimodal Large Language Models"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 9
tags: [book-notes, llm, multimodal, vision, clip, blip2]
status: done
---

# Chapter 9: Multimodal Large Language Models

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 9: "Multimodal Large Language Models." Source: user's uploaded PDF, pages 359 to 395.

> [!summary] One-line takeaway
> Models become multimodal by converting a new data type, for example images, into the same kind of numerical tokens a Transformer already handles, either by training a shared embedding space across modalities (CLIP) or by bridging a frozen vision model to a frozen language model with a small trainable connector (BLIP-2).

## Why this matters
This chapter extends the Transformer and embedding ideas from Chapters 1 through 3 into a second data type, images. Chapter 10 moves on to training and fine-tuning embedding models, the same embedding machinery this chapter applies to vision.

## Direct quotes from the source
> [!quote] On what multimodal means
> "A model that is able to handle text and images (each of which is called a modality) is said to be multimodal."

> [!quote] On the Vision Transformer paper's name
> "The paper is called 'An Image is Worth 16x16 Words.'"

> [!quote] On why BLIP-2 bridges rather than retrains
> "Instead of building the architecture from scratch, BLIP-2 bridges the vision-language gap by building a bridge, named the Querying Transformer (Q-Former), that connects a pretrained image encoder and a pretrained LLM."

> [!quote] On a caution with image preprocessing
> "This also means that all the original different shapes of the image will be processed into squares. So be careful inputting very wide or tall images as they might get distorted."

## The chapter in full (so you never need to go back to the source)

### Transformers for vision: the Vision Transformer (ViT)
Text Transformers tokenize text, then feed token embeddings to an encoder. Images have no natural word-like units, so the Vision Transformer (ViT) invents one: it cuts an image into a grid of fixed-size patches, for example 16 by 16 patches in the original paper, and treats each patch as one "token." Since image patches rarely repeat exactly the way vocabulary words do, ViT cannot assign patches a fixed ID the way a text tokenizer assigns token IDs. Instead, each patch gets linearly projected into a numerical embedding. From that point forward, the Transformer encoder processes these patch embeddings the same way it processes text token embeddings, with no architectural difference. This shared treatment is what makes ViT so easy to plug into language-model pipelines: once an image becomes a sequence of patch embeddings, every downstream component that expects token embeddings already works.

### Multimodal embedding models: CLIP
A text-only embedding model places similar texts near each other in vector space. A multimodal embedding model extends this so that images and texts share one vector space, which means an image embedding and a text embedding become directly comparable. This single property unlocks several tasks: zero-shot classification (compare an image's embedding against the embeddings of candidate class descriptions), clustering (group images and keywords together by shared meaning), cross-modal search (find images from a text query or vice versa), and conditioning generation models such as stable diffusion.

**Contrastive Language-Image Pre-training (CLIP)** is the best known multimodal embedding model. Training needs a large dataset of image and caption pairs. CLIP uses one encoder for text and one encoder for images, embeds both halves of each pair, then compares the two embeddings with cosine similarity, the same similarity measure Chapter 4 uses for text embeddings. Before training, a matched image and caption sit at a roughly arbitrary distance in the embedding space. Training pushes the embeddings of a true, matched image-caption pair closer together, and pushes the embeddings of a mismatched pair farther apart. This training method, pulling positive pairs together and pushing negative pairs apart, is called **contrastive learning**, which Chapter 10 covers in depth when building a custom embedding model.

**OpenCLIP walkthrough.** The book loads the `openai/clip-vit-base-patch32` checkpoint through Hugging Face: a `CLIPTokenizerFast` for text, a `CLIPProcessor` for images, and a `CLIPModel` to produce embeddings. Tokenizing the caption "a puppy playing in the snow" produces 8 tokens, including explicit start and end markers, and notably has no `[CLS]` token the way BERT's text tokenizer does, since in CLIP the role of a pooled representation belongs to the image embedding instead. The text embedding comes out as a 512-value vector. The image, originally 512 by 512 pixels, gets resized down to CLIP's expected 224 by 224 before producing an image embedding, also 512 values, the same size as the text embedding, which is exactly what makes the two comparable. Normalizing both embeddings and taking their dot product gives a similarity score, 0.33 for the puppy image against its true caption. On its own, that number means little, but comparing it against the similarity scores for mismatched image-caption pairs shows 0.33 sits clearly higher, confirming the model correctly associates the image with its real caption over the wrong ones.

### Making text generation models multimodal: BLIP-2
Text-only generative models like Llama 2 or ChatGPT are confined to the modality they trained on. Training a multimodal generative model entirely from scratch would need billions of images, texts, and image-text pairs, a cost the chapter calls not easily feasible. **BLIP-2** avoids this by reusing two already-trained models, a frozen vision encoder and a frozen LLM, and training only a small connector between them, the **Querying Transformer (Q-Former)**.

The Q-Former mirrors both sides it connects: an Image Transformer module that reads from the frozen ViT, and a Text Transformer module that feeds the frozen LLM, with the two modules sharing attention layers. Training happens in two stages.

**Stage 1: representation learning.** Using image-caption pairs, the frozen ViT produces vision embeddings, which feed the Q-Former's Image Transformer, while the matching captions feed the Q-Former's Text Transformer. Three joint training objectives shape this stage: image-text contrastive learning (pull a true image-caption pair's embeddings together, the same idea CLIP uses), image-text matching (a classification task, does this image-text pair genuinely belong together or not), and image-grounded text generation (generate text directly from the extracted image information). Together, these three objectives teach the Q-Former to produce visual representations that already carry linguistic structure.

**Stage 2: generative learning.** The learnable embeddings from Stage 1 now live in a space close to the LLM's own embedding space. A fully connected linear layer reshapes them to match exactly what the frozen LLM expects, and the result acts as a **soft visual prompt**, extra context prepended to the LLM's input, conditioning its generation on the image without ever updating the LLM's own weights. The chapter notes that later visual LLMs, for example LLaVA and Idefics 2, use different specific architectures but share this same underlying bridge pattern: connect a pretrained vision encoder to a pretrained LLM through a trainable projection step.

### Using BLIP-2: preprocessing, captioning, and chat
Loading BLIP-2 needs a processor (comparable to a tokenizer, but for both images and text) and the `Blip2ForConditionalGeneration` model, here the `Salesforce/blip2-opt-2.7b` checkpoint. The processor resizes any input image to 224 by 224, regardless of its original shape, which the book explicitly warns can distort very wide or very tall images into unwanted squares. The underlying text tokenizer is a `GPT2TokenizerFast`, and the book notes its distinctive `Ġ` marker, which stands in for a literal space character, shifted into a printable code point.

**Use case 1: image captioning.** With only an image as input, the model generates a caption directly, for example "an orange supercar driving on the road at sunset" for a supercar image. The chapter adds a more playful test: feeding the model a Rorschach inkblot image, which BLIP-2 captions as "a black and white ink drawing of a bat," a plausible, literal description with no notion of the test's psychological intent.

**Use case 2: multimodal chat-based prompting.** Giving the model both an image and a question, for example "Question: Write down what you see in this picture. Answer:", produces visual question answering rather than plain captioning. The book extends this into a multi-turn chat by concatenating prior question-and-answer turns into the prompt before each new question, letting BLIP-2 answer a specific follow-up ("What would it cost me to drive that car?" to "$1,000,000") using the same image context carried across turns. The book finishes by wiring this into an interactive `ipywidgets` chat box inside a notebook.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter section |
|---|---|---|
| Multimodal model | A model that processes more than one data type, for example text and images | Opening overview |
| Vision Transformer (ViT) | Splits an image into patches, embeds each patch, and feeds them to a Transformer encoder like text tokens | Transformers for Vision |
| Patch embedding | A linear projection of one image patch into a numerical vector, ViT's analogue of a token embedding | Transformers for Vision |
| CLIP | A model that embeds images and text into the same vector space using contrastive learning | CLIP: Connecting Text and Images |
| Contrastive learning | Training that pulls matched pairs' embeddings together and pushes mismatched pairs' embeddings apart | How CLIP Generates Multimodal Embeddings |
| OpenCLIP | The open source implementation of CLIP used in the chapter's code example | OpenCLIP |
| BLIP-2 | A method that bridges a frozen vision encoder and a frozen LLM with a small trainable connector | BLIP-2: Bridging the Modality Gap |
| Querying Transformer (Q-Former) | BLIP-2's trainable bridge module between the frozen ViT and the frozen LLM | BLIP-2: Bridging the Modality Gap |
| Soft visual prompt | The Q-Former's projected image embeddings, fed to the LLM as extra context instead of text | BLIP-2: Bridging the Modality Gap |
| Visual question answering | Giving a model an image plus a question about that image, answered in one step | Use Case 2 |

## Explain it in plain words (the Feynman test)
Imagine explaining a photograph to a friend over the phone, who can hear words only, not see the picture. You need to turn the picture into a description first. ViT does something similar for a Transformer: it chops the picture into small square patches, like cutting a photograph into puzzle pieces, and turns each piece into a short numerical description. Once every piece has its own short description, the Transformer can process those descriptions exactly the way it already processes words in a sentence.

**CLIP** is like a matchmaking service for pictures and captions. It looks at millions of photo-and-caption pairs and learns to place a photo and its true caption right next to each other on a giant map, while keeping a photo and a wrong, unrelated caption far apart on that same map. Once it learns this, you can hand it a new photo and ask, "which caption on the map sits closest to you," and it tells you.

**BLIP-2** is like hiring a translator between two experts who speak different languages: one expert is very good at looking at pictures (the frozen vision model), and one expert is very good at writing (the frozen language model). Instead of retraining either expert from scratch, BLIP-2 trains only the translator standing between them, the Q-Former, to turn "what the picture expert sees" into a form the writing expert can read and continue from.

## First-principles breakdown
The chapter's central claim: bridging two already-trained, frozen models with a small trainable connector gives a cheap, practical way to reach multimodal generation, instead of training a multimodal model from scratch.

**Ground truths this depends on.** First, a Transformer encoder, once given input as a sequence of numerical vectors, has no built-in way to tell whether those vectors came from text tokens or image patches. The architecture only ever sees vectors. This is exactly why ViT's patch-embedding trick works at all: reshaping an image into "tokens" lets it enter an unmodified text-Transformer pipeline. Second, training a large model from scratch costs roughly in proportion to its parameter count and the size of its training data, a cost this book raised directly in Chapter 1's "GPU-poor" framing. Reusing two already-trained, frozen models and training only a small connector between them needs vastly less compute than training a full multimodal model end to end, since gradients only ever need to flow through the small connector, never through the large frozen encoders. Third, for a bridge this size to work at all, the frozen vision encoder's representations must already carry enough usable structure that a lightweight connector can realistically map them into the frozen LLM's expected input space. If the vision encoder's representations were unstructured noise, no connector, however trained, could rescue them.

**What is backed by evidence versus asserted as fact.** That BLIP-2's two-stage training actually produces working captioning and visual question answering is demonstrated directly in the chapter's own code examples, not merely claimed. The implicit, stronger claim, that this bridging strategy is the best possible way to reach multimodality, is not something the chapter argues for directly. It presents BLIP-2 as one practical, resource-light approach among others (LLaVA, Idefics 2), all sharing the same bridge pattern, not as a uniquely correct design.

**A hidden assumption worth flagging.** Keeping both the vision encoder and the LLM frozen assumes each one's pretrained representations are already good enough on their own, and that only the "translation" between them is missing. This assumption has a visible cost in the chapter's own Rorschach example: BLIP-2 captioned the inkblot literally and accurately as ink on paper, with no access to the kind of visual nuance a model trained end to end on more image types, or allowed to adjust its vision encoder, can capture instead. A frozen component cannot correct for a blind spot in its own training data by learning something new.

**A boundary condition.** The bridge approach assumes the two frozen models' native representations are compatible enough to be reconciled by a small connector. As the book's own preprocessing warning states, a very wide or tall image gets distorted into a square before it ever reaches the vision encoder, meaning real information loss can occur before the Q-Former gets a chance to bridge anything, a limitation of fixed-size patch processing, not of the bridging strategy itself.

## Visual representation

![ViT patch-embedding algorithm](../Hands-On%20Large%20Language%20Models/Images/Fig9-5-vit-patch-embedding-algorithm.png)
*Figure 9-5 (original figure from the book): after patching an image and linearly projecting the patches, the patch embeddings pass to the encoder and get treated as if they were textual tokens.*

```mermaid
flowchart LR
    I[Input image] --> P[Cut into fixed-size patches]
    P --> L[Linearly project each patch]
    L --> E[Patch embeddings]
    E --> T[Transformer encoder\nsame as text tokens]
    T --> O[Output representation\nfor classification or other tasks]
```

![CLIP training, step 1: embed images and text](../Hands-On%20Large%20Language%20Models/Images/Fig9-9-clip-encoder-step1.png)
*Figure 9-9 (original figure from the book): in the first step of training CLIP, an image encoder and a text encoder embed images and their captions.*

```mermaid
flowchart TB
    subgraph Training["CLIP contrastive training"]
        IE[Image encoder] --> IEmb[Image embedding]
        TE[Text encoder] --> TEmb[Text embedding]
        IEmb --> Sim{Cosine similarity}
        TEmb --> Sim
        Sim -->|matched pair| Pull[Pull embeddings closer]
        Sim -->|mismatched pair| Push[Push embeddings apart]
    end
```

![The Q-Former bridge](../Hands-On%20Large%20Language%20Models/Images/Fig9-16-qformer-bridge.png)
*Figure 9-16 (original figure from the book): the Querying Transformer is the bridge between vision (ViT) and text (LLM), and the only trainable component of the pipeline.*

![The full BLIP-2 procedure](../Hands-On%20Large%20Language%20Models/Images/Fig9-20-full-blip2-procedure.png)
*Figure 9-20 (original figure from the book): the full BLIP-2 procedure, from frozen vision encoder through the Q-Former to the frozen LLM.*

```mermaid
flowchart LR
    Img[Image] --> ViT[Frozen Vision Transformer]
    ViT --> QF[Q-Former\nonly trainable part]
    Cap[Caption, stage 1 only] --> QF
    QF --> Proj[Linear projection layer]
    Proj --> SVP[Soft visual prompt]
    SVP --> LLM[Frozen LLM]
    Q[Question, stage 2] --> LLM
    LLM --> A[Generated answer or caption]
```

## Worked example: built directly in your vault
The vault now holds a runnable copy of the chapter's CLIP similarity example, at [Examples/ch9_clip_similarity.py](../Hands-On%20Large%20Language%20Models/Examples/ch9_clip_similarity.py). It loads the same `openai/clip-vit-base-patch32` checkpoint, downloads the book's own puppy-in-the-snow example image, embeds the image and its caption, normalizes both embeddings, and prints their cosine similarity score, with a basic assertion that the score falls in CLIP's valid range.

## Real-world implementation guide
1. Install `transformers`, `torch`, and `pillow`. Run [ch9_clip_similarity.py](../Hands-On%20Large%20Language%20Models/Examples/ch9_clip_similarity.py) to confirm your environment can load CLIP and produce a similarity score for an image-caption pair.
2. Swap in three of your own images and three candidate captions, one correct per image and two wrong. Confirm that each image's similarity score is highest against its own correct caption.
3. Try CLIP for zero-shot classification: embed a handful of class-name descriptions (for example "a photo of a cat," "a photo of a dog") alongside one real image, and confirm the closest-matching description is correct.
4. If you want image captioning rather than classification, load a small BLIP-2 checkpoint locally and reproduce the chapter's captioning and visual-question-answering examples on your own images.
5. Before trusting a model's caption or answer on an unusual image, for example a diagram, a screenshot, or an image far outside typical photography, test it directly. The chapter's own Rorschach example shows a model can still answer fluently and literally on content its training data never specifically prepared it for.

- [ ] Ran the chapter's CLIP similarity example locally
- [ ] Confirmed CLIP correctly matches an image to its true caption over two wrong captions
- [ ] Tried CLIP as a zero-shot classifier on at least one image

## What the source does not tell you: community perspective (2026)
- **The bridge-based pattern this chapter teaches, CLIP plus BLIP-2's Q-Former, has mostly given way to native multimodal pretraining.** By 2026, the field moved from "bolted-on" vision, a separate frozen encoder stitched to a frozen LLM, toward models that pretrain one shared trunk across text, images, documents, audio, and video from the start, Gemini, Claude, GPT, Grok, Qwen, Kimi, MiniMax, and Gemma among them. Vision encoders themselves moved past CLIP to SigLIP 2, with better multilingual support and localization. A further 2026 shift drops the separate vision encoder entirely: newer "encoder-free" designs, for example Gemma 4, feed visual tokens directly into the same Transformer that processes text, with no separate encoder or projection layer at all. Industry commentary now describes BLIP-2's own Q-Former specifically as "in retreat," since its cost savings rarely justify the quality it gives up on harder image tasks compared to simpler two-layer MLP projectors. This chapter's bridge architecture is a real, still-useful technique for a resource-constrained setup, but it is no longer how frontier multimodal models are actually built. (See [FutureAGI, "How Multimodal LLMs Work in 2026"](https://futureagi.com/blog/exploring-how-multimodal-large-language-models-work/) and [arXiv, "Frontier Vision-Language Models: Architectural Evolution, Benchmarks, Applications, and Challenges"](https://arxiv.org/html/2501.02189v7).)
- **State-space models are reaching into the vision side too.** Beyond the Mamba and RWKV language-model story covered in Chapter 1's community perspective, 2026 commentary describes state-space models replacing Transformers specifically inside vision encoders and connector modules, aiming for linear-time scaling as image and video token streams get longer. This directly extends the quadratic-attention-cost trade-off flagged in Chapter 1 into the vision domain this chapter introduces. (See [FutureAGI, "How Multimodal LLMs Work in 2026"](https://futureagi.com/blog/exploring-how-multimodal-large-language-models-work/).)

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The one idea from this chapter worth carrying forward: the core trick, turning a new data type into embeddings a Transformer already understands, is the same trick Chapter 1 used for text tokens. Multimodality is this one idea applied again, not a separate architecture.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State from memory how ViT turns an image into Transformer-ready input, patches, then linear projection, then treated as tokens.
- [ ] Explain why CLIP's image and text embeddings need to be the same size, and what that size match actually enables.
- [ ] Explain BLIP-2's two training stages well enough to say, without notes, what each stage actually optimizes for.
- [ ] Set up a working CLIP similarity check. Done, see [Examples/ch9_clip_similarity.py](../Hands-On%20Large%20Language%20Models/Examples/ch9_clip_similarity.py).

## Questions / things to decide for your own vault
- If you later build a multimodal search feature over your own images or diagrams, decide whether a frozen CLIP-style model is good enough, or whether your images are specialized enough (diagrams, screenshots, handwriting) to need a fine-tuned or domain-specific vision encoder.

## Practice
- Exercises: [[Chapter 9 - Exercises]], Answers: [[Chapter 9 - Exercises - Answers]]
- Quiz: [[Chapter 9 - Quiz]], Answers: [[Chapter 9 - Quiz - Answers]]
- First-principles assignments: [[Chapter 9 - First-Principles Assignments]], Answers: [[Chapter 9 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck fragment, tagged `#flashcards/hands-on-llm/ch9`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [FutureAGI: How Multimodal LLMs Work in 2026, Vision Encoders, Fusion, and Decoders](https://futureagi.com/blog/exploring-how-multimodal-large-language-models-work/)
- [arXiv: Frontier Vision-Language Models, Architectural Evolution, Benchmarks, Applications, and Challenges](https://arxiv.org/html/2501.02189v7)

## Footnotes
Full chapter reference list, using the book's own numbering:
- Jason Wei et al. (2022), "Emergent abilities of large language models," arXiv:2206.07682
- Alexey Dosovitskiy et al. (2020), "An image is worth 16x16 words: Transformers for image recognition at scale," arXiv:2010.11929
- Alec Radford et al. (2021), "Learning transferable visual models from natural language supervision," International Conference on Machine Learning, PMLR
- Robin Rombach et al. (2022), "High-resolution image synthesis with latent diffusion models," Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition
- Junnan Li et al. (2023), "BLIP-2: Bootstrapping language-image pretraining with frozen image encoders and large language models," International Conference on Machine Learning, PMLR
- Haotian Liu et al. (2024), "Visual instruction tuning," NeurIPS 36
- Hugo Laurençon et al. (2024), "What matters when building vision-language models?", arXiv:2405.02246
- Roy Schafer (1954), *Psychoanalytic Interpretation in Rorschach Testing: Theory and Application*

## Claude's pick: what matters most
- The single idea worth remembering past every detail in this chapter: any data type becomes usable by a Transformer the moment you can turn it into a sequence of numerical vectors. Patches for images, tokens for text, same underlying machine.
- CLIP's shared embedding space is quietly one of the most reused ideas in the whole book's later chapters, anywhere cross-modal search or retrieval comes up again.
- BLIP-2's frozen-plus-bridge pattern is a genuinely good default for anyone without large-scale training budget, even though, per the community perspective above, it is no longer how the largest frontier models get built.

## Related
- Previous: [[Chapter 8 - Semantic Search and Retrieval-Augmented Generation]]
- Next: [[Chapter 10 - Creating Text Embedding Models]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
