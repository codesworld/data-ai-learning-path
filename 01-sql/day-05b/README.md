# S10 — Index selection and measured query plans

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Choose a salary-history access path from evidence.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `employees`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Inspect the plan for a single employee.
- Inspect the actual work for a selective salary lookup.
- Measure the selectivity of department d005 among current assignments.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

InnoDB stores rows in primary-key order. Composite indexes support leftmost prefixes. A covering index supplies all requested columns. EXPLAIN estimates work and EXPLAIN ANALYZE actually executes a statement. Compare plan shape, actual rows and loops before timing.

## Worked example

Inspect salary index key order.

```sql
SHOW INDEX
FROM salaries;
```

Record Seq_in_index for the primary key. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Inspect salary index key order | Record Seq_in_index for the primary key |
| 02 | Inspect the plan for a single employee | Locate the chosen key and estimated rows |
| 03 | Explain a salary range for employee 10001 from 1996 onward | Check whether equality precedes the date range |
| 04 | Remove the leading key predicate and compare the plan | Compare access type and rows examined |
| 05 | Inspect the actual work for a selective salary lookup | Record actual row counts and loops |
| 06 | Inspect a YEAR expression on employee 10001 salary history | Compare residual filters with the next exercise |
| 07 | Rewrite that filter as a half-open range | Confirm the returned salary set matches before comparing performance |
| 08 | Measure the selectivity of department d005 among current assignments | Compare matched rows with the population |

## Stretch

Run the same selective query three times. Record the median and distinguish warm-cache observations from cold-start claims.

## Important SQL Pitfalls & Edge Cases

The optimizer may legitimately prefer a scan for a broad filter. Cached reads, server load and data distribution affect timings. A sargable filter still needs a useful index.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Compare matched rows with the population.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Session navigation

[SQL index](../README.md) · [Next session](../day-06/README.md)
