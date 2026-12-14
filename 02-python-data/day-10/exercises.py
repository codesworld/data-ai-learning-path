"""Day 10 exercises — write your own solutions with NumPy.

Replace each `raise NotImplementedError` with your code, then run:

    python exercises.py
"""
import numpy as np


# E01: Return (shape, ndim, dtype name), e.g. ((2, 3), 2, "int64").
def describe(arr):
    raise NotImplementedError


# E02: Sum of squares of a 1-D array — first with a Python for loop, then with
# a single vectorised NumPy expression (no loop, no comprehension).
def sum_of_squares_loop(x):
    raise NotImplementedError


def sum_of_squares_vectorised(x):
    raise NotImplementedError


# E03: Return a new float array where each column has mean 0 and standard
# deviation 1 (use np.std's default, population std). Do not modify X.
def standardise_columns(X):
    raise NotImplementedError


# E04: Dot product with a Python loop (no np.dot, @, or np.sum).
# Raise ValueError if the lengths differ.
def dot_loop(a, b):
    raise NotImplementedError


# E05: Length of a vector: square root of the sum of squares.
def l2_norm(v):
    raise NotImplementedError


# E06: Cosine similarity of two vectors. Raise ValueError if either has length 0.
def cosine_similarity(a, b):
    raise NotImplementedError


# E07: Return the shape of A @ B for 2-D shapes, without creating arrays.
# Raise ValueError when the inner dimensions differ.
def matmul_shape(a_shape, b_shape):
    raise NotImplementedError


# E08: Q has shape (q, d) — q query vectors; D has shape (n, d) — n document vectors.
# Return the (q, n) matrix of dot products: entry [i, j] scores query i against document j.
def score_all(Q, D):
    raise NotImplementedError


# E09: Numerically stable softmax of a 1-D array of scores, after dividing the
# scores by temperature. Must not overflow for scores like [1000, 1001].
def softmax(z, temperature=1.0):
    raise NotImplementedError


# E10: Probability-weighted average of values. Raise ValueError if any probability
# is negative or the probabilities do not sum to 1 (within 1e-9).
def expected_value(values, probs):
    raise NotImplementedError


# E11: Estimate f'(x) with the central difference (f(x + h) - f(x - h)) / (2h).
def numerical_derivative(f, x, h=1e-5):
    raise NotImplementedError


# E12: Start at x0 and take `steps` steps of x = x - lr * f_prime(x). Return x.
def gradient_descent_1d(f_prime, x0, lr, steps):
    raise NotImplementedError


# E13: Indices of the k highest scores, highest first. Equal scores keep
# ascending index order. k larger than len(scores) returns all indices.
def top_k_indices(scores, k):
    raise NotImplementedError


# E14: Given 1-D arrays col (length n) and row (length m), return the (n, m) array
# with result[i, j] = col[i] + row[j], using broadcasting (no loops).
def outer_sum(col, row):
    raise NotImplementedError


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
