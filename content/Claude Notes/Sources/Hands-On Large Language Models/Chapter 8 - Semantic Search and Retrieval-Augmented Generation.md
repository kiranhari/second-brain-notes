---
title: "Chapter 8: Semantic Search and Retrieval-Augmented Generation"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 8
tags: [book-notes, llm, rag, semantic-search, reranking, embeddings]
status: done
---

# Chapter 8: Semantic Search and Retrieval-Augmented Generation

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 8: "Semantic Search and Retrieval-Augmented Generation." Source: user's uploaded PDF, pages 315 to 357.

> [!summary] One-line takeaway
> Semantic search uses embeddings to find text by meaning instead of by keyword match, and retrieval-augmented generation (RAG) adds a generation step on top, so an LLM answers using retrieved evidence instead of memory alone, which cuts hallucination and lets it cite sources.

## Why this matters
This chapter turns the embeddings from Chapter 2 and the Transformer internals from Chapter 3 into three concrete systems: dense retrieval, reranking, and RAG. Chapter 9 moves on to multimodal models. Chapter 10 later covers how to fine-tune the embedding models this chapter treats as a given.

## Direct quotes from the source
> [!quote] On why search adopted LLMs so fast
> "Months after the release of the seminal 'BERT: Pre-training of deep bidirectional transformers for language understanding' (2018) paper, Google announced it was using it to power Google Search and that it represented 'one of the biggest leaps forward in the history of Search.'"

> [!quote] On what RAG is for
> "This problem grew to be known as model 'hallucinations,' and one of the leading ways to reduce it is to build systems that can retrieve relevant information and provide it to the LLM to aid it in generating more factual answers. This method, called RAG, is one of the most popular applications of LLMs."

> [!quote] On the limits of dense retrieval
> "Dense retrieval systems also find it challenging to work properly in domains other than the ones that they were trained on."

> [!quote] On MAP versus "average average precision"
> "You may be wondering why the same operation is called 'mean' and 'average.' It's likely an aesthetic choice because MAP sounds better than average average precision."

## The chapter in full (so you never need to go back to the source)

### Three categories of LLM-powered search
The chapter opens with real industry adoption: Google cited BERT as "one of the biggest leaps forward in the history of Search," and Microsoft Bing reported its largest quality jump in a year after adding large Transformer models. The chapter organizes LLM search applications into three categories, covered in order.

**Dense retrieval** turns search into a nearest-neighbor problem. The system embeds both the search query and every document in an archive, then returns the documents whose embeddings sit closest to the query's embedding.

**Reranking** sits as a second stage in a search pipeline. A reranker model scores a shortlist of candidate results against the query, then reorders them by relevance. It needs an earlier stage, keyword search or dense retrieval, to produce that shortlist first.

**RAG** adds a generative LLM at the end. The system retrieves relevant documents, then asks an LLM to write an answer grounded in those documents, citing sources where possible. RAG systems exist to reduce hallucination, increase factuality, and let a model answer questions about specific data it was never trained on.

### Dense retrieval in depth
Embeddings place text as points in a vector space. Texts with similar meaning sit close together. A search query becomes a point in that same space, and the nearest documents become the results. The book runs a full worked example using Cohere's API: it takes the Wikipedia article on the film *Interstellar*, splits it into 15 sentence-level chunks, embeds each chunk (producing 4,096-dimensional vectors), builds a FAISS `IndexFlatL2` index, and searches it with the query "how precise was the science." The top dense-retrieval result, about astronomers praising the film's scientific accuracy, directly answers the question, even though it shares no exact keywords with the query. A parallel BM25 keyword search on the same query returns a far weaker top result, since BM25 can only match literal words, not meaning. This side-by-side comparison is the chapter's core demonstration of what "semantic" search buys over keyword search.

**Caveats of dense retrieval.** If the archive has no relevant answer, the system still returns its nearest points, now safely irrelevant, a false sense of relevance that calls for a similarity-score threshold or user feedback tracking. Dense retrieval also struggles with exact-phrase matching, which keyword search handles well, motivating **hybrid search** that combines both. It also degrades outside its training domain: a model trained on web and Wikipedia text works worse on legal documents, unless fine-tuned with in-domain data.

**Chunking strategies.** A Transformer's context window limits how much text one embedding can represent. The book contrasts one-vector-per-document (either embedding only a representative slice, which leaves most of the document unsearchable, or averaging chunk embeddings into one compressed vector, which loses detail) against multiple-vectors-per-document (chunking the text and embedding each chunk separately). Chunking gives full coverage and lets each vector capture one concept, at the cost of needing a chunking policy: per sentence (often too granular), per paragraph or per 3 to 8 sentences, and optionally with added context, a document title prepended to each chunk, or overlapping chunks that each carry some of the surrounding text.

**Nearest-neighbor search at scale.** For a few thousand to tens of thousands of vectors, brute-force NumPy distance calculations work fine. Past that, approximate nearest neighbor libraries like Annoy or FAISS trade a small accuracy cost for large speed gains, and some scale across GPUs and clusters. Vector databases, for example Weaviate or Pinecone, add the ability to insert or delete vectors without rebuilding the whole index, plus richer filtering beyond pure vector distance.

**Fine-tuning embedding models for retrieval.** Chapter 4's fine-tuning idea extends here: a retrieval model trains on (query, relevant document) positive pairs and (query, irrelevant document) negative pairs, pulling relevant pairs' embeddings closer together and pushing irrelevant pairs' embeddings farther apart. The book's example: for the sentence about Interstellar's release date, "Interstellar release date" and "When did Interstellar premier" are positive queries, while "Interstellar cast" is a negative query, even though all three mention Interstellar and sit at similar distances before fine-tuning.

### Reranking in depth
A reranker is often the cheapest way to add LLM power to a search system that already exists, since it only needs to sit at the end of the pipeline and reorder a shortlist. The book demonstrates Cohere's Rerank endpoint on the same 15 Interstellar sentences, then on a more realistic pipeline: BM25 keyword search shortlists the top 10 candidates, and the reranker reorders them. For the query "how precise was the science," keyword search alone surfaces a response that merely shares the word "science." Adding the reranker correctly promotes a passage about the dystopian setting and wormhole travel, information actually relevant to scientific plausibility, to the top. On the multilingual MIRACL benchmark, the book reports a reranker lifting performance from 36.5 to 62.8, measured as nDCG@10.

Most LLM rerankers work as a **cross-encoder**, named monoBERT in the paper the book cites: the query and one candidate document get fed to the model together, so it can compare them directly, and the model outputs a 0 to 1 relevance score, structurally a classification problem close to Chapter 4's classification work. Running this scoring independently across every candidate in a batch lets a reranker process many documents at once while still judging each one against the query individually.

### Evaluating search: mean average precision
Evaluating a search system needs three ingredients: a text archive, a set of test queries, and relevance judgments marking which documents answer which query. The book builds up **mean average precision (MAP)** step by step. Precision at a given rank position counts how many relevant documents appear in the top results up to that position, divided by the position number. Average precision scores a single query by looking only at the positions of its relevant documents, rewarding a system that places relevant results higher, not merely one that retrieves them somewhere in the list. Mean average precision then averages this average-precision score across every query in the test suite, producing one number to compare systems by. The book flags, as a light aside, that calling the same number both "mean" and "average" is an aesthetic choice: "average average precision" would describe the actual computation just as accurately. A related metric, normalized discounted cumulative gain (nDCG), extends this to non-binary relevance, where one document can be more relevant than another rather than only relevant or not.

### Retrieval-augmented generation (RAG)
RAG answers the hallucination problem directly: users ask LLMs factual questions, and the models answer fluently but not always correctly. The book cites the original 2020 RAG paper and frames the pattern as search plus **grounded generation**: retrieve the most relevant documents for a question, then prompt the LLM to answer using only that retrieved context, so the retrieved text grounds the model in a specific domain or dataset rather than relying on what it memorized during pretraining. Production search engines, Perplexity, Microsoft Bing AI, and Google Gemini among them, now bake this pattern directly into search itself.

**Managed-API example.** Using Cohere's `co.chat` endpoint with a `documents` argument, the book retrieves the top result for "income generated" and passes it to the model, which answers "$677 million... $773 million with subsequent re-releases" and returns span-level citations marking exactly which words trace back to which retrieved document.

**Local-model example.** The book rebuilds the same flow with fully local, free components: a quantized Phi-3-mini GGUF model loaded through `llama-cpp-python` and LangChain's `LlamaCpp`, a `thenlper/gte-small` embedding model (a high-ranking small model on the MTEB leaderboard at the time of writing), a local FAISS vector store built with LangChain's `FAISS.from_texts`, a `PromptTemplate` that injects a `context` variable holding retrieved text next to the user's `question`, and finally LangChain's `RetrievalQA` chain wiring the retriever and the LLM together. This local setup loses Cohere's span-level citations and underperforms the larger managed model, but demonstrates the exact same retrieve-then-generate flow end to end, with no API key or cost.

**Advanced RAG techniques**, in increasing order of how much autonomy they hand to the LLM:
- **Query rewriting** turns a rambling, conversational user message into a clean search query before retrieval runs, for example compressing a long, meandering message about an essay topic down to "Where do dolphins live."
- **Multi-query RAG** splits one question that needs multiple pieces of information, for example "Compare Nvidia's 2020 vs. 2023 financial results," into separate queries per piece ("Nvidia 2020 financial results," "Nvidia 2023 financial results"), retrieving for each and combining the results before generation. A further refinement lets the query rewriter decide that no search is needed at all, when the model can already answer confidently.
- **Multi-hop RAG** handles questions where a later query depends on an earlier query's answer, for example first retrieving "largest car manufacturers 2023" to learn the names Toyota, Volkswagen, and Hyundai, then issuing a follow-up query per company about its EV lineup.
- **Query routing** sends different questions to different data sources, for example HR questions to an HR system like Notion, and customer questions to a CRM like Salesforce.
- **Agentic RAG** generalizes all of the above: the LLM decides what information it needs, which data sources (now treated as tools) can supply it, and in principle can write back to those tools, not only read from them. The book notes that only the largest managed models reliably handle this at the time of writing, and names Cohere's Command R+ as one that does, available as an open-weights model too.

### RAG evaluation
The book cites the 2023 paper "Evaluating verifiability in generative search engines," which scores generative search systems with human evaluation along four axes: **fluency** (is the text cohesive), **perceived utility** (is the answer actually helpful), **citation recall** (what fraction of factual statements have full citation support), and **citation precision** (what fraction of citations actually support the statement they are attached to). Since human evaluation does not scale, the book introduces **LLM-as-a-judge**, where a capable LLM scores generations automatically, and names the Ragas library, which also adds **faithfulness** (is the answer consistent with the retrieved context) and **answer relevance** (does the answer address the question asked) as further automated metrics.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter section |
|---|---|---|
| Dense retrieval | Search by embedding similarity between a query and an archive of documents | Semantic search overview |
| Reranking | A second-stage model that reorders a shortlist of candidates by relevance | Semantic search overview |
| RAG | Retrieval plus generation: an LLM answers using retrieved documents as context | Semantic search overview |
| Grounded generation | Prompting an LLM to answer using only the retrieved context provided to it | From Search to RAG |
| Chunking | Splitting a long document into smaller pieces, each with its own embedding | Chunking long texts |
| Hybrid search | Combining keyword search and dense retrieval to cover both exact phrases and meaning | Caveats of dense retrieval |
| Cross-encoder reranker (monoBERT) | A reranker that feeds the query and one candidate together, scoring relevance from 0 to 1 | Reranking |
| Mean average precision (MAP) | A search-quality metric averaging each query's average precision across a test suite | Retrieval Evaluation Metrics |
| nDCG | A ranking metric supporting graded, not just binary, relevance | Retrieval Evaluation Metrics |
| Query rewriting | Using an LLM to turn a verbose or conversational message into a clean search query | Advanced RAG Techniques |
| Multi-hop RAG | Running a chain of dependent retrieval steps, where a later query needs an earlier answer | Advanced RAG Techniques |
| Agentic RAG | Letting the LLM decide what to search, which source to use, and whether to search at all | Advanced RAG Techniques |
| LLM-as-a-judge | Using a capable LLM to automatically score generated answers along defined axes | RAG Evaluation |

## Explain it in plain words (the Feynman test)
Picture a library with millions of books and no card catalog by keyword. Instead, every book sits on a shelf next to books about similar topics. A librarian who understands your question, not just the words in it, walks you straight to the right shelf. That is **dense retrieval**. It finds books by what they mean, not by whether the exact words in your question appear on the cover.

Now picture that librarian pulling 20 books off that shelf, then skimming each one for a minute to put the single best match on top. That second step is **reranking**. It takes a rough shortlist and sorts it carefully.

Last step: instead of handing you the books and leaving, the librarian reads the most relevant pages out loud and answers your actual question, pointing to exactly which book and page support each sentence. That is **RAG**. It stops the librarian from guessing from memory, and it shows you the receipts.

## First-principles breakdown
The chapter's central claim: adding retrieval to an LLM reduces hallucination and improves factuality, by grounding generation in retrieved text rather than only in the model's training-time memory.

**Ground truths this depends on.** First, an LLM's parameters encode a lossy compression of its training data, not an exact lookup table. This means a fact that appears rarely in training data, or that changed after training, is more likely to get reconstructed incorrectly from that compressed representation. Second, placing the correct answer directly inside a model's context window makes that answer far easier for the model to reproduce accurately than asking it to recall the same fact from parametric memory, since in-context information faces no compression loss. Third, retrieval quality is a precondition, not a side detail: if the retrieved documents do not actually contain the answer, grounded generation has nothing correct to ground on, and the system can still state a wrong answer with apparent confidence.

**What is backed by evidence versus asserted as fact.** The claim that retrieval reduces hallucination, when the retrieved context is relevant, holds up well and is treated as settled by the field. The weaker, often implied claim, that adding RAG to any system makes it reliably factual, does not hold without qualification. The chapter's own local RAG example shows this directly: the model's answer included a plausible-sounding but speculative claim ("this shift might have contributed to wider audience reach") that the retrieved context never actually supported, demonstrating that an LLM can still generate ungrounded content even while nominally doing grounded generation.

**A hidden assumption worth flagging.** The chapter's RAG evaluation axes (citation recall, citation precision, faithfulness) implicitly assume a system can reliably tell which claims the model made are supported by retrieved text and which are not. This checking step is itself a hard, imperfect task, not a solved one. A model's citation can look well-formed and still misattribute a claim to the wrong passage, or quietly add an unsupported detail alongside a correctly grounded one.

**A boundary condition.** The dense retrieval versus keyword search comparison in this chapter works well on a small example because the right answer exists verbatim somewhere in the archive. RAG's whole grounding promise breaks down once the archive simply lacks the information a query asks for, a known failure mode this chapter's own caveats section raises for retrieval and that applies just as sharply to RAG's generation step.

## Visual representation

![Dense retrieval overview](../Hands-On%20Large%20Language%20Models/Images/Fig8-1-dense-retrieval-overview.png)
*Figure 8-1 (original figure from the book): dense retrieval takes a search query, consults an archive of texts, and outputs a set of relevant results.*

![Reranker overview](../Hands-On%20Large%20Language%20Models/Images/Fig8-2-reranker-overview.png)
*Figure 8-2 (original figure from the book): a reranker takes a search query and a collection of results, then reorders them by relevance.*

![Vector database pipeline](../Hands-On%20Large%20Language%20Models/Images/Fig8-6-vector-database-pipeline.png)
*Figure 8-6 (original figure from the book): an external knowledge base converts into a vector database, which can then answer queries.*

```mermaid
flowchart LR
    Q[Search query] --> E1[Embed query]
    KB[Knowledge base] --> CH[Chunk documents]
    CH --> E2[Embed each chunk]
    E2 --> VDB[(Vector database)]
    E1 --> NN[Nearest-neighbor search]
    VDB --> NN
    NN --> R[Top results]
```

![Rerank search pipeline](../Hands-On%20Large%20Language%20Models/Images/Fig8-14-rerank-search-pipeline.png)
*Figure 8-14 (original figure from the book): a reranker operates as a second stage in a search pipeline, reordering a shortlist of results.*

![Basic RAG pipeline](../Hands-On%20Large%20Language%20Models/Images/Fig8-24-basic-rag-pipeline.png)
*Figure 8-24 (original figure from the book): a basic RAG pipeline pairs a search step with a grounded generation step, with a data source feeding the retrieval step.*

```mermaid
flowchart LR
    U[User question] --> QR[Query rewriting]
    QR --> RET[Retrieval\ndense, keyword, or hybrid]
    DS[(Data source)] --> RET
    RET --> RR[Reranking]
    RR --> GG[Grounded generation]
    GG --> A[Answer with citations]
```

## Worked example: built directly in your vault
The vault now holds a runnable local version of this chapter's dense-retrieval, keyword-search, and reranking pipeline, at [Examples/ch8_dense_retrieval_and_rerank.py](../Hands-On%20Large%20Language%20Models/Examples/ch8_dense_retrieval_and_rerank.py). It swaps the book's Cohere API calls for free, local Hugging Face models (`thenlper/gte-small` for embeddings, `cross-encoder/ms-marco-MiniLM-L-6-v2` for reranking), so it runs with no API key. Comparing dense and keyword results on the same query confirms the same "semantic search finds a result with no shared keywords" effect the book demonstrates.

## Real-world implementation guide
1. Install `sentence-transformers`, `rank_bm25`, and `scikit-learn`. Run [ch8_dense_retrieval_and_rerank.py](../Hands-On%20Large%20Language%20Models/Examples/ch8_dense_retrieval_and_rerank.py) to confirm dense retrieval, keyword search, and reranking each return results on a small text archive.
2. Swap in your own short text archive, 10 to 20 sentences on a topic you know well, and run the same query through both dense retrieval and keyword search. Confirm for yourself where the two methods disagree.
3. Add a grounded-generation step on top: pass your dense-retrieval results and the original question to a local or API-based LLM, and check whether its answer stays inside what the retrieved text actually supports.
4. Before building a production RAG system, pick a chunking policy deliberately. Match the chunk size to how your real queries ask questions, a single fact, or a question spanning several sentences, rather than defaulting to one sentence per chunk.
5. If you plan to evaluate a RAG system, write down your test queries and their relevance judgments before building the system, not after. Mean average precision and the citation-based RAG metrics both require this test suite to exist.

- [ ] Ran the chapter's dense retrieval, keyword search, and reranking example locally
- [ ] Compared dense and keyword search results on a query with no shared keywords with the correct answer
- [ ] Built a grounded-generation step and checked its answer against the retrieved context

## What the source does not tell you: community perspective (2026)
- **RAG's hallucination-reduction benefit held up, but evaluation itself turned out to be the harder problem.** By 2026, the field treats RAG's directional benefit as well established: it reduces hallucination and factual-error rates relative to closed-book generation, when the retrieval corpus actually contains relevant evidence, and this result reproduces across independent benchmarks and model families. The open problem shifted to measuring faithfulness correctly. A 2026 critique argues that common metrics score an ungrounded lucky guess the same as a properly grounded answer, and score a confident fabrication the same as an honest "I do not know," and proposes "knowledge-gap canaries" as a fix. Separately, a peer review of a RAGTruth-based hallucination detector found serious judge-reliability problems, pairwise agreement (Cohen's kappa) as low as 0.072 between different LLM judges, and absolute hallucination rates differing by up to a factor of nine depending on which LLM did the judging. This sharpens the chapter's own, lighter framing of LLM-as-a-judge as simply a scaling solution. The judge itself needs its own evaluation. (See [Springer, "Disentangling Faithfulness Hallucinations in Retrieval-Augmented Generation"](https://link.springer.com/article/10.1007/s10994-026-07121-y) and [arXiv, "Detecting and Repairing Hallucinations in Retrieval-Augmented Generation"](https://arxiv.org/pdf/2608.29307).)
- **New multi-agent approaches target "hallucination on hallucination."** VOTE-RAG (ICASSP 2026) runs retrieval voting, multiple agents generating diverse queries in parallel, and response voting, multiple agents independently answering with a majority vote deciding the final output, to catch cases where the retrieval step itself, not just the generation step, introduces an error. This extends past what the chapter's agentic RAG section describes, since it adds redundancy and disagreement-detection rather than giving one agent more autonomy. (See [arXiv, "Mitigating Hallucination on Hallucination in RAG via Ensemble Voting"](https://arxiv.org/html/2603.27253v2).)

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The one idea from this chapter worth carrying forward into any future RAG work: retrieval quality is the real bottleneck, not the generation step. Before tuning prompts or swapping LLMs, confirm your retrieval step actually surfaces the right documents for your real queries.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above. Self-generated recall is the strongest retention technique, stronger than rereading or highlighting.

## Practical / actionable takeaways
- [ ] State the three categories from memory: dense retrieval, reranking, RAG, and how they chain together in a pipeline.
- [ ] Explain mean average precision well enough to compute it by hand on a small, three-query example.
- [ ] Set up a working local RAG pipeline. Done, see [Examples/ch8_dense_retrieval_and_rerank.py](../Hands-On%20Large%20Language%20Models/Examples/ch8_dense_retrieval_and_rerank.py).
- [ ] Know the difference between citation recall and citation precision well enough to explain it without the book's wording.

## Questions / things to decide for your own vault
- If you build a RAG system against your own Obsidian notes later, decide your chunking policy up front: per note, per section, or per paragraph, with or without overlap.

## Practice
- Exercises: [[Chapter 8 - Exercises]], Answers: [[Chapter 8 - Exercises - Answers]]
- Quiz: [[Chapter 8 - Quiz]], Answers: [[Chapter 8 - Quiz - Answers]]
- First-principles assignments: [[Chapter 8 - First-Principles Assignments]], Answers: [[Chapter 8 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck fragment, tagged `#flashcards/hands-on-llm/ch8`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [Springer: Disentangling Faithfulness Hallucinations in Retrieval-Augmented Generation](https://link.springer.com/article/10.1007/s10994-026-07121-y)
- [arXiv: Detecting and Repairing Hallucinations in Retrieval-Augmented Generation](https://arxiv.org/pdf/2608.29307)
- [arXiv: Mitigating Hallucination on Hallucination in RAG via Ensemble Voting](https://arxiv.org/html/2603.27253v2)

## Footnotes
Full chapter reference list, using the book's own numbering:
- Patrick Lewis et al. (2020), "Retrieval-augmented generation for knowledge-intensive NLP tasks," NeurIPS 33, 9459 to 9474
- Nelson F. Liu, Tianyi Zhang, and Percy Liang (2023), "Evaluating verifiability in generative search engines," arXiv:2304.09848

## Claude's pick: what matters most
- Hybrid search, combining dense retrieval and keyword search, matters more in practice than the chapter's clean separation suggests. Real systems rarely pick only one.
- Mean average precision is worth learning by hand-calculation once, since every later evaluation metric in this space builds on the same precision-at-k idea.
- The agentic RAG section is the clearest bridge in the whole book toward agent-based LLM systems. Expect this idea to resurface heavily in later chapters and in the field at large.

## Related
- Previous: [[Chapter 7 - Advanced Text Generation Techniques and Tools]]
- Next: [[Chapter 9 - Multimodal Large Language Models]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
