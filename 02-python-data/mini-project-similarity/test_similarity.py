"""Checks for the similarity mini project.

Run `python test_similarity.py` (or `pytest test_similarity.py`). Do not edit.
"""
import numpy as np

import similarity as m


def test_load_clauses():
    ids, titles, X = m.load_clauses()
    assert len(ids) == len(titles) == 10
    assert ids[0] == "c01" and titles[6] == "Limitation of liability"
    assert X.shape == (10, 5) and X.dtype == np.float64


def test_normalise_rows():
    N = m.normalise_rows(np.array([[3.0, 4.0], [0.0, 2.0]]))
    assert np.allclose(N, [[0.6, 0.8], [0.0, 1.0]])
    try:
        m.normalise_rows(np.array([[1.0, 0.0], [0.0, 0.0]]))
    except ValueError:
        pass
    else:
        raise AssertionError("an all-zero row should raise ValueError")


def test_similarity_matrix():
    _, _, X = m.load_clauses()
    S = m.similarity_matrix(X)
    assert S.shape == (10, 10)
    assert np.allclose(np.diag(S), 1.0), "every clause is identical to itself"
    assert np.allclose(S, S.T), "similarity should be symmetric"
    assert np.allclose(S, m.similarity_matrix_loop(X)), "loop and vectorised versions disagree"


def test_most_similar_pair():
    S = np.array([[1.0, 0.2, 0.7], [0.2, 1.0, 0.7], [0.7, 0.7, 1.0]])
    assert m.most_similar_pair(S)[:2] == (0, 2), "ties should return the smallest (i, j)"
    _, _, X = m.load_clauses()
    i, j, score = m.most_similar_pair(m.similarity_matrix(X))
    assert (i, j) == (6, 7) and np.isclose(score, 0.97458318), (i, j, score)


def test_search():
    _, _, X = m.load_clauses()
    results = m.search(np.array([0.0, 1.0, 0.0, 0.0, 1.0]), X, k=3)
    assert [index for index, _ in results] == [2, 8, 3], results
    assert results[0][1] >= results[1][1] >= results[2][1]
    tie = m.search(np.array([1.0, 0.0]), np.array([[0.0, 1.0], [2.0, 0.0], [1.0, 0.0]]), k=2)
    assert [index for index, _ in tie] == [1, 2], "ties should keep ascending index order"


if __name__ == "__main__":
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_")]
    passed = failed = todo = 0
    for test in tests:
        try:
            test()
        except NotImplementedError:
            todo += 1
            print(f"{test.__name__}  TODO")
        except Exception as error:
            failed += 1
            print(f"{test.__name__}  FAIL  {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"{test.__name__}  PASS")
    print(f"\n{passed} passed, {failed} failed, {todo} not attempted (of {len(tests)})")
