# Python and data analysis

Day 08–Day 15: Python → NumPy and math intuition → pandas → statistics → Polars → comparative analysis. Days 08–10 also form Phase 0 of the [AI engineering roadmap](../docs/ai-engineering-roadmap.md).

| Session | Topic | Status |
|---|---|---|
| [Day 08](day-08/README.md) | Python fundamentals: types, collections, comprehensions, sorting, chunking | Prepared; not started |
| [Day 09](day-09/README.md) | Functions, dataclasses, files (JSON/CSV), exceptions, generators, decorators | Prepared; not started |
| [Day 10](day-10/README.md) | NumPy and math intuition: vectors, cosine similarity, matrix products, softmax, gradient descent | Prepared; not started |
| [Mini project](mini-project-similarity/README.md) | Clause similarity search with NumPy — a retriever without AI libraries | Prepared; not started |
| [Day 11](day-11/README.md) | Pandas I on Olist: loading, grain tests, missing values, cleaning, validation | Prepared; not started |
| [Day 12](day-12/README.md) | Pandas II on Olist: joins, fan-out, groupby, ranking, monthly series, reconciliation | Prepared; not started |
| [Day 13](day-13/README.md) | Statistics: robust summaries, intervals, bootstrap, permutation tests, effect size, paired comparisons | Prepared; not started |
| [Day 14](day-14/README.md) | Polars expressions, windows and lazy execution | Prepared |
| [Day 15](day-15/README.md) | Olist comparison and reproducible benchmark | Prepared |

Each prepared day has a lesson README, `00-warmup.py`, `exercises.py` with self-checks in `checks.py` (`python exercises.py` prints PASS / FAIL / TODO), `reference_solutions.py` to compare after an attempt, and a `notes.md` learning record. Run them in a local venv or upload the `.py` files to Colab.

Days 11–15 use the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (CC BY-NC-SA 4.0). Download it into the ignored `data/raw/olist/` folder as described in [Day 11](day-11/README.md#data); the self-checks run on small sample tables and do not need it.

Use Colab for execution and this repository for reviewed notebook versions. Start from [the notebook template](../templates/colab-session.ipynb). Use Python 3.12 and install the root requirements.txt for local practice. Run scripts in UTF-8 mode on Windows if the console cannot display table borders.

For the comparison project, use the same data and transformations in Pandas and Polars; validate equal outputs before comparing performance. Record data size, dtypes, package versions, hardware, warm-up and repeated timings. Do not assume either library is always faster.

No exercises, notebooks or projects in this stage have been completed.
