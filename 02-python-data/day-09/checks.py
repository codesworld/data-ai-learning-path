"""Self-checks for Day 09. Do not edit; run exercises.py instead."""
import itertools
import tempfile
from pathlib import Path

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


@check
def e01(m):
    assert m.normalize_whitespace("  Either \t party\n\nmay  ") == "Either party may"
    assert m.normalize_whitespace("") == ""


@check
def e02(m):
    got = m.parse_clause("12.3 Termination: Either party may terminate.")
    assert got == {"number": "12.3", "title": "Termination", "text": "Either party may terminate."}, got
    assert m.parse_clause("7 Fees: Net 30.")["number"] == "7"
    expect_error(ValueError, m.parse_clause, "Termination without a number", message="no number should raise ValueError")
    expect_error(ValueError, m.parse_clause, "4.1 No colon here", message="missing colon should raise ValueError")


@check
def e03(m):
    doc = m.Document("nda", "NDA", ["Confidential information...", "Term and termination", "CONFIDENTIAL annex"])
    assert doc.page_count() == 3
    assert doc.find("confidential") == [1, 3], doc.find("confidential")
    assert doc.find("missing") == []
    a, b = m.Document("a", "A"), m.Document("b", "B")
    a.pages.append("x")
    assert b.pages == [], "pages list is shared between instances"


@check
def e04(m):
    doc = m.Document("nda", "Mutual NDA", ["p1", "p2", "p3"])
    assert m.cite(doc, 3) == "Mutual NDA, p. 3"
    expect_error(IndexError, m.cite, doc, 0, message="page 0 should raise IndexError")
    expect_error(IndexError, m.cite, doc, 4, message="page past the end should raise IndexError")


@check
def e05(m):
    obj = {"başlık": "Gizlilik Sözleşmesi", "sayfalar": [1, 2]}
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "doc.json"
        m.write_json(path, obj)
        raw = path.read_bytes().decode("utf-8")
        assert "Sözleşmesi" in raw, "non-ASCII characters were escaped; use ensure_ascii=False"
        assert "\n  " in raw, "output is not indented by 2"
        assert m.read_json(path) == obj


@check
def e06(m):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "clauses.csv"
        path.write_text('id,title,text\n1,Fees,"Net 30, in EUR"\n2,Term,12 months\n', encoding="utf-8")
        rows = m.read_csv_rows(path)
    assert rows == [
        {"id": "1", "title": "Fees", "text": "Net 30, in EUR"},
        {"id": "2", "title": "Term", "text": "12 months"},
    ], rows


@check
def e07(m):
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder)
        (base / "b_lease.txt").write_text("Lease\nPage one\fPage two", encoding="utf-8")
        (base / "a_nda.txt").write_text("NDA\nOnly page", encoding="utf-8")
        (base / "skip.md").write_text("not a txt file", encoding="utf-8")
        (base / "sub").mkdir()
        (base / "sub" / "c.txt").write_text("Nested\nignored", encoding="utf-8")
        docs = m.load_documents(base)
    assert [d.doc_id for d in docs] == ["a_nda", "b_lease"], [d.doc_id for d in docs]
    assert docs[1].title == "Lease" and docs[1].page_count() == 2
    assert docs[0].pages == ["NDA\nOnly page"]


@check
def e08(m):
    calls = {"n": 0}

    def flaky():
        calls["n"] += 1
        if calls["n"] < 3:
            raise TimeoutError("try again")
        return "ok"

    assert m.retry(flaky, 5) == "ok" and calls["n"] == 3, "should stop at the first success"
    calls["n"] = 0
    expect_error(TimeoutError, m.retry, flaky, 2, message="after 2 failures the last error should be re-raised")
    assert calls["n"] == 2, "func should be called exactly `attempts` times"
    expect_error(ValueError, m.retry, flaky, 0, message="attempts < 1 should raise ValueError")


@check
def e09(m):
    assert issubclass(m.EmptyDocumentError, ValueError)
    good = m.Document("ok", "OK", ["text"])
    assert m.validate_document(good) is good
    expect_error(m.EmptyDocumentError, m.validate_document, m.Document("e", "E"), message="no pages should raise")
    expect_error(m.EmptyDocumentError, m.validate_document, m.Document("b", "B", ["  ", "\n"]), message="blank pages should raise")


@check
def e10(m):
    assert list(m.batched([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(m.batched([], 3)) == []
    endless = m.batched(itertools.count(1), 3)
    assert next(endless) == [1, 2, 3] and next(endless) == [4, 5, 6], "must be lazy"
    expect_error(ValueError, lambda: list(m.batched([1], 0)), message="n < 1 should raise ValueError")


@check
def e11(m):
    assert m.apply_pipeline("  Hello World ", [str.strip, str.lower, lambda s: s.replace(" ", "-")]) == "hello-world"
    assert m.apply_pipeline("same", []) == "same"


@check
def e12(m):
    @m.count_calls
    def add(a, b=0):
        return a + b

    assert add.__name__ == "add", "use functools.wraps"
    assert add.calls == 0
    assert add(1, b=2) == 3 and add(5) == 5
    assert add.calls == 2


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
