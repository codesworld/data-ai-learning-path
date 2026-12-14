"""Self-checks for Day 10. Do not edit; run exercises.py instead."""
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


@check
def e01(m):
    assert m.describe(np.zeros((2, 3), dtype=np.int64)) == ((2, 3), 2, "int64")
    assert m.describe(np.array([1.5, 2.5])) == ((2,), 1, "float64")


@check
def e02(m):
    x = np.arange(1, 101, dtype=np.float64)
    expected = 338350.0
    assert close(m.sum_of_squares_loop(x), expected), "loop version is wrong"
    assert close(m.sum_of_squares_vectorised(x), expected), "vectorised version is wrong"
    source = inspect.getsource(m.sum_of_squares_vectorised)
    assert " for " not in source and "while" not in source, "vectorised version should not loop"


@check
def e03(m):
    X = np.array([[1.0, 10.0], [2.0, 20.0], [3.0, 60.0]])
    before = X.copy()
    Z = m.standardise_columns(X)
    assert Z.shape == X.shape
    assert close(Z.mean(axis=0), [0, 0]), "column means should be 0"
    assert close(Z.std(axis=0), [1, 1]), "column stds should be 1"
    assert np.array_equal(X, before), "X was modified"


@check
def e04(m):
    a, b = np.array([1.0, 2.0, 3.0]), np.array([4.0, -5.0, 6.0])
    assert close(m.dot_loop(a, b), 12.0)
    expect_error(ValueError, m.dot_loop, a, np.array([1.0]), message="length mismatch should raise ValueError")
    source = inspect.getsource(m.dot_loop)
    assert "@" not in source and "np.dot" not in source and "np.sum" not in source, "use a loop"


@check
def e05(m):
    assert close(m.l2_norm(np.array([3.0, 4.0])), 5.0)
    assert close(m.l2_norm(np.zeros(3)), 0.0)


@check
def e06(m):
    a = np.array([1.0, 2.0])
    assert close(m.cosine_similarity(a, 10 * a), 1.0), "same direction should give 1"
    assert close(m.cosine_similarity(np.array([1.0, 0.0]), np.array([0.0, 5.0])), 0.0), "orthogonal should give 0"
    assert close(m.cosine_similarity(a, -a), -1.0), "opposite should give -1"
    expect_error(ValueError, m.cosine_similarity, a, np.zeros(2), message="zero vector should raise ValueError")


@check
def e07(m):
    assert m.matmul_shape((2, 5), (5, 7)) == (2, 7)
    assert m.matmul_shape((1, 3), (3, 1)) == (1, 1)
    expect_error(ValueError, m.matmul_shape, (2, 5), (7, 5), message="inner dimensions 5 and 7 differ")


@check
def e08(m):
    rng = np.random.default_rng(0)
    Q, D = rng.normal(size=(2, 4)), rng.normal(size=(5, 4))
    S = m.score_all(Q, D)
    assert S.shape == (2, 5), f"expected shape (2, 5), got {S.shape}"
    assert close(S[1, 3], Q[1] @ D[3]), "entry [1, 3] should be query 1 against document 3"


@check
def e09(m):
    p = m.softmax(np.array([2.0, 1.0, 0.1]))
    assert close(p.sum(), 1.0) and (p > 0).all(), "probabilities should be positive and sum to 1"
    assert p[0] > p[1] > p[2], "bigger score should get bigger probability"
    big = m.softmax(np.array([1000.0, 1001.0]))
    assert np.isfinite(big).all() and close(big, [0.26894142, 0.73105858]), "unstable for large scores"
    scores = np.array([2.0, 1.0])
    cold, normal, hot = m.softmax(scores, 0.5), m.softmax(scores), m.softmax(scores, 2.0)
    assert cold[0] > normal[0] > hot[0], "lower temperature should be sharper"


@check
def e10(m):
    assert close(m.expected_value(np.array([1.0, 2.0, 3.0]), np.array([0.2, 0.3, 0.5])), 2.3)
    expect_error(ValueError, m.expected_value, np.array([1.0, 2.0]), np.array([0.5, 0.6]), message="probabilities must sum to 1")
    expect_error(ValueError, m.expected_value, np.array([1.0, 2.0]), np.array([1.5, -0.5]), message="negative probability")


@check
def e11(m):
    assert close(m.numerical_derivative(lambda x: x ** 2, 3.0), 6.0, tol=1e-4)
    assert close(m.numerical_derivative(np.sin, 0.0), 1.0, tol=1e-4)


@check
def e12(m):
    x = m.gradient_descent_1d(lambda x: 2 * (x - 4), x0=0.0, lr=0.1, steps=100)
    assert close(x, 4.0, tol=1e-3), f"expected ~4, got {x}"
    assert close(m.gradient_descent_1d(lambda x: 2 * (x - 4), 0.0, 0.1, 0), 0.0), "0 steps should return x0"


@check
def e13(m):
    scores = np.array([0.2, 0.9, 0.5, 0.9, 0.1])
    assert list(m.top_k_indices(scores, 3)) == [1, 3, 2], list(m.top_k_indices(scores, 3))
    assert list(m.top_k_indices(scores, 10)) == [1, 3, 2, 0, 4]


@check
def e14(m):
    result = m.outer_sum(np.array([1, 2, 3]), np.array([10, 20]))
    assert result.shape == (3, 2)
    assert np.array_equal(result, [[11, 21], [12, 22], [13, 23]])
    source = inspect.getsource(m.outer_sum)
    assert " for " not in source, "use broadcasting, not a loop"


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
