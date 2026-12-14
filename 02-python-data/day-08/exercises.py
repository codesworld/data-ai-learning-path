"""Day 08 exercises — write your own solutions.

Replace each `raise NotImplementedError` with your code, then run:

    python exercises.py

The self-checks live in checks.py; do not edit them. Record results in notes.md.
"""


# E01: Return the type name of each value, e.g. [1, "a"] -> ["int", "str"].
def describe_types(values):
    raise NotImplementedError


# E02: Return True when a and b differ by at most tol. Do not use a == b.
def floats_equal(a, b, tol=1e-9):
    raise NotImplementedError


# E03: Count lowercase words. Treat any character that is not a letter or digit
# as a separator, so "Fee, fee!" -> {"fee": 2}. Keep non-ASCII letters (ş, ğ, ü).
def count_words(text):
    raise NotImplementedError


# E04: Return the n most frequent (word, count) pairs: count descending,
# then word ascending as a tie-breaker.
def top_n(counts, n):
    raise NotImplementedError


# E05: Remove duplicates, keeping the first occurrence and the original order.
def unique_in_order(items):
    raise NotImplementedError


# E06: Flatten one level, e.g. [[1, 2], [], [3]] -> [1, 2, 3]. Use a comprehension.
def flatten(nested):
    raise NotImplementedError


# E07: Invert a dict: each value maps to the sorted list of keys that had it.
# {"a": 1, "b": 2, "c": 1} -> {1: ["a", "c"], 2: ["b"]}
def invert_dict(d):
    raise NotImplementedError


# E08: Group words by first letter, case-insensitive. Keys are lowercase letters;
# words keep their original spelling and input order. Skip empty strings.
def group_by_first_letter(words):
    raise NotImplementedError


# E09: Return a / b, or None when b is 0.
def safe_divide(a, b):
    raise NotImplementedError


# E10: Split items into consecutive lists of length size; the last may be shorter.
# Raise ValueError when size < 1.
def chunk(items, size):
    raise NotImplementedError


# E11: Overlapping chunks. Each chunk has `size` items (the last may be shorter),
# consecutive chunks share `overlap` items, and every item appears in some chunk.
# Stop once a chunk reaches the end of items.
# Raise ValueError unless size >= 1 and 0 <= overlap < size.
def chunk_with_overlap(items, size, overlap):
    raise NotImplementedError


# E12: Append item to items and return the list. When items is not given, start a
# NEW empty list on every call (fix the mutable-default bug).
def append_item(item, items=None):
    raise NotImplementedError


# E13: Return a copy of a list of lists that shares no inner list with the original.
def deep_copy_matrix(matrix):
    raise NotImplementedError


# E14: Return a new dict with counts from a and b added. Do not modify a or b.
def merge_counts(a, b):
    raise NotImplementedError


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
