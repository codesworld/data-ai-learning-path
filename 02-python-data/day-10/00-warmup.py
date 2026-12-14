"""Day 10 warm-up: run with `python 00-warmup.py`. Predict each shape and value first."""
import numpy as np

print("NumPy version:", np.__version__)

M = np.array([[1, 2, 3], [4, 5, 6]])
print("M.shape", M.shape, "| M.sum(axis=0)", M.sum(axis=0), "| M.sum(axis=1)", M.sum(axis=1))

# Broadcasting
print("M + [10, 20, 30] ->\n", M + np.array([10, 20, 30]))
print("column + row shape:", (np.ones((3, 1)) + np.ones((1, 4))).shape)

# Dot product, length, cosine
a, b = np.array([1.0, 2.0]), np.array([10.0, 20.0])
print("a @ b =", a @ b, "| |a| =", round(float(np.linalg.norm(a)), 3))
print("cosine(a, b) =", round(float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b))), 6), "(same direction)")

# Matrix product shapes
Q, D = np.ones((2, 5)), np.ones((7, 5))
print("Q @ D.T shape:", (Q @ D.T).shape)

# Softmax
z = np.array([2.0, 1.0, 0.1])
p = np.exp(z) / np.exp(z).sum()
print("softmax:", p.round(3), "sum:", p.sum())

# Slope of x^2 at 3, estimated numerically
f = lambda x: x ** 2
h = 1e-5
print("slope of x^2 at 3 ~", round((f(3 + h) - f(3 - h)) / (2 * h), 6))
