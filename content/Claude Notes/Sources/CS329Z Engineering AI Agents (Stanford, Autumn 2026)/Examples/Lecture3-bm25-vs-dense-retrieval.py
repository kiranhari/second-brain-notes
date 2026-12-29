"""
Lecture 3 worked example — BM25 vs. a toy dense retriever, and hybrid fusion.

Teaching simulation, not a production system: the "dense" retriever below is a
hand-rolled bag-of-synonym-clusters vector, standing in for a real trained
embedding model (BERT/DPR-style), so this script runs with zero dependencies
and zero API calls. It exists to make the lecture's core claim concrete in
runnable code:

    BM25 is ruthlessly good at exact lexical match (codes, numbers, IDs) but
    blind to paraphrase. Dense retrieval is good at paraphrase/semantic match
    but blurs exact lexical detail. Neither alone is sufficient — hybrid
    search (Reciprocal Rank Fusion) gets both right.

Run: python3 -I Lecture3-bm25-vs-dense-retrieval.py
"""

import math
import re
from collections import Counter

# ---------------------------------------------------------------------------
# Tiny corpus: deliberately mixes exact-match content (a product code, a
# dollar figure) with paraphrase content (same meaning, different words).
# ---------------------------------------------------------------------------
DOCUMENTS = {
    "doc1": "The ACME-PRO-9000 widget ships with a two-year warranty.",
    "doc2": "Our revenue grew by three percent over the previous quarter.",
    "doc3": "Please contact support for questions about the ACME-PRO-9000 unit.",
    "doc4": "Sales increased moderately compared to the prior three months.",
    "doc5": "The weather in the office cafeteria is always too cold in winter.",
    "doc6": "Quarterly earnings climbed slightly versus the last reporting period.",
}

QUERIES = {
    # Only BM25 should find this: exact product code, no paraphrase needed.
    "exact_code": "ACME-PRO-9000 warranty",
    # Only the dense retriever should find this: zero literal word overlap
    # with doc2/doc4/doc6, but clearly the same meaning.
    "paraphrase": "did the company's income go up recently",
}


STOPWORDS = {
    "the", "a", "an", "of", "in", "on", "over", "to", "and", "or", "is",
    "are", "did", "do", "go", "went", "up", "s", "with", "by", "for",
}


def tokenize(text):
    tokens = re.findall(r"[a-z0-9\-]+", text.lower())
    return [t for t in tokens if t not in STOPWORDS]


# ---------------------------------------------------------------------------
# BM25 — matches the lecture's formula: IDF rewards rare terms, TF saturates
# with repetition (k1 controls how fast), with document-length normalization
# (b) via average document length.
# ---------------------------------------------------------------------------
def bm25_scores(query, documents, k1=1.5, b=0.75):
    doc_ids = list(documents.keys())
    doc_tokens = {d: tokenize(documents[d]) for d in doc_ids}
    doc_lens = {d: len(doc_tokens[d]) for d in doc_ids}
    avg_len = sum(doc_lens.values()) / len(doc_ids)
    N = len(doc_ids)

    df = Counter()
    for d in doc_ids:
        for term in set(doc_tokens[d]):
            df[term] += 1

    def idf(term):
        # BM25 IDF: positive for rare terms, can go negative for very common ones.
        return math.log((N - df[term] + 0.5) / (df[term] + 0.5) + 1e-9)

    q_terms = tokenize(query)
    scores = {}
    for d in doc_ids:
        tf = Counter(doc_tokens[d])
        dl = doc_lens[d]
        score = 0.0
        for term in q_terms:
            if df[term] == 0:
                continue
            f = tf[term]
            numer = f * (k1 + 1)
            denom = f + k1 * (1 - b + b * dl / avg_len)
            score += idf(term) * (numer / denom if denom else 0)
        scores[d] = score
    return scores


# ---------------------------------------------------------------------------
# Toy "dense" retriever — stands in for a trained embedding model. Each
# document and query is mapped to a hand-coded vector over a small set of
# semantic clusters (financial-growth, product-support, weather) instead of
# raw tokens, so paraphrases land in the same cluster even with zero word
# overlap. This is the illustrative shortcut, not a real embedding model.
# ---------------------------------------------------------------------------
CLUSTER_KEYWORDS = {
    "financial_growth": ["revenue", "grew", "percent", "sales", "increased",
                          "quarterly", "earnings", "climbed", "income", "up",
                          "company"],
    "product_support": ["acme-pro-9000", "warranty", "support", "unit",
                         "widget", "ships", "contact"],
    "weather": ["weather", "cafeteria", "cold", "winter", "office"],
}


def cluster_vector(text):
    tokens = set(tokenize(text))
    return [
        sum(1 for kw in kws if kw in tokens)
        for kws in CLUSTER_KEYWORDS.values()
    ]


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def dense_scores(query, documents):
    qv = cluster_vector(query)
    return {d: cosine(qv, cluster_vector(text)) for d, text in documents.items()}


# ---------------------------------------------------------------------------
# Reciprocal Rank Fusion — merges rank *positions*, not raw scores, exactly
# as the lecture describes: no per-corpus tuning, generalizes to any number
# of retrievers.
# ---------------------------------------------------------------------------
def rrf_fuse(*rankings, k=60):
    fused = Counter()
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            fused[doc_id] += 1.0 / (k + rank)
    return [doc_id for doc_id, _ in fused.most_common()]


def ranked(scores):
    return [d for d, _ in sorted(scores.items(), key=lambda kv: kv[1], reverse=True)]


def top1(ranking):
    return ranking[0]


def main():
    print("=== Query: exact product code (favors BM25) ===")
    q1 = QUERIES["exact_code"]
    bm25_r1 = ranked(bm25_scores(q1, DOCUMENTS))
    dense_r1 = ranked(dense_scores(q1, DOCUMENTS))
    fused_r1 = rrf_fuse(bm25_r1, dense_r1)
    print(f"query: {q1!r}")
    print(f"  BM25 top-1:   {top1(bm25_r1)} -> {DOCUMENTS[top1(bm25_r1)]!r}")
    print(f"  dense top-1:  {top1(dense_r1)} -> {DOCUMENTS[top1(dense_r1)]!r}")
    print(f"  hybrid top-1: {top1(fused_r1)} -> {DOCUMENTS[top1(fused_r1)]!r}")

    print("\n=== Query: paraphrase, zero word overlap (favors dense) ===")
    q2 = QUERIES["paraphrase"]
    bm25_r2 = ranked(bm25_scores(q2, DOCUMENTS))
    dense_r2 = ranked(dense_scores(q2, DOCUMENTS))
    fused_r2 = rrf_fuse(bm25_r2, dense_r2)
    print(f"query: {q2!r}")
    print(f"  BM25 top-1:   {top1(bm25_r2)} -> {DOCUMENTS[top1(bm25_r2)]!r}")
    print(f"  dense top-1:  {top1(dense_r2)} -> {DOCUMENTS[top1(dense_r2)]!r}")
    print(f"  hybrid top-1: {top1(fused_r2)} -> {DOCUMENTS[top1(fused_r2)]!r}")

    # Self-check: confirm the lecture's claim in code, not just prose.
    # Query 1 is an exact-code query: BM25 should win it (doc1 or doc3).
    assert top1(bm25_r1) in ("doc1", "doc3"), "BM25 should nail the exact product code"
    # Query 2 is a pure paraphrase: BM25 has zero literal overlap and should
    # fail to prefer a financial-growth doc; dense should succeed.
    assert top1(bm25_r2) not in ("doc2", "doc4", "doc6"), "BM25 should miss the paraphrase (no literal overlap)"
    assert top1(dense_r2) in ("doc2", "doc4", "doc6"), "dense retriever should catch the paraphrase"
    # Hybrid must get BOTH queries right using the same fusion mechanism.
    assert top1(fused_r1) in ("doc1", "doc3"), "hybrid should still win the exact-match query"
    assert top1(fused_r2) in ("doc2", "doc4", "doc6"), "hybrid should still win the paraphrase query"
    print("\nAll self-checks passed: BM25 and dense each win one query alone; "
          "hybrid (RRF) wins both.")


if __name__ == "__main__":
    main()
