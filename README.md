# Data & AI Learning Path

An incremental, evidence-based learning portfolio: SQL foundations → Python data analysis → data engineering → machine learning and AI.

**Current focus:** Day 01 — SQL foundations with MySQL Workbench and Chinook.  
**Learning status:** Not started. SQL S01–S14 and Python Days 08–15 lesson packs are prepared; no exercises or sessions are claimed as completed.

## Start here

1. Open this repository folder in VS Code (File → Open Folder).
2. Read the [setup guide](docs/setup.md).
3. Open [Day 01](01-sql/day-01/README.md) and run the warm-up in your existing MySQL Workbench connection.
4. Solve the exercises, record real results, then update the [progress tracker](PROGRESS.md).
5. Follow the [GitHub publishing guide](docs/github-workflow.md) to commit and push each session.

No Python installation or new database import is needed for Day 01.

## Learning roadmap

Day labels represent study sessions, not dates or promises of mastery. Split a session when needed and retain evidence before moving on.

| Stage | Sessions | Environment | Intended evidence | Status |
|---|---|---|---|---|
| [SQL](01-sql/README.md) | S01–S14 | MySQL, Chinook, Sakila, Employees, Northwind and Olist | Queries, quality gates, historical loads and a retail analysis | Prepared |
| Python & data analysis | Day 08–Day 15 | Local venv or Colab; VS Code for version control | Self-checked Python, NumPy, pandas (Olist) and statistics exercises, similarity mini project, Polars comparison | [Days 08–15 prepared](02-python-data/README.md) |
| Data engineering | Day 16–Day 20 | Databricks + PySpark | Validated, repeatable data pipeline | Planned |
| ML & AI | Day 21–Day 25 | Colab, environment chosen per project | Baselines, evaluation and limitations | Planned |

See the [session roadmap](docs/roadmap.md) for objectives and completion gates.

A complementary LLM-focused track — RAG, evaluation, agents, transformers and fine-tuning, ending in a legaltech capstone — is proposed in the [AI engineering roadmap](docs/ai-engineering-roadmap.md).

The SQL module includes a [Chinook schema reference](01-sql/chinook-schema.md). The phase-grouped [resource catalog](docs/resources.md) collects official documentation and further reading.

## Repository map

```text
01-sql/README.md     Ordered S01–S14 index including all lettered folders
01-sql/day-01/       SQL fundamentals, NULL semantics, types and filtering
01-sql/day-02/       Aggregations, join types, cardinality and reconciliation
01-sql/day-03/       Subqueries, CTEs and set operations
01-sql/day-04/       Window functions, temporal analysis and frames
01-sql/day-05/       Database design, normalization, indexes and optimization lab
01-sql/day-06/       Data quality, isolation and safe incremental-load lab
01-sql/day-07/       Chinook analysis capstone and validation
01-sql/chinook-schema.md  Table grain, keys and ER diagram
02-python-data/day-08/   Python fundamentals, collections, comprehensions and chunking
02-python-data/day-09/   Functions, dataclasses, files, exceptions, generators and decorators
02-python-data/day-10/   NumPy and math intuition: vectors, cosine, matrices, softmax, gradients
02-python-data/mini-project-similarity/  Clause similarity search with NumPy
02-python-data/day-11/   Pandas I on Olist: grain, missing values, cleaning and validation
02-python-data/day-12/   Pandas II on Olist: joins, fan-out, aggregation and time series
02-python-data/day-13/   Statistics: intervals, bootstrap, permutation tests, effect size
02-python-data/day-14/   Polars expressions, joins and lazy execution
02-python-data/day-15/   Olist report and pandas vs Polars comparison
03-data-engineering/ Planned Databricks and PySpark work
04-ml-ai/            Planned ML and AI work
data/               Data provenance policy; raw data stays local
docs/               Setup, roadmap, resources and publishing workflow
templates/          Reusable session notes and Colab notebook
PROGRESS.md         Honest status and evidence links
requirements.txt    Optional Python analysis dependencies
```

## How each session becomes portfolio evidence

- Define a question and the grain of the data.
- Write and run an initial solution before consulting reference answers.
- Check results, investigate mistakes, and explain at least one trade-off.
- Save reproducible code and a short reflection with actual evidence.
- Commit the session with a descriptive message, such as `day-01: complete filtering exercises`.

**Done** means the work ran in the stated environment, checks were recorded, and the learner can explain the result. A folder or copied solution alone does not count.

## Portfolio deliverables

Try [clause similarity](02-python-data/mini-project-similarity/README.md) and the [Olist comparison project](02-python-data/day-15/README.md). Keep your own results separate from the examples. PySpark and ML/AI projects are planned.

## Data and attribution

SQL starts with the existing local [Chinook sample database](https://github.com/lerocha/chinook-database). Database scripts and dumps are not bundled. Record the exact dataset source/version in each analysis and retain applicable upstream licensing when redistributing data. See [data policy](data/README.md).

Practice briefs and reference answers were prepared with AI assistance; completed submissions should distinguish independently written work from adapted examples. No repository license has been selected yet; public visibility alone does not grant reuse rights.
