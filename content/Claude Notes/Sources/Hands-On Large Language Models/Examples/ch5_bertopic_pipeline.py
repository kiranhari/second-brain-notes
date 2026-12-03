"""
Chapter 5 worked example: the embed, reduce, cluster, c-TF-IDF pipeline on a tiny inline sample.
Needs: pip install bertopic umap-learn hdbscan sentence-transformers
shortcut: a 20-document sample is too small for a tuned HDBSCAN config, so min_cluster_size=2 here
          only to get a runnable demo. Real use needs a dataset of at least a few hundred documents.
"""
from bertopic import BERTopic
from hdbscan import HDBSCAN
from sentence_transformers import SentenceTransformer
from umap import UMAP

docs = [
    "Attention lets a model focus on the most relevant input tokens.",
    "Self-attention attends to every position in a sequence at once.",
    "The Transformer removed recurrence and trained in parallel.",
    "BERT is an encoder-only model trained with masked language modeling.",
    "GPT is a decoder-only model trained to generate text one token at a time.",
    "Clustering groups documents by meaning with no labels at all.",
    "UMAP reduces high-dimensional embeddings to a lower-dimensional space.",
    "HDBSCAN finds clusters without a fixed cluster count and marks outliers.",
    "BERTopic represents each cluster as a topic using c-TF-IDF.",
    "KeyBERTInspired reranks topic keywords by embedding similarity.",
    "A quarterback threw the winning touchdown pass in overtime.",
    "The home team won the championship after a dramatic final play.",
    "The soccer match ended in a penalty shootout after extra time.",
    "A marathon runner set a new world record this year.",
    "The basketball team traded their star player before the season.",
]

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = embedding_model.encode(docs, show_progress_bar=False)

umap_model = UMAP(n_components=2, min_dist=0.0, metric="cosine", random_state=42)
hdbscan_model = HDBSCAN(min_cluster_size=2, metric="euclidean", cluster_selection_method="eom")

topic_model = BERTopic(embedding_model=embedding_model, umap_model=umap_model, hdbscan_model=hdbscan_model)
topics, _ = topic_model.fit_transform(docs, embeddings)

if __name__ == "__main__":
    info = topic_model.get_topic_info()
    print(info)
    real_topics = [t for t in set(topics) if t != -1]
    assert len(real_topics) >= 1, "expected at least one real topic, got only outliers"
    print("Topic 0 keywords:", topic_model.get_topic(real_topics[0]))
