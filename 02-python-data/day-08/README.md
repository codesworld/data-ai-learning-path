# Day 08 — Python fundamentals

## Status

**Not started.** Materials are prepared; no exercise has been run or checked.

## Goal

Write correct, readable Python with the core types, collections, control flow and comprehensions — and know the pitfalls that later break data and AI code (float precision, mutability, aliasing, non-deterministic ordering).

## Prerequisites

- Python 3.10+ locally (see [setup](../../docs/setup.md)) or a Colab runtime.
- SQL Day 01 helps: several ideas (NULL vs `None`, DECIMAL vs FLOAT, deterministic tie-breakers) reappear here.

## Estimated time

One study week (~10 h): ~3 h reading this lesson and the official tutorial, ~2 h video, ~5 h exercises. Split it into as many sittings as you need.

## Learning objectives

After this you can…
- Name Python's core types, and explain mutability and why `==` and `is` differ.
- Choose between list, tuple, dict and set by the operation you need.
- Write loops, conditions and comprehensions, and sort with a key and a deterministic tie-breaker.
- Explain float imprecision, the mutable-default-argument bug, and shallow vs deep copies.
- Split a sequence into overlapping chunks — the same operation RAG pipelines use on documents.

## Workflow

1. Read the concepts below and run [00-warmup.py](00-warmup.py): `python 00-warmup.py`.
2. Solve [exercises.py](exercises.py) yourself. Replace each `raise NotImplementedError` with your code.
3. Run `python exercises.py` — it calls [checks.py](checks.py) and prints PASS / FAIL / TODO per exercise. Do not edit `checks.py`.
4. Compare with [reference_solutions.py](reference_solutions.py) only after an attempt.
5. Record results and answers to the *Explain* questions in [notes.md](notes.md); update [progress](../../PROGRESS.md) only after completion evidence exists.

In Colab, upload `exercises.py` and `checks.py` together and run `!python exercises.py`.

## Concepts

### 1. Everything is an object with a type

A variable is a **name bound to an object**, not a box holding a value. `x = [1, 2]; y = x` gives two names for *one* list, so `y.append(3)` changes what `x` shows too. This is called aliasing.

| Type | Example | Mutable? | Notes |
|---|---|---|---|
| `int` | `42` | No | Arbitrary precision — no overflow |
| `float` | `0.1` | No | Binary floating point, like SQL `FLOAT`: `0.1 + 0.2 != 0.3` |
| `str` | `"söz"` | No | Unicode text; `len("söz") == 3` |
| `bool` | `True` | No | A subclass of `int`: `True + True == 2` |
| `None` | `None` | No | "No value"; the closest thing to SQL `NULL`, but `None == None` is `True` |
| `list` | `[1, 2]` | Yes | Ordered, allows duplicates |
| `tuple` | `(1, 2)` | No | Ordered, fixed; can be a dict key |
| `dict` | `{"a": 1}` | Yes | Key → value; keeps insertion order (3.7+) |
| `set` | `{1, 2}` | Yes | Unique items, fast membership test, no order |

`==` compares **values**; `is` compares **identity** (same object). Use `is` only for `None`: `if x is None:`.

### 2. Floats are approximate

```python
0.1 + 0.2            # 0.30000000000000004
0.1 + 0.2 == 0.3     # False
import math
math.isclose(0.1 + 0.2, 0.3)  # True
```

Never compare floats with `==`. Compare within a tolerance, or use `decimal.Decimal` for money. This matters later: embedding similarities and model metrics are floats.

### 3. Choosing a collection

- Need order and duplicates → `list`.
- Need fast "is it in there?" or de-duplication → `set` (`x in s` is O(1) on average; `x in list` is O(n)).
- Need lookup by key, counting or grouping → `dict` (and `collections.Counter`, `defaultdict`).
- Need an immutable record or a dict key made of several values → `tuple`.

### 4. Control flow and truthiness

Empty containers, `0`, `""` and `None` are *falsy*; everything else is truthy. `if items:` means "if the list is not empty". Be careful: `if value:` treats `0` as missing; write `if value is not None:` when `0` is a valid value — the same trap as `COALESCE(amount, 0)` in SQL.

Useful built-ins: `enumerate(items, start=1)` gives index + item, `zip(a, b)` walks two sequences together, `range(start, stop, step)` stops *before* `stop` (half-open, like the date ranges in SQL Day 01).

### 5. Comprehensions

A comprehension builds a collection from an iterable in one expression:

```python
squares = [n * n for n in range(5)]                 # list
evens = {n for n in range(10) if n % 2 == 0}        # set
lengths = {word: len(word) for word in ["a", "bb"]} # dict
flat = [x for row in [[1, 2], [3]] for x in row]    # nested: outer loop first
```

Keep them short. If you need more than one condition or a nested loop *and* a condition, a normal `for` loop is clearer.

### 6. Sorting deterministically

`sorted(items, key=...)` returns a new list; `list.sort()` sorts in place and returns `None`. Python's sort is **stable**: items with equal keys keep their original order. To sort by count descending and then word ascending, use a tuple key:

```python
sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
```

This is the Python version of `ORDER BY count DESC, word ASC` — a tie-breaker makes the result reproducible, which you will need for retrieval "top-k" results and evaluation reports.

### 7. Two classic bugs

**Mutable default argument.** Defaults are evaluated once, when the function is defined:

```python
def add(item, items=[]):   # BUG: the same list is shared by every call
    items.append(item)
    return items
add(1); add(2)             # [1, 2] — surprise
```

Use `items=None` and create the list inside the function.

**Shallow copy.** `copy = matrix[:]` or `list(matrix)` copies the outer list only; the inner lists are shared. Use `copy.deepcopy(matrix)` or `[row[:] for row in matrix]`.

### 8. Chunking — where this goes next

A RAG system splits long documents into **chunks** with some **overlap**, so a sentence cut at a boundary still appears whole in one chunk. With `size=4, overlap=1`, `[1..10]` becomes `[1,2,3,4] [4,5,6,7] [7,8,9,10]`. The step between chunk starts is `size - overlap`. You will implement this in E11 and use it on real PDFs in the AI track.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | `describe_types(values)`: type name of each value | `True` reports `bool`, `None` reports `NoneType` |
| 02 | `floats_equal(a, b, tol)`: compare floats with a tolerance | `0.1 + 0.2` equals `0.3`; `1.0` vs `1.1` does not |
| 03 | `count_words(text)`: lowercase word counts, punctuation stripped | Turkish letters kept; empty text gives `{}` |
| 04 | `top_n(counts, n)`: n most frequent words, ties alphabetical | Deterministic order; `n` larger than the dict is fine |
| 05 | `unique_in_order(items)`: drop duplicates, keep first occurrence | Order preserved, not set order |
| 06 | `flatten(nested)`: flatten one level with a comprehension | Inner order preserved; empty inner lists vanish |
| 07 | `invert_dict(d)`: value → sorted list of keys | Duplicate values collect several keys |
| 08 | `group_by_first_letter(words)`: letter → words, case-insensitive | Keys lowercase; words keep original spelling and order |
| 09 | `safe_divide(a, b)`: `None` when `b` is 0 | `0 / 5` returns `0.0`, not `None` |
| 10 | `chunk(items, size)`: consecutive chunks; last may be shorter | `ValueError` when `size < 1` |
| 11 | `chunk_with_overlap(items, size, overlap)`: overlapping chunks | Step = size − overlap; covers every item; `ValueError` on bad arguments |
| 12 | `append_item(item, items=None)`: fix the mutable-default bug | Two calls without `items` do not share a list |
| 13 | `deep_copy_matrix(matrix)`: copy a list of lists | Changing the copy leaves the original intact |
| 14 | `merge_counts(a, b)`: add two count dicts | Inputs not modified; missing keys treated as 0 |

*Explain* questions for notes.md: why is `0.1 + 0.2 != 0.3`? When would `if value:` give a wrong answer? Why does `top_n` need a tie-breaker?

## Stretch

Rewrite `count_words` and `merge_counts` with `collections.Counter`, and `group_by_first_letter` with `collections.defaultdict`. Compare readability.

## Important Python pitfalls

- `is` vs `==`: `[] == []` is `True`, `[] is []` is `False`.
- `list.sort()` returns `None`; `x = x.sort()` loses your list.
- Iterating over a dict while adding or removing keys raises `RuntimeError`; iterate over `list(d)` instead.
- `round(2.5) == 2`: Python rounds half to even ("banker's rounding"), unlike SQL `ROUND`.
- Integer division: `7 // 2 == 3`, `-7 // 2 == -4` (floors toward minus infinity).

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Official documentation | [Python Tutorial, sections 3–5](https://docs.python.org/3/tutorial/) | Numbers, strings, lists, control flow, data structures | Core |
| Official documentation | [Floating-point arithmetic: issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html) | Why floats are approximate | Core |
| Official documentation | [Sorting techniques](https://docs.python.org/3/howto/sorting.html) | Key functions and sort stability | Further |
| Official documentation | [collections](https://docs.python.org/3/library/collections.html) | `Counter`, `defaultdict` for the stretch task | Further |

## Done when

- [ ] All fourteen exercises attempted; `python exercises.py` reports 14 passed.
- [ ] *Explain* questions answered in your own words in notes.md.
- [ ] Python version recorded.
- [ ] Three observations and one corrected mistake documented.
- [ ] Able to explain aliasing, float comparison and deterministic sorting without notes.
