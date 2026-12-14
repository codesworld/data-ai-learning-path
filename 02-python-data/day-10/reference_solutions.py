"""Reference examples for Day 10 — not evidence of completed learning.

Try exercises.py first. Run `python reference_solutions.py` to see these pass the same checks.
"""
import numpy as np


# E01
def describe(arr):
    return arr.shape, arr.ndim, arr.dtype.name


# E02: the vectorised version runs in compiled code; expect it to be far faster.
def sum_of_squares_loop(x):
    total = 0.0
    for value in x:
        total += value * value
    return total


def sum_of_squares_vectorised(x):
    return float(np.sum(x ** 2))


# E03: mean and std have shape (columns,), so they broadcast across every row.
def standardise_columns(X):
    X = np.asarray(X, dtype=float)
    return (X - X.mean(axis=0)) / X.std(axis=0)


# E04: zip pairs the elements; the length check makes zip's silent truncation impossible.
def dot_loop(a, b):
    if len(a) != len(b):
        raise ValueError("vectors must have the same length")
    total = 0.0
    for x, y in zip(a, b):
        total += x * y
    return total


# E05: equivalent to np.linalg.norm(v).
def l2_norm(v):
    return float(np.sqrt(v @ v))


# E06: divide the dot product by both lengths, so only the direction matters.
def cosine_similarity(a, b):
    na, nb = l2_norm(a), l2_norm(b)
    if na == 0 or nb == 0:
        raise ValueError("cosine similarity is undefined for a zero vector")
    return float(a @ b / (na * nb))


# E07: (n, d) @ (d, m) -> (n, m).
def matmul_shape(a_shape, b_shape):
    (n, d1), (d2, m) = a_shape, b_shape
    if d1 != d2:
        raise ValueError(f"inner dimensions differ: {d1} vs {d2}")
    return (n, m)


# E08: (q, d) @ (d, n) -> (q, n); D.T turns documents into columns.
def score_all(Q, D):
    return Q @ D.T


# E09: subtracting the max leaves the result unchanged but keeps exp() <= 1.
def softmax(z, temperature=1.0):
    scaled = np.asarray(z, dtype=float) / temperature
    shifted = np.exp(scaled - scaled.max())
    return shifted / shifted.sum()


# E10: validate the distribution before using it.
def expected_value(values, probs):
    probs = np.asarray(probs, dtype=float)
    if (probs < 0).any() or not np.isclose(probs.sum(), 1.0, atol=1e-9):
        raise ValueError("probabilities must be non-negative and sum to 1")
    return float(probs @ values)


# E11: the central difference is more accurate than (f(x + h) - f(x)) / h.
def numerical_derivative(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


# E12: step against the slope.
def gradient_descent_1d(f_prime, x0, lr, steps):
    x = x0
    for _ in range(steps):
        x = x - lr * f_prime(x)
    return x


# E13: sort by negative score with a stable sort, so ties keep index order.
def top_k_indices(scores, k):
    return np.argsort(-np.asarray(scores), kind="stable")[:k]


# E14: (n, 1) + (1, m) broadcasts to (n, m).
def outer_sum(col, row):
    return col[:, None] + row[None, :]


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
