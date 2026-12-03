"""
Chapter 4 worked example: classify Rotten Tomatoes reviews by embedding them, then
training a plain logistic regression on top of the frozen embeddings.
Requires: pip install datasets sentence-transformers scikit-learn
shortcut: runs on CPU, slower than the GPU path in the book, fine for a one-off check.
"""
from datasets import load_dataset
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

data = load_dataset("rotten_tomatoes")
model = SentenceTransformer("sentence-transformers/all-mpnet-base-v2")

if __name__ == "__main__":
    train_embeddings = model.encode(data["train"]["text"], show_progress_bar=True)
    test_embeddings = model.encode(data["test"]["text"], show_progress_bar=True)

    clf = LogisticRegression(random_state=42)
    clf.fit(train_embeddings, data["train"]["label"])

    y_pred = clf.predict(test_embeddings)
    print(classification_report(data["test"]["label"], y_pred, target_names=["Negative Review", "Positive Review"]))
    assert len(y_pred) == len(data["test"]["label"])
