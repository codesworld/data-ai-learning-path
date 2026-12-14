"""Reference examples for Day 09 — not evidence of completed learning.

Try exercises.py first. Run `python reference_solutions.py` to see these pass the same checks.
"""
import csv
import functools
import json
import re
from dataclasses import dataclass, field
from pathlib import Path


# E01: str.split() with no argument splits on any whitespace run and drops empties.
def normalize_whitespace(text):
    return " ".join(text.split())


# E02: fullmatch forces the whole line to fit the pattern.
CLAUSE_PATTERN = re.compile(r"(\d+(?:\.\d+)*)\s+([^:]+):\s*(.*)")


def parse_clause(line):
    match = CLAUSE_PATTERN.fullmatch(line.strip())
    if match is None:
        raise ValueError(f"not a clause line: {line!r}")
    number, title, text = match.groups()
    return {"number": number, "title": title.strip(), "text": text}


# E03: default_factory gives each instance its own list; enumerate(start=1) gives page numbers.
@dataclass
class Document:
    doc_id: str
    title: str
    pages: list = field(default_factory=list)

    def page_count(self):
        return len(self.pages)

    def find(self, term):
        term = term.lower()
        return [number for number, page in enumerate(self.pages, start=1) if term in page.lower()]


# E04: validate before formatting; the caller learns about a bad citation immediately.
def cite(doc, page):
    if not 1 <= page <= doc.page_count():
        raise IndexError(f"{doc.doc_id} has no page {page}")
    return f"{doc.title}, p. {page}"


# E05: ensure_ascii=False keeps "ş" instead of "ş".
def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


# E06: newline="" lets the csv module handle line endings and quoted fields.
def read_csv_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# E07: glob order is not guaranteed, so sort; path.stem drops the extension.
def load_documents(folder):
    documents = []
    for path in sorted(Path(folder).glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        title = text.split("\n", 1)[0]
        documents.append(Document(path.stem, title, text.split("\f")))
    return documents


# E08: keep the last error and re-raise it with a bare `raise` from inside the loop.
def retry(func, attempts):
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except Exception:
            if attempt == attempts:
                raise


# E09: a domain-specific error is easier to catch precisely than a generic one.
class EmptyDocumentError(ValueError):
    pass


def validate_document(doc):
    if not any(page.strip() for page in doc.pages):
        raise EmptyDocumentError(f"document {doc.doc_id!r} has no text")
    return doc


# E10: build one batch at a time; never materialise the whole iterable.
def batched(iterable, n):
    if n < 1:
        raise ValueError("n must be at least 1")
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == n:
            yield batch
            batch = []
    if batch:
        yield batch


# E11: each step's output is the next step's input.
def apply_pipeline(text, steps):
    for step in steps:
        text = step(text)
    return text


# E12: the counter lives on the wrapper function object.
def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
