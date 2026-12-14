# Mini project — Clause similarity search with NumPy

## Status

**Not started.** Try the starter first. [Reference implementation](reference_solutions.py) is available for comparison. Run `python reference_solutions.py` to see the labelled matrix and ranked results.

## Why this project

This is the core of a RAG retriever, without any AI library: represent each text as a vector, compare vectors with cosine similarity, and return the closest matches for a query. In the AI track (Phase 2) the only change is that a model produces the vectors instead of you.

It closes Phase 0 of the [AI engineering roadmap](../../docs/ai-engineering-roadmap.md) and uses [Day 08](../day-08/README.md) (sorting, ties), [Day 09](../day-09/README.md) (JSON, functions) and [Day 10](../day-10/README.md) (cosine, `@`, top-k).

## Data

[clauses.json](clauses.json) holds ten short, invented contract clauses. Each has a hand-made 5-number vector scoring how much it is about:

| Index | Feature |
|---|---|
| 0 | confidentiality |
| 1 | termination |
| 2 | payment |
| 3 | liability |
| 4 | duration |

For example, *"On termination, each party shall return or destroy the other party's confidential information"* is `[0.7, 0.6, 0.0, 0.0, 0.0]`: mostly confidentiality, partly termination.

## Tasks

Implement the functions in [similarity.py](similarity.py):

| # | Function | What it does |
|---|---|---|
| 1 | `load_clauses(path)` | Return `(ids, titles, X)`: two lists and an `(n, 5)` float array |
| 2 | `normalise_rows(X)` | Divide each row by its length; `ValueError` if any row is all zeros |
| 3 | `similarity_matrix(X)` | `(n, n)` cosine similarities in one vectorised expression |
| 4 | `similarity_matrix_loop(X)` | The same with two Python loops, to check task 3 |
| 5 | `most_similar_pair(S)` | `(i, j, score)` with `i < j`, ignoring the diagonal; ties → smallest `(i, j)` |
| 6 | `search(query, X, k)` | Top-k `(index, score)` pairs by cosine, highest first, ties by index |
| 7 | `main()` | Print the similarity table, the most similar pair, and the top 3 for the query below |

The query for task 7 is *"How can a party end the agreement?"*. Write its vector yourself from the feature table, then run:

```bash
python similarity.py
python test_similarity.py
```

`test_similarity.py` checks tasks 1–6 and prints PASS / FAIL / TODO. It also runs with `pytest` if you have it.

## Then think

Write the answers in [notes.md](notes.md):

1. Which pair is most similar, and does that match your reading of the clauses?
2. Does your query return the clauses a lawyer would expect? Which one surprised you?
3. Write a new clause about *"keeping the agreement secret"*. Which feature vector would you give it, and what does that show about hand-made features?
4. Where would hand-made vectors break down with 10,000 real contracts? (Hint: synonyms, new topics, who writes the vectors.)

## Stretch

- Show the similarity matrix as a heatmap with matplotlib and save it as `similarity.png`.
- Replace the hand-made vectors with real embeddings from the `sentence-transformers` package (`all-MiniLM-L6-v2`) and compare the rankings. This is a preview of AI track Phase 2; record the package and model version.

## Done when

- [ ] `python test_similarity.py` reports all checks passed.
- [ ] `python similarity.py` prints the table, the pair and the top 3, and you recorded the output in notes.md.
- [ ] The four *Then think* questions are answered in your own words.
- [ ] Loop and vectorised similarity matrices agree, and you can explain why the diagonal is 1.
