# Session roadmap

The active path has 14 SQL sessions and 18 subsequent sessions. Existing non-SQL day IDs remain stable. Review the [SQL index](../01-sql/README.md) for the exercise split. The separate v2 draft remains a proposal.

| Session | Lesson | Evidence |
|---|---|---|
| S01 | [SQL foundations](../01-sql/day-01/README.md) | Explain three-valued logic and precision |
| S02 | [Filtering and cleaning](../01-sql/day-01b/README.md) | Trace cleaned values to raw fields |
| S03 | [Date boundaries and NULLs](../01-sql/day-01c/README.md) | Prove time boundaries and missing-value behaviour |
| S04 | [Aggregation and conditional pivots](../01-sql/day-02/README.md) | Reconcile buckets and totals |
| S05 | [Join cardinality and full coverage](../01-sql/day-02b/README.md) | Quantify join multiplication |
| S06 | [Subqueries, CTEs and sets](../01-sql/day-03/README.md) | Compare set operators with existence tests |
| S07 | [Windows and frames](../01-sql/day-04/README.md) | Check ties, frames and running totals |
| S08 | [Sessions, cohorts and year-over-year growth](../01-sql/day-04b/README.md) | State session and cohort definitions |
| S09 | [Modelling and constraints](../01-sql/day-05/README.md) | Explain dependencies and demonstrate constraints |
| S10 | [Indexes and query plans](../01-sql/day-05b/README.md) | Compare estimated and observed rows |
| S11 | [Quality gates and safe transactions](../01-sql/day-06/README.md) | Show both expected failures and clean passes |
| S12 | [CDC, replay and SCD2](../01-sql/day-06b/README.md) | Replay a batch and check historical attribution |
| S13 | [Point-in-time ML features](../01-sql/day-06c/README.md) | Separate predictors from future labels |
| S14 | [Olist retail capstone](../01-sql/day-07/olist/README.md) | Reconcile orders, revenue and a delivery KPI |

## Python through capstone

| Day | Practice brief | Completion evidence |
|---|---|---|
| 08 | [Python fundamentals](../02-python-data/day-08/README.md): types, collections, control flow, comprehensions, deterministic sorting, chunking | 14 self-checked exercises; float/aliasing explanations and reflection |
| 09 | [Functions, classes, files and errors](../02-python-data/day-09/README.md): dataclasses, pathlib/JSON/CSV, exceptions, retries, generators, decorators | 12 self-checked exercises; document loading and citation with invalid-input handling |
| 10 | [NumPy and math intuition](../02-python-data/day-10/README.md): arrays, broadcasting, vectorisation, dot product, cosine similarity, matrix products, softmax, derivatives and gradient descent | 14 self-checked exercises; loop/vector comparison; then the [similarity mini project](../02-python-data/mini-project-similarity/README.md) |
| 11 | [Pandas I — loading, profiling and cleaning](../02-python-data/day-11/README.md) on Olist: grain tests, dtypes, missing values, strings/dates, deduplication rules, validation | 12 self-checked exercises; real Olist grain, missing-value and validation results |
| 12 | [Pandas II — joins, aggregation and time series](../02-python-data/day-12/README.md) on Olist: merge cardinality, fan-out, groupby, ranking, monthly series, reconciliation, charts | 12 self-checked exercises; reconciled totals and explained charts |
| 13 | [Statistics for analysis and evaluation](../02-python-data/day-13/README.md): robust summaries, standard error, confidence intervals, bootstrap, permutation tests, effect size, paired comparisons, Wilson intervals, multiple comparisons | 13 self-checked exercises; Olist delivery/review questions answered with intervals and effect sizes |
| 14 | [Polars expressions and lazy execution](../02-python-data/day-14/README.md) | Equivalent outputs with explicit type/null handling |
| 15 | [Compare pandas and Polars on Olist](../02-python-data/day-15/README.md) | Equal-result checks; measured runtime/memory with caveats |
| 16 | Databricks environment and Spark DataFrames | Environment record, schemas and row-count checks |
| 17 | PySpark joins, aggregations and windows | Equivalent SQL/PySpark results |
| 18 | Build raw, cleaned and curated data layers | Explicit schemas, quality checks, documented lineage |
| 19 | Deduplication, incremental loads and reruns | Demonstrate idempotency with repeat-run checks |
| 20 | Package an end-to-end engineering pipeline | Reproduction steps, failure handling, runtime details |
| 21 | Define an ML task, metric, split strategy and leakage risks | Dataset card and baseline plan |
| 22 | Train a simple baseline and preprocessing pipeline | Reproducible split/seed and baseline comparison |
| 23 | Evaluate errors, overfitting and subgroup limitations | Held-out evaluation and model card |
| 24 | Build a small retrieval/AI prototype with a fixed evaluation set | Grounding checks, failure cases, cost/privacy notes |
| 25 | Polish one capstone around a clear user question | Reproducible artifact, honest results and limitations |

SQL gate: solve an unfamiliar query and explain grain/cardinality, NULL logic, numeric/date boundaries, join multiplication, window ties/frames, and data reconciliation with checks that prove the result. See the [Chinook schema reference](../01-sql/chinook-schema.md) and [resource catalog](resources.md).
Analysis gate: clean and combine data while checking types, nulls and cardinality.
Engineering gate: rerun a pipeline without duplicate outputs and explain failures.
ML/AI gate: compare against a baseline with defensible evaluation, not only a demo.
