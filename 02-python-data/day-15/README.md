# Day 15 — Pandas and Polars on Olist

## Status

Learner practice has not started.

## Goal

Reproduce the SQL capstone’s January–March 2018 merchandise report with two independent implementations. Use the [Olist files](../day-11/README.md#data) already used in Days 11–13. The small practice tables require no download.

## Measurement contract

Use purchase timestamps in [2018-01-01, 2018-04-01). Keep every order status. Count each order once. Read item prices as strings with at most two decimal places and convert to integer cents. Sum items per order before joining. Exclude freight. Missing item groups contribute zero merchandise and one missing-order flag. Return observed months in ascending order. The synthetic sample has no February orders.

| Month | Orders | Missing lines | Cents |
|---|---:|---:|---:|
| 2018-01 | 2 | 1 | 30 |
| 2018-03 | 1 | 0 | 250 |

Order a has two items worth 10 and 20 cents. Joining the raw lines would count it twice. Order b has no items. An inner join would hide it. The April boundary row tests the exclusive upper bound.

## Full-data comparison

After solving the tasks run `python benchmark.py --student`. For the worked version run `python benchmark.py`. The script checks both outputs against each other and the [SQL capstone](../../01-sql/day-07/olist/README.md) snapshot. A changed source may require a new baseline. Each engine runs in a fresh process. One warm-up precedes five measured transformations on loaded inputs. The memory figure covers the process including imports and input loading. Compare elapsed time and memory separately.

## Interview practice

Why compare results first? Different filters or joins invalidate a speed comparison. Which engine wins? Only report observations for this machine, workload and dataset. Consider string parsing, parallel execution and input dtypes when interpreting differences. Repeat with file loading included as a separate experiment.

## Workflow

Use Python 3.12 with [project dependencies](../../requirements.txt). Allow 3–5 hours. Start with [00-warmup.py](00-warmup.py). Edit [exercises.py](exercises.py) and run `python exercises.py`. The [checks](checks.py) report TODO until each function is implemented. Compare [reference solutions](reference_solutions.py) after your attempt. Record results in [notes.md](notes.md).

## Exercises

1. **pandas_q1** — Return Q1 2018 order_id and month (YYYY-MM), preserving input order. Use all statuses.
2. **polars_q1** — Build the equivalent Polars cohort, returning order_id and month.
3. **pandas_lines** — Sum valid two-decimal price strings per order as integer cents. Return order_id and cents sorted by ID.
4. **polars_lines** — Produce the same cents summary in Polars.
5. **pandas_report** — Return one row per observed month with month, orders, missing and cents. Keep orders without lines. Check join cardinality.
6. **polars_report** — Reproduce the same four columns and chronological order in Polars. Validate a one-to-one join.
7. **compare** — Compare the pandas and Polars reports in order. Return True for identical columns and values, False otherwise.
8. **summary** — For positive timings in seconds return a tuple of median, minimum and maximum. Reject empty or nonpositive input.

## Done when

- [ ] All local checks pass on your own implementation.
- [ ] Reproduce the Olist application and record versions and row counts.
- [ ] Explain one surprising result, a limitation and a correction.

[Python index](../README.md) · [Polars user guide](https://docs.pola.rs/user-guide/)
