"""Day 09 warm-up: run with `python 00-warmup.py`. Predict each result first."""
import json
import tempfile
from dataclasses import dataclass, field
from pathlib import Path


def greet(name: str, polite: bool = True) -> str:
    return f"Dear {name}" if polite else f"Hi {name}"


print(greet("Ada"), "|", greet("Ada", polite=False))
print("functions are values:", [f.__name__ for f in [greet, len, str.upper]])


@dataclass
class Clause:
    number: str
    text: str
    tags: list[str] = field(default_factory=list)


print(Clause("1.1", "Confidentiality"))

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "note.json"
    path.write_text(json.dumps({"başlık": "Sözleşme"}, ensure_ascii=False), encoding="utf-8")
    print("file text:", path.read_text(encoding="utf-8"))

try:
    int("12a")
except ValueError as error:
    print("caught:", error)


def countdown(n):
    while n > 0:
        yield n
        n -= 1


gen = countdown(3)
print("first pass:", list(gen), "| second pass:", list(gen))
print("__name__ here is", __name__)
