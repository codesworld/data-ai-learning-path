# S14 — Olist sales and delivery capstone

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Explain Q1 2018 merchandise sales, delivery reliability and repeat buying to a retail manager.

## Prerequisites

Follow the [SQL sequence](../../README.md) through the previous session. Use MySQL 8.0.31+ with `course_olist`. See [setup](../../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Calculate gross merchandise and freight directly from item rows.
- Rank states with at least 100 comparable deliveries by late rate.
- Compare timestamp and calendar-date lateness on the same population.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

Define the purchase cohort using January 1 through the start of April. Gross merchandise value includes item prices across all statuses and excludes freight. A delivered order is late when its recorded delivery timestamp exceeds its promised timestamp. Only comparable timestamps enter the late-rate denominator.

## Worked example

Count Q1 orders and distinct order keys.

```sql
SELECT COUNT(*) n,COUNT(DISTINCT order_id) keys_n
FROM orders
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01';
```

Reconcile both counts before joining. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Count Q1 orders and distinct order keys | Reconcile both counts before joining |
| 02 | Calculate gross merchandise and freight directly from item rows | Keep the two measures separate |
| 03 | Build a monthly summary retaining orders with no lines | Sum monthly order counts to E01 and prices to E02 |
| 04 | Report delivered, comparable and late counts with a percentage among comparable orders | Do not code unknown outcomes as on time |
| 05 | Rank states with at least 100 comparable deliveries by late rate | Keep tied rates together and show denominator |
| 06 | Quantify people with more than one Q1 order | Compare unique people to order counts |
| 07 | Find Q1 orders missing a customer match | Expect no exceptions. Explain any discrepancy |
| 08 | Compare timestamp and calendar-date lateness on the same population | Use this sensitivity check in three written findings |

## Stretch

Recalculate the late rate using calendar dates. Report how many classifications change and justify the policy you prefer.

## Important SQL Pitfalls & Edge Cases

Delivery is retrospective. Orders missing timestamps are unknown. State whether a promise at midnight means a timestamp or a whole promised day. Customer state describes the order address. A small state sample can give an unstable rate.

## Resources

[Dataset setup and source links](../../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Use this sensitivity check in three written findings.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Data provenance

Use the [Olist Brazilian e-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) under CC BY-NC-SA 4.0. Record the archive hash and extraction date from the setup guide. This session reads the course_olist projection. Keep individual identifiers and raw extracts outside public reports.


## Session navigation

[SQL index](../../README.md) · [Continue to Python](../../../02-python-data/day-08/README.md)
