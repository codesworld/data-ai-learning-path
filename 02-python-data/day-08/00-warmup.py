"""Day 08 warm-up: run with `python 00-warmup.py` and read each line of output.

Nothing here is graded. Predict each result before you run it, then note surprises in notes.md.
"""
import sys

print("Python version:", sys.version.split()[0])

# Types
for value in [42, 3.14, "söz", True, None, [1, 2], (1, 2), {"a": 1}, {1, 2}]:
    print(repr(value), "->", type(value).__name__)

# Float precision
print("0.1 + 0.2 =", 0.1 + 0.2, "| equals 0.3?", 0.1 + 0.2 == 0.3)

# Aliasing: two names, one list
x = [1, 2]
y = x
y.append(3)
print("x after y.append(3):", x, "| same object?", x is y)

# Truthiness
for value in [0, 0.0, "", [], {}, None, "0", [0]]:
    print(repr(value), "is truthy" if value else "is falsy")

# Half-open range, like SQL date ranges
print("range(1, 5) ->", list(range(1, 5)))

# Stable sort with a tie-breaker
counts = {"fee": 2, "term": 3, "law": 2}
print(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))
