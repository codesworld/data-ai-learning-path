"""Reference examples for Day 13 — not evidence of completed learning.

Try exercises.py first. Run `python reference_solutions.py` to see these pass the same checks.
"""
import math

import numpy as np

Z_VALUES = {0.90: 1.645, 0.95: 1.96, 0.99: 2.576}


# E01: np.percentile uses linear interpolation by default.
def describe_robust(x):
    q1, median, q3 = np.percentile(x, [25, 50, 75])
    return {"mean": float(np.mean(x)), "median": float(median), "std": float(np.std(x, ddof=1)),
            "q1": float(q1), "q3": float(q3), "iqr": float(q3 - q1)}


# E02
def iqr_outliers(x, k=1.5):
    q1, q3 = np.percentile(x, [25, 75])
    iqr = q3 - q1
    return (x < q1 - k * iqr) | (x > q3 + k * iqr)


# E03
def standard_error(x):
    if len(x) < 2:
        raise ValueError("need at least 2 values")
    return float(np.std(x, ddof=1) / np.sqrt(len(x)))


# E04
def normal_ci(x, confidence=0.95):
    if confidence not in Z_VALUES:
        raise ValueError(f"confidence must be one of {sorted(Z_VALUES)}")
    centre, half = float(np.mean(x)), Z_VALUES[confidence] * standard_error(x)
    return centre - half, centre + half


# E05: one (n_boot, n) index matrix draws every resample at once.
def bootstrap_ci(x, stat=np.mean, n_boot=2000, confidence=0.95, seed=0):
    rng = np.random.default_rng(seed)
    x = np.asarray(x)
    samples = x[rng.integers(0, len(x), size=(n_boot, len(x)))]
    stats = np.array([stat(row) for row in samples])
    tail = (1 - confidence) / 2 * 100
    low, high = np.percentile(stats, [tail, 100 - tail])
    return float(low), float(high)


# E06
def sampling_means(population, n, reps=2000, seed=0):
    rng = np.random.default_rng(seed)
    return rng.choice(population, size=(reps, n), replace=True).mean(axis=1)


# E07: under the null the labels are exchangeable, so shuffling them simulates "no effect".
def permutation_test(a, b, n_perm=5000, seed=0):
    rng = np.random.default_rng(seed)
    pooled = np.concatenate([a, b])
    observed = abs(np.mean(b) - np.mean(a))
    count = 0
    for _ in range(n_perm):
        shuffled = rng.permutation(pooled)
        diff = abs(shuffled[len(a):].mean() - shuffled[:len(a)].mean())
        count += diff >= observed
    return (count + 1) / (n_perm + 1)


# E08
def cohens_d(a, b):
    na, nb = len(a), len(b)
    pooled = math.sqrt(((na - 1) * np.var(a, ddof=1) + (nb - 1) * np.var(b, ddof=1)) / (na + nb - 2))
    return float((np.mean(b) - np.mean(a)) / pooled)


# E09: bootstrap the per-item differences, keeping each item's pair together.
def paired_bootstrap_ci(a, b, n_boot=2000, confidence=0.95, seed=0):
    if len(a) != len(b):
        raise ValueError("paired samples must have the same length")
    diffs = np.asarray(b) - np.asarray(a)
    return bootstrap_ci(diffs, stat=np.mean, n_boot=n_boot, confidence=confidence, seed=seed)


# E10
def wilson_interval(successes, n, z=1.96):
    p = successes / n
    denom = 1 + z ** 2 / n
    centre = (p + z ** 2 / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z ** 2 / (4 * n ** 2)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


# E11
def sample_size_for_proportion(p, margin, z=1.96):
    return int(math.ceil(z ** 2 * p * (1 - p) / margin ** 2))


# E12: covariance of the deviations divided by the product of their lengths.
def pearson_r(x, y):
    dx, dy = np.asarray(x) - np.mean(x), np.asarray(y) - np.mean(y)
    denom = math.sqrt((dx @ dx) * (dy @ dy))
    if denom == 0:
        raise ValueError("correlation is undefined for a constant input")
    return float(dx @ dy / denom)


# E13
def bonferroni(p_values, alpha=0.05):
    threshold = alpha / len(p_values)
    return [p < threshold for p in p_values]


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
