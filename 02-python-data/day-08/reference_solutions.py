"""Reference examples for Day 08 — not evidence of completed learning.

Try exercises.py first. Run `python reference_solutions.py` to see these pass the same checks.
"""
import copy
import math
import re


# E01: type(x).__name__ gives the class name; bool is reported as bool, not int.
def describe_types(values):
    return [type(value).__name__ for value in values]


# E02: math.isclose also supports a relative tolerance; abs_tol is enough here.
def floats_equal(a, b, tol=1e-9):
    return math.isclose(a, b, rel_tol=0.0, abs_tol=tol)


# E03: \w matches Unicode letters, digits and underscore; [^\W_] drops the underscore.
def count_words(text):
    counts = {}
    for word in re.findall(r"[^\W_]+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts


# E04: tuple key = ORDER BY count DESC, word ASC; slicing past the end is safe.
def top_n(counts, n):
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


# E05: a set gives O(1) "seen?" checks; the list keeps the order.
def unique_in_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


# E06: read the loops left to right: for each row, then for each x in row.
def flatten(nested):
    return [x for row in nested for x in row]


# E07: setdefault creates the list the first time a value is seen.
def invert_dict(d):
    inverted = {}
    for key, value in d.items():
        inverted.setdefault(value, []).append(key)
    return {value: sorted(keys) for value, keys in inverted.items()}


# E08: skip empty strings before indexing word[0].
def group_by_first_letter(words):
    groups = {}
    for word in words:
        if word:
            groups.setdefault(word[0].lower(), []).append(word)
    return groups


# E09: test b explicitly; `if not result` would wrongly treat 0.0 as missing.
def safe_divide(a, b):
    if b == 0:
        return None
    return a / b


# E10: range(start, stop, step) yields each chunk start.
def chunk(items, size):
    if size < 1:
        raise ValueError("size must be at least 1")
    return [items[i:i + size] for i in range(0, len(items), size)]


# E11: the step between chunk starts is size - overlap; stop once a chunk hits the end.
def chunk_with_overlap(items, size, overlap):
    if size < 1 or not 0 <= overlap < size:
        raise ValueError("need size >= 1 and 0 <= overlap < size")
    chunks = []
    step = size - overlap
    for start in range(0, len(items), step):
        chunks.append(items[start:start + size])
        if start + size >= len(items):
            break
    return chunks


# E12: None is the sentinel; a new list is created on each call that needs one.
def append_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items


# E13: copy.deepcopy also works for deeper nesting; [row[:] for row in matrix] for one level.
def deep_copy_matrix(matrix):
    return copy.deepcopy(matrix)


# E14: start from a copy so neither input changes.
def merge_counts(a, b):
    merged = dict(a)
    for key, value in b.items():
        merged[key] = merged.get(key, 0) + value
    return merged


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
