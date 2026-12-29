---
title: "Lecture 3 — RAG Explained: From BM25 to Agentic RAG"
book: "[[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC|CS329Z Engineering AI Agents]]"
chapter: 3
tags: [book-notes, ai-agents, rag, retrieval, course-notes]
status: done
---

# Lecture 3 — RAG Explained: From BM25 to Agentic RAG

> [!cite] Source reference
> *Stanford CS329Z: Engineering AI Agents (Autumn 2026)*, Lecture 3: "RAG Explained: From BM25 to Agentic RAG." Instructor: Diyi Yang, Stanford CS/NLP/HCI/HAI. Video: [Stanford CS329Z Lecture 3 — YouTube](https://www.youtube.com/watch?v=psLc-46GqY0), recorded 30 Sep 2026, published 12 Nov 2026, runtime 1:16:31. Course site: https://cs329z.stanford.edu/. Fetched (transcript extracted) 2026-12-29. This note is built from the lecture's full transcript, not a secondhand summary.

> [!summary] One-line takeaway
> RAG's whole design principle is "don't make the model memorize everything — let it find the relevant fact just in time and show its work," and that one principle survives completely unchanged as you walk from 1990s BM25 keyword matching, through DPR's dense neural retrieval, through tree- and graph-structured indexes, all the way to agentic RAG systems that decide for themselves whether, what, and when to retrieve.

## Why this matters
This is Lecture 3 of 18 — [[Lecture 1 - What Are AI Agents|Lecture 1]] named RAG as the single most widely deployed *workflow* pattern in industry; this lecture is the promised deep dive. It also sits right after [[Lecture 2 - LLMs for Agent Builders, Context Engineering|Lecture 2]]'s context-engineering material: RAG is literally the mechanism that decides *what* goes into an agent's context window before the model ever sees it. The lecture closes the loop from a fixed, hand-built pipeline (classic RAG) to the agentic pattern the rest of the course builds toward — the same retrieve/evaluate/generate loop reappears, now with the agent itself deciding when to call it.

## Direct quotes from the source
> [!quote] On the design principle behind RAG
> "the idea behind the RAG or the design principle behind the RAG is that we do not want the models to memorize everything. Instead, we want them to think about finding the relevant information just in time at the moment where the model need it."

> [!quote] On why retrieval is interpretable
> "it's also very interpretable because the model can point out where the document they fetch the information. And this gave you citations, and it means that human, if we want, we can actually go there and verify the answer."

> [!quote] On RAG's two failure limits
> "BM25... they cannot handle semantic paraphrase-ish scenarios. And then DPR, they will miss very exact match, such as specific code numbers, product IDs, et cetera. The reality is that we want to take the best of both worlds."

> [!quote] On agentic RAG's three decisions
> "What if we could actually make retrieval an action that the agent takes. So there will be three decisions they need to make. Retrieval answer directly. Do I need extra information or not? What query to issue if I need to search additional information? Whether the result is good enough that I should stop."

> [!quote] On RAG's compound-error limitation
> "if you think about a RAG, the design pattern may suffer from compound errors, where the error may cascade along the pipeline. And then if we made a wrong, let's say, retrieval in the first place, there's no way you are going to get a good answer in the end."

## The chapter in full (so you never need to go back to the source)

### 1. Course-project guidance (0:00–5:53)
Yang opens with project logistics (not RAG-specific): pick a topic you're genuinely excited about; think about task, research question, data/API availability, framework choice, and — most emphasized — evaluation. A demo that "only happened to work during the final presentation" scores poorly; projects need rigor (clear success criteria, LLM-as-judge/rubrics/human ratings, multiple data points, baselines, and explicit discussion of *where the agent fails*). Example project seeds Stanford-specific needs: a syllabus-to-calendar agent, a schedule optimizer, a paper-discovery/summarization agent, a campus-event aggregator, a codebase-specialized coding agent. Standing advice: start early, secure your data first, have a well-defined and ideally novel research question ("results should teach us something").

### 2. Why RAG? Grounding answers in evidence (5:53–8:55)
Motivating example: ask an LLM when office hours are least crowded. Without data, it guesses fluently but baselessly ("try Wednesday afternoon"). Given an actual attendance log (Tuesday 4pm: 14 people; Thursday 9am: 3), the same model gives a checkable, evidence-backed answer. The difference isn't fluency — both answers read fine — it's whether there is real evidence behind the claim. This motivates RAG's design principle: don't make the model memorize the world; let it retrieve the relevant fact just in time. Two properties follow directly: **dynamism** (facts change → update the index, not the model weights) and **interpretability/citability** (the model can point to the document it pulled from, so a human can go verify it).

### 3. From retriever-reader QA to RAG (8:55–20:22)
Before RAG proper, open-domain QA used a two-stage **retriever–reader** pipeline: a document retriever narrows millions of Wikipedia articles down to a handful; a document reader extracts the answer from just those candidates. Formally: given documents D₁...D_N (N large, millions) and a question, the retriever returns the top-k passages (k ~10–100), and the reader processes only those k to produce an answer. Classic retrievers used fixed TF-IDF; classic readers were neural reading-comprehension models trained on SQuAD (Stanford Question Answering Dataset) or similar — today a zero-shot LLM can play the reader role directly.

**RAG proper** (the original Lewis et al. architecture) unifies this into one differentiable pipeline: a query x passes through a query encoder q(x); the resulting vector is matched against a document index via Maximum Inner Product Search (MIPS) — a nonparametric step — to get top-k documents; those documents feed a parametric generator p_θ, and the output is marginalized over the retrieved documents. Critically, gradients flow back through the generator into the query encoder end-to-end; only the document index itself stays frozen (it's too large to retrain continuously). Two training-time variants: **RAG-Sequence** (pick one passage, generate the entire answer conditioned on it) and **RAG-Token** (reweight the passage distribution at every output token, so the answer isn't locked to a single passage throughout).

Concretely, the retriever in the original paper is **DPR (Dense Passage Retriever)**: two separate BERT encoders — one for queries, one for passages — whose inner product gives the ranking score. Passage vectors are computed once, offline, and stored in an index; only the query is encoded at query time, which is why DPR's passage side is cheap to query against despite being expensive to build. The generator side (illustrated with BART, an encoder-decoder) simply concatenates the question with retrieved passages as extra context text and decodes the answer token by token — there is no special retrieval architecture inside the generator, which is exactly why RAG transfers trivially to modern LLMs via prompting.

**Results** on Natural Questions, TriviaQA, WebQuestions, and CuratedTREC showed RAG beating plain DPR and earlier systems by a wide margin, and human raters preferred RAG outputs for factuality and specificity most of the time — concrete evidence that grounding, not just fluency, is RAG's actual contribution.

**RAG's evolution** since the original paper: **naive RAG** (query → index → retrieve → generate) has grown an increasing number of optional components. **Advanced RAG** adds pre-retrieval steps (query routing, query rewriting/expansion to make the query easier to match) and post-retrieval steps (combining, reranking, summarizing, or fusing multiple retrieved sets). **Modular RAG** goes further, decomposing the pipeline into reusable modules — search, routing, rewrite, rerank, memory, fusion — that can be composed into patterns like "retrieve-then-read" or "iterative retrieve-then-read."

### 4. Q&A: do frontier models still need RAG? (20:22–23:28)
Three student questions, answered directly: (1) Benchmarking speed/memory/cost alongside accuracy matters — a key reason the document index can be precomputed offline while some encoder types (e.g. those requiring joint attention over query+document) cannot be precomputed at all, which the lecture returns to later when comparing encoder architectures. (2) Do frontier models (ChatGPT-class) already do this internally, or do you still need to build RAG explicitly? Yang: RAG as a *principle* still applies to any model, because some data (e.g. a company's private financial database) is simply not public and can't live in any model's weights — you give the model access to a local database and RAG still applies, regardless of how frontier the model is. For general internet lookups specifically, GPT-4-class models already have built-in web search, so you don't need to hand-build that particular case yourself. (3) Is BERT still the retriever backbone? Yang: BERT is used in this lecture purely as a teaching example; the field has moved on, and modern encoder choices are covered in the next section.

### 5. Indexing: embeddings & chunking strategies (23:28–29:25)
**Indexing** is the process of giving retrievable units (chunks) embeddings that carry enough context to be found. Embedding options span a spectrum: static word embeddings (Word2Vec, GloVe — one vector per word, no context), contextual embeddings (BERT-style — same word gets different vectors depending on context, e.g. "bank" the financial institution vs. "bank" the riverbank), passage-level embeddings (Sentence-BERT, DPR), multi-modal embeddings (CLIP puts text and images into a shared space; further extensions add audio), and graph embeddings (node2vec, graph neural networks, which capture node identity plus relational structure). A cosine or inner-product similarity metric is typically enough to rank these — no exotic metric is required.

**Chunking** is the practical question of how to cut a long document into retrievable units. Options, roughly in order of sophistication:
- **Fixed-size segmentation** (e.g. 100–500 tokens per chunk): simple, but too small loses context and too large averages together multiple topics in one vector — there's a sweet spot that needs tuning.
- **Fixed-size with overlap** (typically 10–20% token overlap between adjacent chunks): preserves some cross-boundary context/sentence continuity that a hard cut would destroy.
- **Semantic segmentation**: cut by sentence or paragraph boundaries instead of raw token count.
- **Context-enriched chunking**: each chunk carries extra metadata or a summary of itself.
- **AI-driven dynamic chunking**: use an LLM to detect natural semantic break points directly.

Yang demonstrates with a syllabus example ("the project milestone is due week 6... check our website for correct information"): fixed-size chunking alone splits this awkwardly; fixed-size-with-overlap preserves some shared context between neighboring chunks; semantic segmentation by heading keeps the entire logical block ("grading," "deadlines") intact. The conclusion: the choice of chunking algorithm is not a minor implementation detail — it directly determines what low-level unit your retriever is matching against.

### 6. Contextual retrieval & late chunking (29:25–36:27)
**The problem contextual retrieval solves**: a query like "what was the revenue growth for ACME Corp in Q2 2023?" might match a perfectly relevant chunk whose literal text is just "the company's revenue grew by 3% over the previous quarter" — with no company name, no quarter, no year actually present in the chunk itself. The chunk is the right content but is unfindable by exact or even semantic match because the identifying words simply aren't there.

**Anthropic's contextual retrieval technique** (explicitly credited): for each chunk, run a prompt over the *whole* document asking the model to produce ~50–100 tokens of situating context, then prepend that context to the chunk before indexing. The chunk is then indexed **twice** — once through an embedding model (dense/semantic match) and once through BM25 (sparse/exact-term match) — because embeddings are good at semantic meaning-matching while BM25/TF-IDF remain uniquely strong at exact-match cases (specific numbers, codes, IDs) that embeddings tend to blur. The two indexes are then combined (hybrid search). The explicit cost tradeoff: this requires one extra LLM call per chunk, at indexing time, across the whole document — genuinely expensive at scale. Reported results: contextual embeddings alone cut the "failed retrieval at top-20" rate from 5.7% to 3.7%; the full hybrid combination (contextual embedding + BM25 + reranking) cut it further, from ~5% down to 2.9%.

**Late chunking** solves a related but distinct problem: naive chunking processes each chunk's text in isolation, so a chunk never benefits from whole-document semantics that aren't locally present in its own text. Late chunking inverts the order of operations — embed the *entire* document first through a long-context embedding model, and only *then* segment it into chunks, so each chunk's final vector is derived from a representation that already "saw" the whole document. Reported effect: late chunking's improvement over naive chunking is largest specifically when chunk size is small (small chunks have the least of their own context to work with, so they benefit most from inheriting document-level signal); the benefit shrinks as chunk size grows, since a large chunk already carries plenty of its own context.

### 7. Hierarchical & graph RAG: RAPTOR, GraphRAG (36:27–40:25)
Having covered purely sequential chunking, Yang introduces **hierarchical** and **graph-structured** indexes for questions a flat chunk list cannot answer well.

**RAPTOR** (a Stanford research project, explicitly named): built for questions whose answer is spread across an entire document rather than contained in one segment. Construction is bottom-up: embed each leaf chunk, cluster similar chunks, summarize each cluster, embed the summaries, and recursively repeat — producing a tree with raw chunks as leaves and increasingly abstract summaries higher up, up to a root. At query time, retrieval runs across *all* levels of the tree simultaneously: a detailed factual question tends to match a leaf node, while a higher-level thematic question (Yang's Cinderella example: "what is the central theme of the story?" vs. the leaf-level "how did she find a happy ending?") matches a summary node one or more layers up — because answering the thematic version genuinely requires synthesis across multiple parts of the narrative that no single leaf chunk contains.

**GraphRAG** goes one step further for questions that need synthesis *across many documents*, not just across one document's internal structure. At indexing time: segment documents, use an LLM to extract entities and the relationships between them, and connect everything into a knowledge graph; then run graph clustering / community-detection algorithms over that graph. At query time, the system does not search individual chunks at all — instead it asks each relevant community/cluster to produce a partial answer, then merges those partial answers into one global answer. GraphRAG's generality is its main selling point: because the underlying structure is a graph, indexing can span rich modalities beyond text — images, biological/molecular structures, social networks, citation networks, other knowledge graphs — all under the same retrieve-and-synthesize design principle.

### 8. Q&A: GraphRAG & compounding errors (40:25–45:14)
Four substantive student questions: (1) *Doesn't moving away from exact chunk-level comparison make precise questions harder to answer?* Yang: yes, deliberately — simple chunking is localized and fine for exact-match questions, but tree structures exist specifically for questions needing multiple segments synthesized together, and graphs exist for questions needing synthesis across documents (e.g. "how does the public perceive topic X" requires reading across ~10 documents, organized by theme/community rather than document identity). This is why production large-scale QA systems still mostly prefer the earlier, faster techniques — they cover the majority of real queries at much lower cost; the more sophisticated structures are deliberately reserved for higher-level, synthesis-requiring questions, not a strict upgrade for every question type. (2) *How do you choose which community/cluster to use at query time?* It's a design choice: define a relevance score between the query and each cluster (e.g. route a sports question to sports-themed clusters) and optionally aggregate partial answers from multiple relevant clusters rather than relying on just one. (3) *Does using a cheap LLM to generate cluster/context summaries hurt quality a lot?* The LLM needs to be "somewhat capable" but explicitly does not need to be state-of-the-art — this is a Pareto tradeoff between retrieval accuracy/quality and LLM cost/speed, and in practice people use small, capable models here rather than large commercial frontier APIs. (4) *Is there a way to check against ground truth, since errors could compound through the pipeline?* Yang confirms this is a real, acknowledged limitation — RAG as a design pattern can suffer **compound errors**, where an early wrong retrieval makes a good final answer essentially impossible, with no built-in correction mechanism. This is exactly the gap agentic RAG (self-reflection, critique components, covered later in the lecture) is built to address, though Yang is explicit that compound errors remain "still a concern" in practice even with those additions.

### 9. Vector search: ANN & HNSW (45:14–48:42)
Given a query vector, finding the true top-k nearest documents by **exact search** costs O(N·d) (N = number of documents, often millions; d = embedding dimension) — too expensive at scale. **Approximate Nearest Neighbor (ANN)** search trades a small amount of accuracy for large speed gains by searching only a small candidate region instead of everything. Named techniques: **IVF** (cluster the index, then probe only the nearest cluster(s)) and **quantization** (compress each vector into a shorter, lower-precision code, reducing effective dimensionality).

**HNSW (Hierarchical Navigable Small World)** — the lecture's featured, widely-used ANN algorithm — organizes vectors into multiple layers: every vector lives at layer 0 (the bottom, dense layer); progressively higher layers contain progressively fewer vectors (a random subsample). Search starts at the top (sparse) layer and greedily walks toward the query, dropping down a layer whenever the current layer can't improve further, continuing until layer 0. This layered structure turns what would be a linear scan into roughly O(log N) hops. Construction (described at a high level, with explicit encouragement to read the actual algorithm): each inserted vector is randomly assigned a "top layer" it will participate in (most vectors land at layer 0 only; a small fraction reach higher layers), and at each layer it's linked to its nearest neighbors plus some heuristic cross-cluster links — ensuring a greedy walk can actually traverse between layers and between distant regions of the space, rather than getting permanently trapped in one local cluster.

### 10. BM25 vs. dense retrieval (DPR) (48:42–55:46)
A direct comparison of retriever families, since this is "the component that answers a lot of the questions about why we need a DPR... do we still need BERT?"

**BM25** (1990s, still the standard baseline every modern retrieval paper reports against) is a TF-IDF-family scoring function with two components: an **IDF** term (how rare the query term is across the whole corpus) and a **TF** term with saturation (how often the term appears in this specific document, with diminishing returns). Mechanically: IDF is positive for terms occurring in under ~50% of documents and goes negative for terms occurring in over half of them — rewarding terms that are actually discriminating for this query rather than universally common. The TF side's saturation parameter (k1) controls how much extra credit repeated occurrences get: a low k1 (e.g. 0.5) makes scoring nearly binary ("is the word present or not"), while a high k1 (e.g. 5) keeps rewarding repetition for longer before flattening out. BM25's practical appeal: zero training required, no vectors to maintain, and it is "very hard to beat on exact term representation" — i.e., precisely the terrain dense methods are weakest on.

**DPR (Dense Passage Retrieval)**: offline, every passage is passed through a passage encoder (BERT/RoBERTa-family) to produce a vector, stored in an index; online, the query is passed through a *separate* query encoder, and the two vectors' dot product ranks candidates. (The lecture poses this as a self-check quiz: which side — passage encoding or query encoding — is the expensive one, and when does that expense actually get paid? Passage encoding is the expensive part but happens entirely offline, once; query encoding is cheap and happens online, per query — which is exactly why DPR-style retrieval can serve low-latency queries despite needing a large one-time indexing cost.) DPR is trained with a **contrastive loss**: negative log-softmax of similarity to the correct ("positive") passage against similarity to negative passages. Negatives come from two sources — **in-batch negatives** (other passages already in the same training batch, essentially free) and **BM25 hard negatives** (passages that share surface words with the question but don't actually contain the answer — these are what force the model to learn something beyond simple word overlap).

**Results**: DPR outperformed BM25 on 4 of 5 benchmark datasets. With no extra pretraining, DPR trained on just ~1,000–2,000 annotated question-answer pairs already beat both plain BM25 *and* REALM (an earlier, fully end-to-end-trained Google retrieval system) — demonstrating dense retrieval's sample efficiency once contrastive training with hard negatives is used. More training data helps further, as expected.

**The complementary weakness, stated directly**: BM25 cannot handle semantic paraphrase (different words, same meaning); DPR tends to miss exact-match cases like specific codes, product IDs, and numbers, since dense embeddings blur precise lexical detail. Neither method alone is sufficient, which motivates **hybrid search**: run both retrievers, then fuse their rank lists using something like **Reciprocal Rank Fusion (RRF)** — a technique that merges *rank positions* rather than raw scores (since BM25 and cosine-similarity scores aren't on comparable scales), requires no per-corpus tuning, and generalizes to fusing any number of retrievers, not just two.

### 11. Retrieval metrics & hybrid search (55:46–1:02:34)
A compact tour of the standard evaluation metrics used throughout RAG/IR research, since "people may get confused as we have so many different metrics":
- **Hit@k**: binary — is at least one relevant document present in the top-k results?
- **Fail@k**: the complement of Hit@k (the metric used earlier for the contextual-retrieval failure-rate numbers).
- **NDCG@k (Normalized Discounted Cumulative Gain)**: weights relevant results by their rank position (a relevant result ranked 1st counts more than the same result ranked 10th), then normalizes against the ideal possible ranking (IDCG) to produce a 0–1 score.
- **MRR (Mean Reciprocal Rank)**: find the rank of the *first* relevant result per query, take its reciprocal, and average across all queries.
- **Recall@k**: of all relevant passages that exist for a query, what fraction were found within the top-k results?

With these metrics established, DPR vs. BM25 numbers are revisited: DPR (trained with in-batch + BM25 hard negatives) outperforms BM25 on most benchmarks, with "single" referring to training on one dataset and "multi" to training across combined datasets (multi performs better, as expected from more training signal).

### 12. Bi-encoders, cross-encoders & ColBERT (1:02:34–1:08:18)
A structured comparison of encoder architectures, framed as a direct tradeoff between quality and cost:
- **Bi-encoder**: query and passage are encoded completely separately (what DPR does); fast, since passage vectors are precomputable offline, but the two sides never interact before the final dot product.
- **Cross-encoder**: query and passage are fed into the model *together*, with full attention across both; this captures much richer query-passage interaction but means nothing can be precomputed offline — every query requires rerunning the model against every candidate passage at inference time, which is far more expensive.
- Yang has students reason through four architectural variants live (encode separately + dot product; put query+document in one shared matrix; concatenate query+document and run through one network; encode separately then interact "in an interesting way"). A student's answer, which Yang calls "beautiful": the fully-separate-encoding option is fast but loses fine-grained interaction between query and document terms; the fully-joint option is the most complex and most expensive, especially per-query, precisely because it cannot be precomputed.

**ColBERT**'s late-interaction design is presented as the practical middle ground: keep one vector *per token* (not one vector per passage), encode the query and the passage independently (so passage-side encoding is still precomputable offline), but defer interaction to scoring time via **MaxSim**: for every query token, find the single best-matching document token, take that similarity score, and sum these per-token best-matches across all query tokens to get the final relevance score. This preserves most of a cross-encoder's fine-grained matching quality while keeping the expensive (document) side precomputable — reported results show ColBERT clearly outperforming BM25 and other baselines, at a reasonable extra latency cost that the lecture's summary table quantifies.

The section closes with an explicit practical framing: which retriever family to use depends on precompute feasibility, query latency budget, and your specific application domain (graph data vs. image data vs. plain documents; a social-media document looks nothing like a financial document full of precise named entities) — there is no single universally-best retriever, only tradeoffs to make deliberately.

### 13. Agentic RAG: Self-RAG, CRAG, Search-R1 (1:08:18–1:14:29)
The pivot: everything so far is a fixed pipeline — the system has no initiative to decide *whether* to retrieve, *what* to ask, or *when* to stop. Agentic RAG reframes retrieval as an **action the agent itself chooses to take**, requiring three decisions: (1) answer directly, or do I need more information? (2) if I need to search, what query do I issue? (3) is the retrieved result good enough that I should stop?

- **Self-RAG**: trains a single model to retrieve, critique, and generate together, using special "reflection tokens" interleaved with ordinary text. Walkthrough example ("how did the US states get their names?"): the model emits a retrieval token when it decides it needs evidence; it generates a candidate answer segment in parallel for each retrieved passage; it then critiques each segment (is the passage relevant? is this segment actually supported by the passage?), ranks the candidate segments, and keeps the best one. Decisions (1) and (3) above are trained directly into the one generator model — the cost is a dedicated training pipeline requiring critique-labeled data.
- **CRAG (Corrective RAG)**: a different design choice — leave the generator untouched entirely, and instead insert a separate lightweight **evaluator** between the retriever and the generator. The evaluator grades retrieved documents and produces a confidence score that maps to an action: "correct" → keep (optionally refine/split further); "incorrect" → discard, rewrite the query, and search again (e.g., fall back to the web); "ambiguous" → do both. Because CRAG's evaluator is a separate lightweight model, it is explicitly described as "plug-and-play" on top of any existing RAG stack, answering decision (3) without ever touching the generator.
- **Search-R1**: rather than hand-designing the retrieve/critique loop, learn it end-to-end with reinforcement learning (an R1/reasoning-style approach). Worked trajectory example ("who is older?"): the model thinks, searches, reads the result, thinks again, searches again with a refined query, and eventually answers — three searches total, each query refined based on what came back, with no human-authored plan dictating this sequence (an explicit callback to the workflow-vs-agent distinction from [[Lecture 1 - What Are AI Agents|Lecture 1]]: nobody wrote this plan, the model decided it). Training mechanics: essentially a standard PPO/GRPO RL setup with exactly one addition — whenever the policy needs to, it emits a search query, which hits a real search engine, and the results come back into context as new tokens; the reward remains purely outcome-based (is the final answer correct?). Reported results: Search-R1 clearly outperforms R1-without-search, supervised fine-tuning, and plain RAG baselines.

### 14. RAG failure modes (1:14:29–end)
A rapid closing taxonomy of where RAG breaks, organized by pipeline stage:
- **Retrieval-side failures**: wrong evidence retrieved; the offline index/embeddings are simply out of date; the search surfaces content it shouldn't have (e.g. sensitive or irrelevant material).
- **Reader/generation-side failures**: "lost in the middle" (models under-attend to information buried in the middle of a long context); the model gets distracted by irrelevant retrieved content; retrieved evidence pieces conflict with each other and the system has no principled way to resolve the disagreement.
- **Pipeline-level failures**: **compound errors**, where an early mistake propagates and corrupts every downstream decision (restated from the Q&A in section 8); and **prompt injection in the retrieval path** — a bad actor plants adversarial instructions inside documents that get retrieved, attacking the entire downstream pipeline the moment that document is pulled into context.

Yang closes by noting these failure modes are exactly what the rest of the course (safety, guardrails, evaluation lectures) returns to in depth, and takes final questions.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| RAG design principle | Retrieve relevant evidence just-in-time instead of memorizing everything in weights | Every retrieval-adjacent lecture; the tools/memory lectures build on the same "just-in-time context" idea |
| Retriever–reader framework | Retriever narrows millions of docs to top-k; reader extracts the answer from just those | Predecessor to RAG proper; still the mental model behind most production QA |
| DPR (Dense Passage Retriever) | Two separate BERT encoders (query, passage); inner product ranks candidates | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types|Lecture 7]] (memory retrieval reuses the same encoder pattern) |
| BM25 | TF-IDF-family sparse scoring; IDF rewards rare terms, TF saturates with repetition | Hybrid search baseline referenced throughout |
| Contextual retrieval | Prepend ~50–100 tokens of LLM-generated document context to each chunk before indexing | Anthropic's published technique; directly reduces failed-retrieval rate |
| Late chunking | Embed the whole document first, segment after, so chunks inherit document-level signal | Most valuable for small chunk sizes |
| RAPTOR | Bottom-up tree of chunk → cluster → summary → root; query matches whichever level fits | Hierarchical-memory and multi-hop-QA lectures |
| GraphRAG | Knowledge graph + community detection; queries synthesize partial answers across communities | [[Lecture 9 - Multi-Agent Systems, Orchestration and Communication|multi-agent orchestration lectures]] (same synthesize-across-sources pattern) |
| HNSW | Layered graph for approximate nearest-neighbor search; O(log N) instead of O(N) | Any production vector database under the hood |
| Hybrid search / RRF | Fuse BM25 + dense rankings by merging rank positions, not raw scores | Default production retrieval pattern |
| ColBERT / late interaction | Per-token vectors, independent encoding, MaxSim scoring at query time | Middle ground between bi-encoder speed and cross-encoder quality |
| Self-RAG | One model trained to retrieve, critique, and generate via reflection tokens | [[Lecture 6 - AI Agent Design Patterns, ReAct, CodeAct and More|Lecture 6]] (self-reflection design patterns) |
| CRAG | Lightweight evaluator between retriever and generator; plug-and-play corrective loop | Same lecture's agentic RAG family |
| Search-R1 | RL-trained search loop; reward is outcome-only, no hand-designed plan | RL-for-agents lectures later in the course |
| Compound errors | An early wrong retrieval propagates and corrupts every downstream step | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]] (evaluation design for multi-step pipelines) |

## Explain it simply (the Feynman test)
Imagine you're asked a trivia question in an exam where you're allowed an "open phone" but have to show your work. You could try to answer purely from memory — fast, but if you misremember, nobody can tell until it's too late, and you can't update a fact in your head once you've memorized it wrong. Or you could look the fact up on your phone, read the actual answer, and write it down with a note of *where* you found it. RAG is choosing the second option for an AI model: instead of baking facts into the model's frozen weights, you keep an external, searchable "phone" (the index) and the model consults it exactly when it needs a fact, showing its work (citations) so anyone can double-check.

Now, how do you search that phone? **BM25** is like Ctrl+F — it finds documents that literally contain your search words, and it's ruthlessly good at exact matches (a product ID, an exact phrase) but totally blind to paraphrase (it won't find "a 3% increase" if you search "revenue growth"). **Dense retrieval (DPR)** is like asking a friend who's read everything to go find you something that *means* the same thing, even using different words — great at paraphrase, but a bit fuzzy on exact numbers and codes, the same way a friend might summarize "around a few percent growth" instead of quoting the exact "3.0%." **Hybrid search** is just running both searches and merging the results — Ctrl+F's precision plus your friend's paraphrase sense, combined.

**Contextual retrieval**, concretely: imagine ripping one sentence out of the middle of a long report and handing it to someone with zero context — "revenue grew 3% over the previous quarter." They'd rightly ask, whose revenue? Which quarter? Contextual retrieval's fix is to staple a short "which company, which quarter" sticky-note to that sentence *before* filing it away, so when someone searches for "ACME Corp Q2 2023 revenue," the sticky note (not just the bare sentence) is what gets matched.

**Agentic RAG**, finally, is the difference between a fixed open-book exam rule ("you must look something up exactly once, then answer") and a student who's allowed to decide, mid-answer, "wait, I'm not sure about this — let me check again," search a second time with a better-phrased question, and only commit to a final answer once they're actually confident. CRAG is that student also double-checking: "does this source I found actually support what I'm about to say? If not, throw it out and search again."

## First-principles breakdown

**Claim examined**: "Dense retrieval (DPR/embeddings) has made keyword search (BM25) obsolete."

1. **Plain restatement**: because dense embeddings capture semantic meaning and BM25 is "just" word overlap, a sufficiently good embedding model should strictly dominate BM25 on any retrieval task.
2. **Decomposition into ground truths**: embeddings are trained to map semantically similar text to nearby vectors — this is exactly the right tool for paraphrase ("revenue growth" ≈ "sales increased"). But embedding models are trained on, and optimized for, *meaning*, and meaning-space compression necessarily blurs exact token identity — a specific SKU, a precise statute number, a precise dollar figure are not "similar in meaning" to nearby numbers, they are either an exact match or irrelevant. BM25's IDF/TF mechanism, by contrast, has no notion of meaning at all and therefore nothing to blur — it rewards rare, exactly-matching terms directly.
3. **Empirical vs. narrative**: the lecture does not merely assert this gap narratively — it reports that contextual retrieval's own best results come specifically from *combining* embeddings with BM25 (failure rate drops further with hybrid than with either alone, 5.7%→3.7% via contextual embedding, then further to 2.9% via the full hybrid combination), and DPR's own paper acknowledges exact-match misses as a known weakness. This is a case where the lecture's own numbers directly falsify the "dense retrieval replaces BM25" framing — the improvement specifically comes from *addition*, not *replacement*.
4. **Rebuilt plainly**: BM25 and dense retrieval are not competing solutions to the same problem — they solve two different problems (exact lexical match vs. semantic similarity) that happen to both look like "retrieval." Since real queries contain both kinds of information need (a company name that must match exactly, alongside a concept that could be phrased many ways), neither retriever alone is sufficient, and the lecture's own closing framing ("take the best of both worlds") is the correct resolution, not a compromise.
5. **Boundary this reveals**: any claim that "embeddings made keyword search obsolete" should be checked against the specific query distribution at hand — a corpus dominated by legal citations, product codes, or exact figures will punish a dense-only system regardless of how good its embedding model is, no matter how modern or large that embedding model becomes.

**Claim examined #2**: "Agentic RAG (Self-RAG, CRAG, Search-R1) solves RAG's compound-error problem."

- **Ground truth**: the lecture states plainly, in direct response to a student question, that compound errors remain "still a concern" even after agentic components (self-reflection, critique) are added — this is Yang's own explicit qualification, not an inference.
- **Chain**: CRAG's evaluator and Self-RAG's critique tokens add a *correction mechanism after the fact* — they can detect that a retrieval was bad and trigger a re-search — but detection itself depends on the evaluator/critic correctly judging relevance and support, which is itself a model making a judgment call that can be wrong. Adding a check does not eliminate the possibility that the check itself fails; it only adds another layer where failure could occur (or, properly, reduces the overall error rate without reducing it to zero).
- **Boundary**: this means agentic RAG's contribution is better described as "lowering" the compound-error rate through an added correction loop, not "solving" it — a distinction worth holding onto before trusting any agentic RAG system's self-reported confidence as ground truth, since the confidence judgment and the original retrieval judgment are both produced by models that can both be wrong, possibly in correlated ways (e.g. the same retrieval system's blind spots might fool its own evaluator too).

## Visual representation

### The RAG pipeline, end to end
```mermaid
flowchart LR
    Q[Query x] --> QE[Query encoder q(x)]
    QE -->|MIPS / ANN search| IDX[(Document index\nprecomputed offline)]
    IDX -->|top-k documents| GEN[Generator p_theta]
    Q --> GEN
    GEN --> A[Answer y\n+ citations]
```

### Indexing choices that feed the index
```mermaid
flowchart TD
    DOC[Long source document] --> CH{Chunking strategy}
    CH --> FIX[Fixed-size]
    CH --> OVL[Fixed-size + overlap]
    CH --> SEM[Semantic / heading-based]
    CH --> CTX[Context-enriched\nAnthropic contextual retrieval]
    CH --> LATE[Late chunking\nembed whole doc, then split]
    FIX --> EMB[Embedding model]
    OVL --> EMB
    SEM --> EMB
    CTX --> EMB
    CTX --> BM[BM25 sparse index]
    LATE --> EMB
    EMB --> HYB[Hybrid index]
    BM --> HYB
```

### Agentic RAG decision loop
```mermaid
flowchart TD
    START[Incoming question] --> D1{Do I need\nmore info?}
    D1 -->|No| DIRECT[Answer directly]
    D1 -->|Yes| QGEN[Formulate / refine search query]
    QGEN --> SEARCH[Retrieve]
    SEARCH --> CRIT{Evaluator / critique:\nis this good enough?}
    CRIT -->|No - CRAG style| QGEN
    CRIT -->|Yes| GENANS[Generate answer from evidence]
    GENANS --> D2{Self-RAG style:\nis this answer supported?}
    D2 -->|No| QGEN
    D2 -->|Yes| FINAL[Final answer + citations]
```

### Bi-encoder vs. cross-encoder vs. ColBERT late interaction
```mermaid
flowchart TB
    subgraph BI["Bi-encoder (DPR) — fast, offline-precomputable"]
        Q1[Query] --> QV1[Query vector]
        P1[Passage] --> PV1[Passage vector\nprecomputed offline]
        QV1 --> DOT1[Dot product]
        PV1 --> DOT1
    end
    subgraph CROSS["Cross-encoder — expensive, not precomputable"]
        QP2["Query + Passage\n(fed together)"] --> ATT[Full joint attention]
        ATT --> SCORE2[Relevance score]
    end
    subgraph COL["ColBERT — late interaction middle ground"]
        Q3[Query tokens] --> QT3[Per-token query vectors]
        P3[Passage tokens] --> PT3[Per-token passage vectors\nprecomputed offline]
        QT3 --> MAX[MaxSim: best match\nper query token, summed]
        PT3 --> MAX
    end
```

## Worked example — built directly in your vault
Built `Examples/Lecture3-bm25-vs-dense-retrieval.py`: a small, self-contained, runnable Python script (no external API calls, no dependencies beyond the standard library) that implements the lecture's two core retrieval algorithms from scratch over a tiny hand-built corpus of six documents mixing exact-match content (product codes, dollar figures) and paraphrase content (semantically similar sentences using different words). It implements **BM25** (full IDF + saturating TF formula, matching the lecture's k1 parameter discussion) and a **toy "dense" retriever** (a hand-rolled bag-of-synonym-clusters vector, standing in for a real trained embedding model, to keep the example dependency-free and deterministic) and runs the same two queries against both: one query that only BM25 can find (an exact product code) and one query that only the dense retriever can find (a paraphrase with zero literal word overlap). It then shows a simple **Reciprocal Rank Fusion** combining both rankings, demonstrating in runnable code exactly the lecture's closing claim — each retriever alone misses one of the two queries, and the hybrid fusion gets both right. This is a teaching simulation of the retrieval *mechanics*, not a production-grade embedding model — the "dense" vectors are illustrative hand-coded semantic clusters, not a trained neural network, so you can see the shape of BM25-vs-dense tradeoffs without needing GPUs or API keys.

## Real-world implementation guide
RAG is the single most deployable idea in this lecture — nearly every "chat with your docs" product is some version of this pipeline:
1. **Decide your chunking strategy deliberately, not by default.** Start with fixed-size-with-overlap (10-20%) as a safe baseline; only reach for RAPTOR/GraphRAG-style hierarchical or graph indexes once you've confirmed your actual failure cases are synthesis-across-documents questions, not simple lookup questions — the lecture's own Q&A confirms production QA systems still mostly prefer the simpler, faster techniques because they cover the majority of real queries.
2. **Default to hybrid search (BM25 + dense), not dense-only.** Per the first-principles breakdown above, the lecture's own numbers show hybrid beating either retriever alone — this is a near-free win (Reciprocal Rank Fusion requires no per-corpus tuning) and protects you against the specific, predictable failure mode of dense-only retrieval missing exact codes/numbers/IDs.
3. **If retrieval quality on short chunks is a known pain point, try contextual retrieval before reaching for a bigger embedding model.** The lecture's own reported numbers (5.7%→3.7% failure rate) show this is often a cheaper lever than swapping your whole embedding stack — at the explicit cost of one extra LLM call per chunk at indexing time.
4. **Before shipping an agentic RAG loop (Self-RAG/CRAG-style self-correction), set an explicit retry budget and test the "evaluator is also wrong" failure mode directly** — per the first-principles breakdown's second claim, the critique/evaluator step reduces but does not eliminate compound errors, and an unbounded retry loop on a bad evaluator can burn cost without ever converging.

Checklist for this week:
- [ ] For a retrieval system you use or are building, name which chunking strategy it currently uses (if you don't know, that's itself worth finding out) and whether it's hybrid (BM25 + dense) or dense-only.
- [ ] Pick one query from your own use case that you suspect would fail a dense-only retriever (an exact code, ID, or number) and one you suspect would fail BM25 (a clear paraphrase with no word overlap) — this is exactly the test the worked example below runs in miniature.
- [ ] Re-read the RAG failure-mode taxonomy (section 14) and map each of the four failure categories (retrieval, reader, pipeline/compound, prompt injection) to a concrete thing that could go wrong in a system you're responsible for.

## What the source doesn't tell you — community perspective (2024–2026)
- **"Do frontier models still need RAG?" is a live, actively contested industry question the lecture only partially resolves.** Yang's answer (RAG still applies whenever data is private/non-public, and general web lookup is now often built in) is correct as far as it goes, but sidesteps a sharper practitioner debate: as context windows have grown to hundreds of thousands or millions of tokens, some teams now argue for "just put everything in context" over RAG for moderately-sized private corpora, trading retrieval precision for simplicity and avoiding chunking/retrieval-quality engineering entirely — a real architectural choice with its own tradeoffs (cost per query scales with context size; "lost in the middle" effects, which this very lecture flags as a RAG reader-side failure mode, apply just as much to a giant stuffed context) that the lecture doesn't explicitly weigh against RAG.
- **Anthropic's own published contextual retrieval write-up (which the lecture draws its numbers from) includes caveats the lecture compresses away**: Anthropic explicitly recommends prompt-caching the whole-document context generation step to make the "pay a cost per chunk" problem tractable at scale, and recommends combining contextual embeddings with contextual BM25 *and* a reranking step for the best reported numbers — the lecture's 2.9% figure is the full three-part combination, not contextual retrieval in isolation, which is worth knowing before assuming contextual embeddings alone get you most of the way there.
- **GraphRAG's compute and latency cost is a bigger practical barrier than the lecture's framing suggests.** The lecture presents GraphRAG mainly as a capability upgrade for cross-document synthesis questions, but in practice the indexing-time cost (LLM calls to extract entities/relationships from every chunk, plus community detection over the resulting graph) scales much more expensively than flat chunking or even RAPTOR's hierarchical summarization, and Microsoft's own GraphRAG documentation and follow-up community benchmarks report meaningfully higher indexing cost and latency than flat or hierarchical RAG — a tradeoff worth weighing explicitly against how often your actual query distribution contains genuine cross-document synthesis questions versus simple lookups.

## Deeper commentary — how this applies to your setup specifically
Every time Claude Code reads a file from your vault, greps for a pattern, or is handed search results from an MCP-connected tool, it is running a version of exactly this lecture's retriever role — deciding what's relevant enough to pull into context before generating a response. The chunking section is directly relevant to how you structure your own Obsidian notes: a note broken into clearly-headed sections (the lecture's "semantic segmentation by heading" from the syllabus example) is more retrievable, both by you searching later and by any tool that embeds or greps your vault, than one long undifferentiated block of text. The agentic RAG section (Self-RAG/CRAG/Search-R1) maps directly onto how an agent like Claude Code decides whether to re-read a file, re-run a search with a refined query, or declare it has enough information — the same three decisions (retrieve or not, what query, when to stop) the lecture identifies as the core of agentic RAG are the same three decisions driving a coding agent's own tool-call loop.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before building (or evaluating) any RAG system, write down explicitly which of the lecture's chunking strategies it uses and why — "we used the default" is itself a design choice worth naming and revisiting.
- [ ] When comparing retrieval approaches, check whether the comparison reports hybrid (BM25 + dense) results, not just dense-only — per the first-principles breakdown, a dense-only number alone is an incomplete picture of real-world retrieval quality.
- [ ] Run `Examples/Lecture3-bm25-vs-dense-retrieval.py` and try adding a third query designed to defeat *both* retrievers (e.g., a paraphrased exact code), to confirm you understand exactly where hybrid search's own limits are.

## Questions / things to decide for your own vault
- Whether to treat this vault's own note structure (headings, chunk size per section) as something worth deliberately optimizing for future retrieval — e.g., if you ever embed this vault for your own semantic search, the chunking-strategy lessons here apply directly to how you write notes going forward.
- Whether future lectures' worked examples should start wiring up a real embedding model/vector store (now that RAG mechanics are covered) rather than staying in teaching-simulation territory like this lecture's and Lecture 1's — your call once you see how much deeper the course's tool-use and memory lectures go.

## Practice
- Exercises: [[Lecture 3 - Exercises]] · Answers: [[Lecture 3 - Exercises - Answers]]
- Quiz: [[Lecture 3 - Quiz]] · Answers: [[Lecture 3 - Quiz - Answers]]
- First-principles assignments: [[Lecture 3 - First-Principles Assignments]] · Answers: [[Lecture 3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cs329z/lecture3` — see [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]

## Sources (external, beyond the original material)
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (arXiv)](https://arxiv.org/abs/2005.11401) — the original RAG paper (Lewis et al.), source of the RAG-Sequence/RAG-Token architecture walked through at ~11:14
- [Dense Passage Retrieval for Open-Domain Question Answering (arXiv)](https://arxiv.org/abs/2004.04906) — the DPR paper discussed at ~15:13 and ~53:17
- [Introducing Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval) — the contextual retrieval technique and failure-rate numbers discussed at ~29:35–34:19, credited explicitly in the lecture
- [RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval (arXiv)](https://arxiv.org/abs/2401.18059) — the Stanford hierarchical-tree RAG system discussed at ~36:58
- [From Local to Global: A GraphRAG Approach to Query-Focused Summarization (arXiv)](https://arxiv.org/abs/2404.16130) — the GraphRAG system discussed at ~38:48
- [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT (arXiv)](https://arxiv.org/abs/2004.12832) — the late-interaction/MaxSim architecture discussed at ~1:05:52
- [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection (arXiv)](https://arxiv.org/abs/2310.11511) — the reflection-token architecture discussed at ~1:09:21
- [Corrective Retrieval Augmented Generation, CRAG (arXiv)](https://arxiv.org/abs/2401.15884) — the evaluator-based corrective loop discussed at ~1:10:49
- [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning (arXiv)](https://arxiv.org/abs/2503.09516) — the RL-trained search agent discussed at ~1:11:56

## Footnotes
[^1]: Lewis, Patrick, et al. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." NeurIPS 2020 — the original RAG architecture (query encoder, MIPS, generator) walked through at ~11:14–14:32.
[^2]: Karpukhin, Vladimir, et al. "Dense Passage Retrieval for Open-Domain Question Answering." EMNLP 2020 — source of the DPR dual-encoder architecture and contrastive-loss training discussed at ~15:13 and ~53:17–55:39.
[^3]: Anthropic. "Introducing Contextual Retrieval." 2024 — source of the contextual chunking technique and the 5.7%→3.7%→2.9% failure-rate figures cited at ~33:11–33:54.
[^4]: Sarthi, Parth, et al. "RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval." ICLR 2024 — the Stanford tree-structured retrieval system walked through via the Cinderella example at ~37:54.
[^5]: Edge, Darren, et al. "From Local to Global: A GraphRAG Approach to Query-Focused Summarization." Microsoft Research, 2024 — the knowledge-graph-plus-community-detection system discussed at ~38:48–40:17.
[^6]: Khattab, Omar; Zaharia, Matei. "ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT." SIGIR 2020 — the per-token late-interaction/MaxSim scoring mechanism discussed at ~1:05:52–1:07:19.
[^7]: Asai, Akari, et al. "Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection." ICLR 2024 — the reflection-token architecture walked through via the US-states example at ~1:09:21–1:10:38.
[^8]: Yan, Shi-Qi, et al. "Corrective Retrieval Augmented Generation." 2024 — the confidence-scoring evaluator architecture discussed at ~1:10:49–1:11:45.
[^9]: Jin, Bowen, et al. "Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning." 2025 — the RL-trained search-loop architecture walked through via the "who is older" trajectory at ~1:11:56–1:14:24.

## Claude's pick — what I'd flag as most important
- The lecture's single most reusable idea is the hybrid-search result itself: BM25 and dense retrieval fail in complementary, predictable ways (exact-match vs. paraphrase), and the fix (fuse rank positions, not scores) is cheap, requires no per-corpus tuning, and should be close to a default rather than an advanced technique you reach for later.
- The explicit, Yang-acknowledged limitation that agentic RAG's self-correction (Self-RAG, CRAG) reduces but does not eliminate compound errors is worth holding onto as a standing skepticism check whenever you evaluate — or build — any system that claims to "self-correct" its way out of bad retrieval.
- The chunking-strategy walkthrough (fixed-size → overlap → semantic → contextual → late chunking) is the most immediately actionable section for anyone building a real RAG system today — it's a deliberate decision ladder, not a single "best" technique, and the lecture's own syllabus example makes the tradeoffs concrete rather than abstract.

## Related
- Previous: [[Lecture 2 - LLMs for Agent Builders, Context Engineering]]
- Next: [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP]]
- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]] *(not yet built — pending remaining lectures)*
