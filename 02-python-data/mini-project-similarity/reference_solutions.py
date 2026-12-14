"""Reference implementation. Run this file after trying similarity.py."""
import json
from pathlib import Path
import numpy as np

DATA_PATH = Path(__file__).with_name("clauses.json")


def load_clauses(path=DATA_PATH):
    rows = json.loads(Path(path).read_text(encoding="utf8"))["clauses"]
    return ([r["id"] for r in rows], [r["title"] for r in rows],
            np.array([r["vector"] for r in rows], dtype=float))


def normalise_rows(X):
    X = np.asarray(X, dtype=float)
    lengths = np.linalg.norm(X, axis=1, keepdims=True)
    if np.any(lengths == 0):
        raise ValueError("A zero vector has no direction")
    return X / lengths


def similarity_matrix(X):
    unit = normalise_rows(X)
    return unit @ unit.T


def similarity_matrix_loop(X):
    unit = normalise_rows(X)
    return np.array([[a @ b for b in unit] for a in unit])


def most_similar_pair(S):
    i, j = np.triu_indices(len(S), k=1)
    if not len(i):
        raise ValueError("At least two rows are required")
    best = np.argmax(S[i, j])
    return int(i[best]), int(j[best]), float(S[i[best], j[best]])


def search(query, X, k=3):
    if k < 0:
        raise ValueError("k must be non-negative")
    scores = normalise_rows(X) @ normalise_rows(np.asarray(query)[None, :])[0]
    return [(int(i), float(scores[i])) for i in np.argsort(-scores, kind="stable")[:k]]


def main():
    ids, titles, X = load_clauses()
    scores = similarity_matrix(X)
    print("     ", *ids)
    for name, row in zip(ids, scores):
        print(name, *(f"{v:.2f}" for v in row))
    i, j, score = most_similar_pair(scores)
    print(titles[i], titles[j], score)
    for index, score in search([0, 1, 0, 0, 1], X):
        print(ids[index], titles[index], score)


if __name__ == "__main__":
    main()
