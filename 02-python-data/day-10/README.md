# Day 10 — NumPy and math intuition for AI

## Status

**Not started.** Materials are prepared; no exercise has been run or checked.

## Goal

Work with NumPy arrays — shapes, broadcasting, vectorisation — and build intuition for the handful of math ideas that every later AI topic uses: vectors and similarity (embeddings, retrieval), matrix multiplication (every neural network layer), probability and softmax (how an LLM picks the next token), and derivatives and gradient descent (how models learn).

No proofs. The aim is to *see* what each operation does and compute it in code.

## Prerequisites

- [Day 08](../day-08/README.md) and [Day 09](../day-09/README.md).
- NumPy installed (`pip install numpy`, already in [requirements.txt](../../requirements.txt); preinstalled in Colab).

## Estimated time

One study week (~10 h): ~3 h reading, ~3 h video (3Blue1Brown, see Resources), ~4 h exercises.

## Learning objectives

After this you can…
- Create arrays, read their `shape`/`dtype`, index and slice them, and predict broadcasting results.
- Replace a Python loop with a vectorised expression and check that both agree.
- Explain the dot product, vector length (L2 norm) and cosine similarity, and why cosine ignores length.
- Predict the shape of a matrix product and read `A @ B.T` as "every row of A against every row of B".
- Turn scores into probabilities with a numerically stable softmax and compute an expected value.
- Explain a derivative as a slope, estimate one numerically, and use it in gradient descent.

## Workflow

1. Read the concepts below; watch the 3Blue1Brown videos listed in Resources alongside them.
2. Run [00-warmup.py](00-warmup.py).
3. Solve [exercises.py](exercises.py); run `python exercises.py` to see PASS / FAIL / TODO from [checks.py](checks.py).
4. Compare with [reference_solutions.py](reference_solutions.py) only after an attempt.
5. Record results and the *Explain* answers in [notes.md](notes.md).
6. Then do the [similarity mini project](../mini-project-similarity/README.md).

## Concepts

### 1. Arrays, shape and dtype

A NumPy array is a grid of numbers of **one type** stored contiguously, so operations run in compiled code instead of a Python loop.

```python
import numpy as np
v = np.array([1.0, 2.0, 3.0])        # shape (3,)    — a vector
M = np.array([[1, 2, 3], [4, 5, 6]]) # shape (2, 3)  — 2 rows, 3 columns
M.shape, M.ndim, M.dtype             # (2, 3), 2, int64
M[0], M[:, 1], M[1, 2]               # first row, second column, one value
M.sum(axis=0)                        # sum down the rows -> one value per column, shape (3,)
```

`axis=0` collapses rows (result per column); `axis=1` collapses columns (result per row). Most shape bugs in ML are an axis mix-up — print `.shape` constantly.

### 2. Vectorisation and broadcasting

```python
x = np.arange(1_000_000)
total = (x ** 2).sum()      # no Python loop
```

**Broadcasting** lets arrays of different shapes combine. Shapes are compared from the right; each pair of dimensions must be equal or one of them must be 1, and size-1 dimensions are stretched.

| Left | Right | Result |
|---|---|---|
| `(3, 4)` | `(4,)` | `(3, 4)` — the row is added to every row |
| `(3, 1)` | `(1, 4)` | `(3, 4)` — an "outer" combination |
| `(3, 4)` | `(3,)` | error — the last dimensions 4 and 3 differ |

Standardising columns is one broadcast: `(X - X.mean(axis=0)) / X.std(axis=0)`.

### 3. Vectors: direction and length

Think of a vector as an arrow from the origin. An **embedding** is a vector (often 384–3072 numbers) produced by a model so that texts with similar meaning point in similar directions.

- **Length (L2 norm):** ‖a‖ = √(a₁² + a₂² + …) → `np.linalg.norm(a)`.
- **Dot product:** a · b = a₁b₁ + a₂b₂ + … → `a @ b`. It is large when the vectors point the same way *and* are long.
- **Cosine similarity** removes the length effect:

```math
\cos(\theta) = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
```

It ranges from −1 (opposite) through 0 (unrelated, at right angles) to 1 (same direction). `[1, 2]` and `[10, 20]` have cosine 1: same direction, different length. That is why retrieval usually ranks by cosine — a long document should not win just because its vector is long.

If vectors are already normalised to length 1, the dot product *is* the cosine. Many vector databases rely on this.

### 4. Matrix multiplication = many dot products

For `A` of shape `(n, d)` and `B` of shape `(d, m)`, `A @ B` has shape `(n, m)`, and entry `[i, j]` is the dot product of row `i` of `A` with column `j` of `B`. The inner dimensions must match: `(n, d) @ (d, m)`.

Two patterns you will meet constantly:
- **Query against a corpus:** `Q` holds q query embeddings `(q, d)`, `D` holds n document embeddings `(n, d)`. `Q @ D.T` has shape `(q, n)`: every query scored against every document in one operation.
- **A neural-network layer:** `outputs = inputs @ W + b`. Attention in transformers starts with `Q @ K.T` — the same pattern.

### 5. Probability and softmax

A probability distribution is a list of non-negative numbers that sum to 1. An LLM outputs a raw score (a *logit*) for every token in its vocabulary; **softmax** turns scores into a distribution:

```math
\mathrm{softmax}(z)_i = \frac{e^{z_i}}{\sum_j e^{z_j}}
```

Bigger scores get exponentially more probability. `np.exp(1000)` overflows to `inf`, so subtract the maximum first: `softmax(z) == softmax(z - z.max())` mathematically, and the stable version never overflows. **Temperature** divides the scores before softmax: low temperature sharpens the distribution (more deterministic answers), high temperature flattens it.

The **expected value** is the probability-weighted average: Σ pᵢ·xᵢ → `probs @ values`.

### 6. Derivatives and gradient descent

The derivative f′(x) is the **slope** of f at x: how much f changes for a tiny change in x. You can estimate it without calculus using the central difference:

```math
f'(x) \approx \frac{f(x + h) - f(x - h)}{2h}
```

**Gradient descent** minimises a function by repeatedly stepping *against* the slope: `x = x - learning_rate * f_prime(x)`. If the slope is positive, moving left goes downhill. Too large a learning rate overshoots and diverges; too small takes forever. Training a neural network is this loop over millions of parameters at once, with the slope (the *gradient*) computed by backpropagation — you will build that in the AI track's Phase 5.

### 7. Top-k

Retrieval returns the k highest-scoring documents. `np.argsort(-scores)[:k]` gives their indices; add `kind="stable"` so equal scores keep their original order — the same deterministic tie-breaking idea as Day 08's `top_n`.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | `describe(arr)`: `(shape, ndim, dtype name)` | Works for 1-D and 2-D arrays |
| 02 | `sum_of_squares_loop(x)` and `sum_of_squares_vectorised(x)` | Both agree; vectorised uses no Python loop |
| 03 | `standardise_columns(X)`: zero mean, unit std per column | Column means ≈ 0, stds ≈ 1; input unchanged |
| 04 | `dot_loop(a, b)`: dot product without NumPy helpers | Equals `a @ b`; `ValueError` on length mismatch |
| 05 | `l2_norm(v)` | `[3, 4]` → 5 |
| 06 | `cosine_similarity(a, b)` | Same direction → 1, orthogonal → 0, opposite → −1; `ValueError` for a zero vector |
| 07 | `matmul_shape(a_shape, b_shape)`: result shape without computing | `ValueError` when inner dimensions differ |
| 08 | `score_all(Q, D)`: every query against every document | Shape `(q, n)`; equals per-pair dot products |
| 09 | `softmax(z, temperature)`: stable softmax | Sums to 1; handles `[1000, 1001]`; lower temperature is sharper |
| 10 | `expected_value(values, probs)` | `ValueError` if probabilities are negative or do not sum to 1 |
| 11 | `numerical_derivative(f, x, h)`: central difference | x² at 3 → ≈ 6 |
| 12 | `gradient_descent_1d(f_prime, x0, lr, steps)` | (x − 4)² from 0 converges near 4 |
| 13 | `top_k_indices(scores, k)`: indices of the k highest, ties by index | Deterministic order on ties |
| 14 | `outer_sum(col, row)`: broadcast `(n,)` and `(m,)` to `(n, m)` | `result[i, j] == col[i] + row[j]` |

*Explain* questions for notes.md: why does cosine similarity ignore vector length, and when is that what you want? What does the shape `(q, n)` of `Q @ D.T` mean? Why subtract the maximum inside softmax? What happens in gradient descent when the learning rate is too large?

## Stretch

Time E02's two versions with `timeit` for 10⁶ elements and record the ratio. Then run `gradient_descent_1d` on (x − 4)² with learning rates 0.1, 0.9 and 1.1, and describe the three behaviours.

## Important pitfalls

- `a * b` is element-wise; `a @ b` is the dot/matrix product.
- Integer arrays stay integer: `np.array([1, 2]) / 2` is float, but in-place `arr //= 2` truncates. Use floats for maths.
- A shape `(n,)` vector is neither a row nor a column; use `v[:, None]` or `v.reshape(-1, 1)` when you need `(n, 1)`.
- Slicing returns a **view**: changing `X[0]` changes `X`. Use `.copy()` when you need independence.
- Compare floats with `np.allclose`, never `==`.

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Video | [3Blue1Brown – Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab), chapters 1–4 and 9 (vectors, linear combinations, matrices, matrix multiplication, dot products) | Geometric intuition | Core |
| Official documentation | [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html) | Arrays, shape, indexing | Core |
| Official documentation | [NumPy broadcasting](https://numpy.org/doc/stable/user/basics.broadcasting.html) | Broadcasting rules | Core |
| Book | [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/), NumPy chapter | Worked NumPy examples | Further |
| Video | 3Blue1Brown – *Essence of Calculus*, chapters 1–2 | Derivatives as slopes | Further |

## Done when

- [ ] All fourteen exercises attempted; `python exercises.py` reports 14 passed.
- [ ] *Explain* questions answered in notes.md.
- [ ] Stretch timings and learning-rate observations recorded (optional).
- [ ] Able to explain cosine similarity, `Q @ D.T`, softmax and gradient descent without notes.
