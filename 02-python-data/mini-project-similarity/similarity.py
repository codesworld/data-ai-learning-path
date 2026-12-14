"""Clause similarity search with NumPy — mini project starter.

Fill in each function, then run `python similarity.py` and `python test_similarity.py`.
"""
import json
from pathlib import Path

import numpy as np

DATA_PATH = Path(__file__).with_name("clauses.json")


# Task 1: return (ids, titles, X) where X is an (n, 5) float array of the vectors.
def load_clauses(path=DATA_PATH):
    raise NotImplementedError


# Task 2: divide every row by its L2 norm. Raise ValueError if a row is all zeros.
def normalise_rows(X):
    raise NotImplementedError


# Task 3: (n, n) cosine similarity matrix, vectorised (no Python loops).
def similarity_matrix(X):
    raise NotImplementedError


# Task 4: the same matrix computed with two nested Python loops.
def similarity_matrix_loop(X):
    raise NotImplementedError


# Task 5: (i, j, score) of the most similar distinct pair, with i < j.
# Ignore the diagonal. On ties, return the smallest (i, j).
def most_similar_pair(S):
    raise NotImplementedError


# Task 6: top-k (index, score) pairs by cosine similarity between query and each
# row of X, highest first; equal scores keep ascending index order.
def search(query, X, k=3):
    raise NotImplementedError


# Task 7: print the similarity table (rounded to 2 decimals, labelled by clause id),
# the most similar pair with titles, and the top 3 results for your query vector.
def main():
    raise NotImplementedError


if __name__ == "__main__":
    main()
