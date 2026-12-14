"""Self-checks for Day 13. Do not edit; run exercises.py instead."""
import inspect

import numpy as np

CHECKS = []


def check(func):
    CHECKS.append(func)
    return func


def expect_error(error_type, func, *args, message=""):
    try:
        func(*args)
    except error_type:
        return
    raise AssertionError(message or f"expected {error_type.__name__}")


def close(a, b, tol=1e-6):
    return np.allclose(a, b, atol=tol)


DATA = np.array([2.0, 4.0, 4.0, 5.0, 7.0, 9.0, 11.0, 40.0])


@check
def e01(m):
    d = m.describe_robust(DATA)
    assert set(d) == {"mean", "median", "std", "q1", "q3", "iqr"}, sorted(d)
    assert close(d["mean"], 10.25) and close(d["median"], 6.0)
    assert close(d["std"], np.std(DATA, ddof=1)), "use the sample std (ddof=1)"
    assert close(d["q1"], 4.0) and close(d["q3"], 9.5) and close(d["iqr"], 5.5)


@check
def e02(m):
    mask = m.iqr_outliers(DATA)
    assert mask.dtype == bool and list(np.flatnonzero(mask)) == [7], list(np.flatnonzero(mask))
    assert m.iqr_outliers(DATA, k=10).sum() == 0


@check
def e03(m):
    assert close(m.standard_error(np.array([1.0, 2.0, 3.0, 4.0])), np.std([1, 2, 3, 4], ddof=1) / 2)
    expect_error(ValueError, m.standard_error, np.array([1.0]), message="one value should raise ValueError")


@check
def e04(m):
    x = np.arange(1.0, 101.0)
    low, high = m.normal_ci(x)
    se = np.std(x, ddof=1) / 10
    assert close(low, 50.5 - 1.96 * se) and close(high, 50.5 + 1.96 * se)
    w90 = np.subtract(*m.normal_ci(x, 0.90)[::-1])
    w99 = np.subtract(*m.normal_ci(x, 0.99)[::-1])
    assert w90 < high - low < w99, "higher confidence should give a wider interval"
    expect_error(ValueError, m.normal_ci, x, 0.8, message="unsupported confidence should raise ValueError")


@check
def e05(m):
    x = np.random.default_rng(1).normal(50, 10, size=400)
    first = m.bootstrap_ci(x, seed=3)
    assert first == m.bootstrap_ci(x, seed=3), "same seed should give the same interval"
    low, high = first
    assert low < x.mean() < high
    nlow, nhigh = m.normal_ci(x)
    assert abs(low - nlow) < 0.3 and abs(high - nhigh) < 0.3, "bootstrap CI for the mean should be close to the normal CI"
    mlow, mhigh = m.bootstrap_ci(x, stat=np.median, seed=3)
    assert mlow < np.median(x) < mhigh


@check
def e06(m):
    population = np.random.default_rng(7).lognormal(2.3, 0.5, size=50_000)
    means = m.sampling_means(population, n=100, reps=3000, seed=0)
    assert means.shape == (3000,)
    predicted = population.std() / 10
    assert abs(means.std() - predicted) / predicted < 0.08, (means.std(), predicted)
    assert abs(means.mean() - population.mean()) < 0.1


@check
def e07(m):
    rng = np.random.default_rng(5)
    a, b = rng.normal(0, 1, 60), rng.normal(1, 1, 60)
    assert m.permutation_test(a, b, n_perm=2000, seed=0) < 0.01, "clearly different groups should give a small p"
    same = rng.normal(0, 1, 80)
    p_same = m.permutation_test(same[:40], same[40:], n_perm=2000, seed=0)
    assert p_same > 0.05, f"groups from the same distribution gave p={p_same}"
    p = m.permutation_test(a, b, n_perm=99, seed=0)
    assert 1 / 100 <= p <= 1, "p should be (count + 1) / (n_perm + 1), so never below 1 / (n_perm + 1)"


@check
def e08(m):
    a, b = np.array([1.0, 2.0, 3.0]), np.array([3.0, 4.0, 5.0])
    assert close(m.cohens_d(a, b), 2.0)
    assert close(m.cohens_d(b, a), -2.0), "sign should follow b - a"


@check
def e09(m):
    rng = np.random.default_rng(11)
    a = rng.uniform(0.5, 0.9, 50)
    b = a + 0.03 + rng.normal(0, 0.01, 50)
    low, high = m.paired_bootstrap_ci(a, b, seed=0)
    assert 0 < low < 0.03 < high, (low, high)
    assert m.paired_bootstrap_ci(a, a, seed=0) == (0.0, 0.0)
    expect_error(ValueError, m.paired_bootstrap_ci, a, b[:-1], message="different lengths should raise ValueError")


@check
def e10(m):
    low, high = m.wilson_interval(45, 50)
    assert close(low, 0.7864, 1e-3) and close(high, 0.9565, 1e-3), (low, high)
    low, high = m.wilson_interval(0, 10)
    assert close(low, 0.0) and 0 < high < 0.35, (low, high)


@check
def e11(m):
    assert m.sample_size_for_proportion(0.5, 0.05) == 385
    assert m.sample_size_for_proportion(0.9, 0.05) == 139
    assert isinstance(m.sample_size_for_proportion(0.5, 0.1), int)


@check
def e12(m):
    rng = np.random.default_rng(2)
    x = rng.normal(size=200)
    y = 0.6 * x + rng.normal(size=200)
    assert close(m.pearson_r(x, y), np.corrcoef(x, y)[0, 1])
    assert close(m.pearson_r(x, -2 * x), -1.0)
    expect_error(ValueError, m.pearson_r, x, np.ones(200), message="constant input should raise ValueError")
    assert "corrcoef" not in inspect.getsource(m.pearson_r), "compute it yourself"


@check
def e13(m):
    assert m.bonferroni([0.001, 0.02, 0.04, 0.3]) == [True, False, False, False]
    assert m.bonferroni([0.01], alpha=0.05) == [True]


def run(module):
    passed = failed = todo = 0
    for func in CHECKS:
        name = func.__name__.upper()
        try:
            func(module)
        except NotImplementedError:
            todo += 1
            print(f"{name}  TODO")
        except AssertionError as error:
            failed += 1
            print(f"{name}  FAIL  {error}")
        except Exception as error:  # report any crash as a failure, keep going
            failed += 1
            print(f"{name}  ERROR {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"{name}  PASS")
    print(f"\n{passed} passed, {failed} failed, {todo} not attempted (of {len(CHECKS)})")
    return failed == 0 and todo == 0
