# SQL learning path

Start with S01 and follow the table in order. The original day folders remain usable. Lettered folders add focused practice between existing days. Session numbers are specific to SQL. Python retains its original Day 08 entry point.

Run 00-warmup.sql, write your own solution in exercises.sql, check it against reference-solutions.sql and save evidence in notes.md. Use a new connection for each session. Keep temporary-table exercises on the same connection. [Setup and datasets](../docs/setup.md) · [Chinook schema](chinook-schema.md) · [Progress](../PROGRESS.md)

| Session | Lesson | Evidence |
|---|---|---|
| S01 | [SQL foundations](day-01/README.md) | Explain three-valued logic and precision |
| S02 | [Filtering and cleaning](day-01b/README.md) | Trace cleaned values to raw fields |
| S03 | [Date boundaries and NULLs](day-01c/README.md) | Prove time boundaries and missing-value behaviour |
| S04 | [Aggregation and conditional pivots](day-02/README.md) | Reconcile buckets and totals |
| S05 | [Join cardinality and full coverage](day-02b/README.md) | Quantify join multiplication |
| S06 | [Subqueries, CTEs and sets](day-03/README.md) | Compare set operators with existence tests |
| S07 | [Windows and frames](day-04/README.md) | Check ties, frames and running totals |
| S08 | [Sessions, cohorts and year-over-year growth](day-04b/README.md) | State session and cohort definitions |
| S09 | [Modelling and constraints](day-05/README.md) | Explain dependencies and demonstrate constraints |
| S10 | [Indexes and query plans](day-05b/README.md) | Compare estimated and observed rows |
| S11 | [Quality gates and safe transactions](day-06/README.md) | Show both expected failures and clean passes |
| S12 | [CDC, replay and SCD2](day-06b/README.md) | Replay a batch and check historical attribution |
| S13 | [Point-in-time ML features](day-06c/README.md) | Separate predictors from future labels |
| S14 | [Olist retail capstone](day-07/olist/README.md) | Reconcile orders, revenue and a delivery KPI |

## How to split the original packs

- S01 covers core filtering. Revisit E09–E14 after S02–S06 if the aggregation or subquery syntax is new.
- S04 starts with Day 02 E01–E10 and E14. Move E11–E13 and Day 03 E01–E04 into S05. Continue Day 03 E05–E11 and the two set extensions in S06.
- S07 focuses on Day 04 E01–E12. Revisit E13–E14 during S08 before moving to Sakila.
- S09 uses Day 05 modelling, keys and practice setup. Use the plan exercises again in S10 on Employees. The Day 05 practice schema contains persistent objects. Read its setup and cleanup instructions first.
- S11 covers profiling, controlled changes and automated checks. S12 builds on Day 06 E07–E10 using a synthetic change feed.
- S13 and S14 use Olist. The original [Chinook capstone](day-07/README.md) remains an additional practice option. Continue to [Python](../02-python-data/day-08/README.md).

## Compatibility run

The warm-ups and reference batches ran in an isolated MySQL 8.0.40 instance with the Day 05 lab prepared. All four Day 06 automated checks passed. This does not complete the learner checklist. Manual two-session locking and intentionally failing constraint examples require separate attempts.
