"""Self-checks for Day 08. Do not edit; run exercises.py instead."""

CHECKS = []


def check(func):
    CHECKS.append(func)
    return func


@check
def e01(m):
    got = m.describe_types([1, 2.0, "a", True, None, [1], (1,), {"k": 1}, {1}])
    assert got == ["int", "float", "str", "bool", "NoneType", "list", "tuple", "dict", "set"], got


@check
def e02(m):
    assert m.floats_equal(0.1 + 0.2, 0.3), "0.1 + 0.2 should equal 0.3 within tolerance"
    assert not m.floats_equal(1.0, 1.1), "1.0 and 1.1 are not equal"
    assert m.floats_equal(1.0, 1.05, tol=0.1), "tol argument ignored"


@check
def e03(m):
    assert m.count_words("Fee, fee! Term.") == {"fee": 2, "term": 1}
    assert m.count_words("Sözleşme ŞART şart") == {"sözleşme": 1, "şart": 2}
    assert m.count_words("") == {}
    assert m.count_words("clause 12.3") == {"clause": 1, "12": 1, "3": 1}


@check
def e04(m):
    counts = {"law": 2, "fee": 3, "act": 2, "term": 1}
    assert m.top_n(counts, 3) == [("fee", 3), ("act", 2), ("law", 2)], m.top_n(counts, 3)
    assert len(m.top_n(counts, 10)) == 4
    assert m.top_n({}, 2) == []


@check
def e05(m):
    assert m.unique_in_order([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert m.unique_in_order(["b", "a", "b"]) == ["b", "a"]
    assert m.unique_in_order([]) == []


@check
def e06(m):
    assert m.flatten([[1, 2], [], [3]]) == [1, 2, 3]
    assert m.flatten([]) == []
    assert m.flatten([["a"], ["b", "c"]]) == ["a", "b", "c"]


@check
def e07(m):
    assert m.invert_dict({"c": 1, "b": 2, "a": 1}) == {1: ["a", "c"], 2: ["b"]}
    assert m.invert_dict({}) == {}


@check
def e08(m):
    got = m.group_by_first_letter(["Term", "fee", "tax", "", "Fine"])
    assert got == {"t": ["Term", "tax"], "f": ["fee", "Fine"]}, got


@check
def e09(m):
    assert m.safe_divide(10, 4) == 2.5
    assert m.safe_divide(1, 0) is None
    result = m.safe_divide(0, 5)
    assert result == 0 and result is not None, "0 / 5 is 0.0, not None"


@check
def e10(m):
    assert m.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert m.chunk([], 3) == []
    assert m.chunk([1, 2], 5) == [[1, 2]]
    try:
        m.chunk([1], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("size 0 should raise ValueError")


@check
def e11(m):
    items = list(range(1, 11))
    assert m.chunk_with_overlap(items, 4, 1) == [[1, 2, 3, 4], [4, 5, 6, 7], [7, 8, 9, 10]]
    assert m.chunk_with_overlap(items, 4, 0) == [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10]]
    assert m.chunk_with_overlap([1, 2, 3], 5, 2) == [[1, 2, 3]]
    assert m.chunk_with_overlap([], 3, 1) == []
    for size, overlap in [(0, 0), (3, 3), (3, -1)]:
        try:
            m.chunk_with_overlap(items, size, overlap)
        except ValueError:
            continue
        raise AssertionError(f"size={size}, overlap={overlap} should raise ValueError")


@check
def e12(m):
    first = m.append_item("a")
    second = m.append_item("b")
    assert first == ["a"] and second == ["b"], "calls without items share one list"
    existing = ["x"]
    assert m.append_item("y", existing) is existing and existing == ["x", "y"]


@check
def e13(m):
    original = [[1, 2], [3, 4]]
    copied = m.deep_copy_matrix(original)
    copied[0][0] = 99
    assert original == [[1, 2], [3, 4]], "the copy shares an inner list with the original"
    assert copied == [[99, 2], [3, 4]]


@check
def e14(m):
    a, b = {"fee": 1, "term": 2}, {"fee": 3, "law": 1}
    assert m.merge_counts(a, b) == {"fee": 4, "term": 2, "law": 1}
    assert a == {"fee": 1, "term": 2} and b == {"fee": 3, "law": 1}, "inputs were modified"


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
