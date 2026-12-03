"""
Chapter 8 worked example: dense retrieval plus keyword search plus reranking,
over a small local text archive. No API key needed. This uses local, free
models instead of the book's Cohere API calls, to keep the example runnable
without a paid key.
Requires: pip install sentence-transformers rank_bm25 scikit-learn numpy
shortcut: brute-force NumPy search instead of FAISS, fine under a few thousand chunks.
"""
import numpy as np
from sentence_transformers import SentenceTransformer, CrossEncoder
from rank_bm25 import BM25Okapi

TEXTS = [
    "Interstellar is a 2014 epic science fiction film directed by Christopher Nolan",
    "It stars Matthew McConaughey, Anne Hathaway, and Jessica Chastain",
    "The film follows a group of astronauts who travel through a wormhole near Saturn",
    "Kip Thorne was a scientific consultant and wrote a tie-in book, The Science of Interstellar",
    "It has received praise from many astronomers for its scientific accuracy",
    "The film had a worldwide gross of over $677 million",
]


def dense_retrieval(query, top_k=3):
    model = SentenceTransformer("thenlper/gte-small")
    doc_embeds = model.encode(TEXTS, normalize_embeddings=True)
    query_embed = model.encode([query], normalize_embeddings=True)
    scores = doc_embeds @ query_embed[0]
    top_idx = np.argsort(-scores)[:top_k]
    return [(TEXTS[i], float(scores[i])) for i in top_idx]


def keyword_search(query, top_k=3):
    tokenized_corpus = [t.lower().split() for t in TEXTS]
    bm25 = BM25Okapi(tokenized_corpus)
    scores = bm25.get_scores(query.lower().split())
    top_idx = np.argsort(-scores)[:top_k]
    return [(TEXTS[i], float(scores[i])) for i in top_idx]


def rerank(query, candidates, top_k=3):
    reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
    pairs = [[query, text] for text, _ in candidates]
    scores = reranker.predict(pairs)
    ranked = sorted(zip(candidates, scores), key=lambda x: -x[1])
    return [(text, float(score)) for (text, _), score in ranked[:top_k]]


if __name__ == "__main__":
    query = "how precise was the science"
    dense_results = dense_retrieval(query)
    keyword_results = keyword_search(query)
    reranked = rerank(query, keyword_results)
    print("Dense retrieval:", dense_results[0][0])
    print("Keyword search:", keyword_results[0][0])
    print("Reranked:", reranked[0][0])
    assert len(dense_results) == 3 and len(reranked) <= 3
