"""Day 13 exercises — statistics with NumPy, by simulation where possible.

Replace each `raise NotImplementedError` with your code, then run:

    python exercises.py

Use np.random.default_rng(seed) for every random step so results are reproducible.
"""
import math

import numpy as np

Z_VALUES = {0.90: 1.645, 0.95: 1.96, 0.99: 2.576}


# E01: Return a dict with keys "mean", "median", "std" (sample, ddof=1), "q1", "q3", "iqr".
def describe_robust(x):
    raise NotImplementedError


# E02: Boolean array, True where x < Q1 - k*IQR or x > Q3 + k*IQR.
def iqr_outliers(x, k=1.5):
    raise NotImplementedError


# E03: Standard error of the mean: sample std (ddof=1) / sqrt(n).
# Raise ValueError when x has fewer than 2 values.
def standard_error(x):
    raise NotImplementedError


# E04: (low, high) normal-approximation interval for the mean: mean ± z * SE, with z from
# Z_VALUES. Raise ValueError for a confidence level not in Z_VALUES.
def normal_ci(x, confidence=0.95):
    raise NotImplementedError


# E05: Percentile bootstrap interval for stat(x): resample x with replacement n_boot times
# (each resample the same size as x), compute stat on each, return the
# ((1 - confidence) / 2, (1 + confidence) / 2) percentiles as (low, high).
def bootstrap_ci(x, stat=np.mean, n_boot=2000, confidence=0.95, seed=0):
    raise NotImplementedError


# E06: Draw `reps` samples of size n (with replacement) from population and return the
# array of their means.
def sampling_means(population, n, reps=2000, seed=0):
    raise NotImplementedError


# E07: Two-sided permutation test for a difference in means between a and b.
# Pool the values, shuffle n_perm times, split into groups of the original sizes, and
# return p = (number of shuffles with |diff| >= |observed diff| + 1) / (n_perm + 1).
def permutation_test(a, b, n_perm=5000, seed=0):
    raise NotImplementedError


# E08: Cohen's d = (mean(b) - mean(a)) / pooled std, where
# pooled std = sqrt(((na - 1) * var_a + (nb - 1) * var_b) / (na + nb - 2)), var with ddof=1.
def cohens_d(a, b):
    raise NotImplementedError


# E09: a and b are scores of two systems on the same items. Bootstrap the mean of the
# paired differences (b - a): resample item indices with replacement. Return (low, high).
# Raise ValueError if a and b have different lengths.
def paired_bootstrap_ci(a, b, n_boot=2000, confidence=0.95, seed=0):
    raise NotImplementedError


# E10: Wilson score interval for a proportion, returned as (low, high):
#   centre = (p + z^2 / (2n)) / (1 + z^2 / n)
#   half   = z * sqrt(p(1 - p) / n + z^2 / (4n^2)) / (1 + z^2 / n)
# where p = successes / n.
def wilson_interval(successes, n, z=1.96):
    raise NotImplementedError


# E11: Smallest integer n with z^2 * p(1 - p) / margin^2 <= n.
def sample_size_for_proportion(p, margin, z=1.96):
    raise NotImplementedError


# E12: Pearson correlation computed from deviations from the mean (no np.corrcoef).
# Raise ValueError if x or y is constant.
def pearson_r(x, y):
    raise NotImplementedError


# E13: Bonferroni: return a list of booleans, True where p < alpha / number of tests.
def bonferroni(p_values, alpha=0.05):
    raise NotImplementedError


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
