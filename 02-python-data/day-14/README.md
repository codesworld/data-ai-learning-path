# Day 14 — Polars expressions and lazy execution

## Status

Learner practice has not started.

## Goal

Build a small order report in Polars. Translate your Day 12 pandas operations and explain how evaluation changes when you defer execution.

## Concepts and worked example

A DataFrame contains materialised data. A LazyFrame records a plan. A scan can push column selection and filtering towards the file reader. Calling lazy() on an existing frame cannot recover the cost of reading the file. Inspect the plan with explain() and trigger the result with collect().

```python
import polars as pl
from sample_data import sample

q = (sample().lazy()
     .filter(pl.col('cents').is_not_null())
     .select('order_id', (pl.col('cents') / 100).alias('amount')))
print(q.explain())
print(q.collect())
```

The sample keeps orders a, b and d. A zero price is known. A null price is missing. len counts rows while count on a column excludes nulls. A group_by changes the grain. An expression with over broadcasts group values to the original rows. Validate lookup cardinality before adding dimensions. Sort explicitly whenever the output order matters.

## Apply to Olist

From this directory run the following on the local dataset. Compare the number of states with your pandas profile. Check that group sizes sum to the customer row count. Inspect the scan projection in the plan.

```python
import polars as pl
q = (pl.scan_csv('../../data/raw/olist/olist_customers_dataset.csv')
     .group_by('customer_state').agg(pl.len().alias('customers'))
     .sort('customer_state'))
print(q.explain())
print(q.collect())
```

## Interview practice

Why can two counts disagree? A row count includes missing amounts. A column count excludes them. Why can a join inflate sales? Repeated lookup keys multiply matches. Use a many-to-one validation or aggregate before joining.

## Workflow

Use Python 3.12 with [project dependencies](../../requirements.txt). Allow 3–5 hours. Start with [00-warmup.py](00-warmup.py). Edit [exercises.py](exercises.py) and run `python exercises.py`. The [checks](checks.py) report TODO until each function is implemented. Compare [reference solutions](reference_solutions.py) after your attempt. Record results in [notes.md](notes.md).

## Exercises

1. **clean_state** — Return a new frame with stripped, uppercase state codes. Preserve nulls.
2. **parse_dates** — Parse purchased as a Date using strict ISO parsing.
3. **february** — Select February 2018 using a half-open range on the parsed date.
4. **missing** — Return a one-row DataFrame with the null count for every input column.
5. **late_flag** — Add a nullable boolean late for strictly positive days_late.
6. **by_state** — Clean states, then return state, orders and known counts by state. Sort ascending with null last.
7. **top_two** — Return the two largest known amounts, then ascending order_id for ties.
8. **state_total** — Add state_cents using a window over cleaned states. All-null amounts must remain unknown.
9. **enrich** — Left join cleaned states to the lookup on state. Require unique lookup keys and preserve left order.
10. **lazy_known** — Return an uncollected LazyFrame selecting order_id and cents for known amounts, sorted by ID.

## Done when

- [ ] All local checks pass on your own implementation.
- [ ] Reproduce the Olist application and record versions and row counts.
- [ ] Explain one surprising result, a limitation and a correction.

[Python index](../README.md) · [Polars user guide](https://docs.pola.rs/user-guide/)
