# Day 09 — Functions, classes, files and errors

## Status

**Not started.** Materials are prepared; no exercise has been run or checked.

## Goal

Structure Python code into functions, small classes and modules; read and write text, JSON and CSV safely; and handle errors on purpose. By the end you can load a folder of documents into objects and cite a page — a first step towards a document-QA pipeline.

## Prerequisites

- [Day 08](../day-08/README.md): types, collections, comprehensions.

## Estimated time

One study week (~10 h): ~3 h reading, ~2 h video, ~5 h exercises.

## Learning objectives

After this you can…
- Write functions with defaults, `*args`/`**kwargs`, type hints and docstrings, and pass functions as values.
- Model a record with a `dataclass` and add methods to it.
- Read and write files with `pathlib`, an explicit encoding and a `with` block; use the `json` and `csv` modules.
- Raise, catch and define exceptions, and know when *not* to catch one.
- Write a generator and a simple decorator, and explain `if __name__ == "__main__":`.

## Workflow

1. Read the concepts below and run [00-warmup.py](00-warmup.py).
2. Solve [exercises.py](exercises.py); run `python exercises.py` to see PASS / FAIL / TODO from [checks.py](checks.py).
3. Compare with [reference_solutions.py](reference_solutions.py) only after an attempt.
4. Record results and the *Explain* answers in [notes.md](notes.md).

The checks create temporary files and delete them afterwards; nothing is written into the repository.

## Concepts

### 1. Functions are values

```python
def normalize(text: str, lower: bool = True) -> str:
    """Collapse whitespace; optionally lowercase."""
    text = " ".join(text.split())
    return text.lower() if lower else text

steps = [str.strip, normalize]      # functions in a list
for step in steps:
    text = step(text)
```

- **Type hints** (`text: str -> str`) document intent and help editors; Python does not enforce them at runtime.
- `*args` collects extra positional arguments into a tuple, `**kwargs` extra keyword arguments into a dict.
- A function without `return` returns `None`.
- Passing functions around is how pipelines, retries and LLM "tools" are built later.

### 2. Classes and dataclasses

A class bundles data with the behaviour that uses it. For records, `@dataclass` writes `__init__`, `__repr__` and `__eq__` for you:

```python
from dataclasses import dataclass, field

@dataclass
class Document:
    doc_id: str
    title: str
    pages: list[str] = field(default_factory=list)   # not `= []`: same trap as Day 08 E12

    def page_count(self) -> int:
        return len(self.pages)
```

`self` is the instance the method was called on. Keep classes small; a module of plain functions is often enough.

### 3. Files: pathlib, encoding, `with`

```python
from pathlib import Path

path = Path("data") / "contract.txt"
text = path.read_text(encoding="utf-8")        # always say the encoding

with path.open("w", encoding="utf-8") as f:    # file closes even if an error happens
    f.write("Sözleşme\n")
```

On Windows the default encoding is often not UTF-8, so Turkish characters break without `encoding="utf-8"`. `Path.glob("*.txt")` lists files, but its order is not guaranteed — sort it.

- **JSON**: `json.dumps(obj, ensure_ascii=False, indent=2)` keeps `ş` readable; `json.loads` parses it back.
- **CSV**: use `csv.DictReader` / `csv.DictWriter` with `newline=""`; never split lines on commas yourself (quoted fields contain commas).

### 4. Exceptions

```python
try:
    value = int(raw)
except ValueError:
    value = None          # handle only what you expect
else:
    print("parsed")       # runs when no exception happened
finally:
    print("always runs")
```

- Catch **specific** exceptions. A bare `except:` hides bugs, including typos.
- `raise ValueError("clear message")` when input is invalid; it is better to fail loudly than return a wrong answer.
- Define your own exception for domain errors: `class EmptyDocumentError(ValueError): pass`.
- `raise` inside `except` re-raises the current error after logging or cleanup.

LLM APIs fail transiently (rate limits, timeouts), so **retry** logic (E08) is everyday code in AI engineering.

### 5. Generators

A function with `yield` returns a generator: it produces values lazily, one at a time, so a 2 GB file can be processed in small batches without loading it into memory.

```python
def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")
```

### 6. Decorators

A decorator takes a function and returns a new function that wraps it:

```python
import functools

def logged(func):
    @functools.wraps(func)            # keeps the original name and docstring
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        return func(*args, **kwargs)
    return wrapper
```

You will see decorators everywhere in AI frameworks (`@tool`, `@app.get`, `@pytest.fixture`).

### 7. Modules and `__main__`

Every `.py` file is a module. `import checks` runs `checks.py` once and gives you its names. Code under `if __name__ == "__main__":` runs only when the file is executed directly, not when it is imported — that is how `exercises.py` both defines functions and runs the checks.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | `normalize_whitespace(text)`: collapse runs of whitespace, strip ends | Tabs and newlines handled |
| 02 | `parse_clause(line)`: `"12.3 Termination: text"` → dict | `ValueError` on lines that do not match |
| 03 | `Document` dataclass with `page_count()` and `find(term)` → 1-based page numbers | Case-insensitive; pages list not shared between instances |
| 04 | `cite(doc, page)`: `"Title, p. 3"` | `IndexError` for page 0 or past the end |
| 05 | `write_json(path, obj)` and `read_json(path)` | Turkish characters round-trip and stay readable in the file |
| 06 | `read_csv_rows(path)`: list of dicts | Quoted commas parsed correctly |
| 07 | `load_documents(folder)`: each `*.txt` → `Document`, pages split on form feed `\f` | Sorted by file name; `doc_id` is the file stem |
| 08 | `retry(func, attempts)`: call until success, re-raise the last error | Stops at first success; `ValueError` if `attempts < 1` |
| 09 | `EmptyDocumentError` and `validate_document(doc)` | Raised for no pages or only blank pages |
| 10 | `batched(iterable, n)`: generator of lists of size n | Lazy: works on an endless iterator |
| 11 | `apply_pipeline(text, steps)`: apply functions in order | Empty pipeline returns text unchanged |
| 12 | `count_calls` decorator: records `wrapper.calls` | Name preserved via `functools.wraps` |

*Explain* questions for notes.md: why pass `encoding="utf-8"` explicitly? Why is a bare `except:` dangerous? What does `yield` change about memory use?

## Stretch

Add a `Document.from_file(path)` classmethod that reuses your `load_documents` logic, and a `retry` variant that waits `2 ** attempt` × 0.1 seconds between tries (exponential backoff).

## Important Python pitfalls

- Forgetting `encoding="utf-8"` — works on your machine, breaks on Windows or in CI.
- Opening CSV files without `newline=""` adds blank rows on Windows.
- `except Exception:` around a whole function hides the real bug; keep `try` blocks small.
- A generator can be consumed only once; a second loop over it yields nothing.
- Mutable class attributes are shared by all instances; use `field(default_factory=list)` in dataclasses.

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Official documentation | [Python Tutorial, sections 4.8, 7–9](https://docs.python.org/3/tutorial/) | Functions, files, errors, classes | Core |
| Official documentation | [pathlib](https://docs.python.org/3/library/pathlib.html) | Paths and file reading/writing | Core |
| Official documentation | [dataclasses](https://docs.python.org/3/library/dataclasses.html) | Record classes | Core |
| Official documentation | [json](https://docs.python.org/3/library/json.html) · [csv](https://docs.python.org/3/library/csv.html) | Data formats | Core |
| Official documentation | [functools.wraps](https://docs.python.org/3/library/functools.html#functools.wraps) | Decorators | Further |

## Done when

- [ ] All twelve exercises attempted; `python exercises.py` reports 12 passed.
- [ ] *Explain* questions answered in notes.md.
- [ ] Three observations and one corrected mistake documented.
- [ ] Able to explain `with`, specific exceptions, generators and `__main__` without notes.
