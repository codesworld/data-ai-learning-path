# S08 — Analytical SQL on rental events

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Turn events into sessions, retention measures and comparable periods.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `sakila`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Compute consecutive rental gaps in seconds.
- Calculate cumulative share of payment revenue by customer in descending spend order.
- Calculate monthly payment growth against the same month one year earlier.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

First choose an event key and tie policy. LAG exposes the previous event. Mark a new session after a gap strictly greater than 30 minutes and cumulatively sum those markers. For year-over-year growth join the exact prior period instead of assuming twelve observed rows equal twelve months.

## Worked example

Find the latest rental per customer.

```sql
WITH x AS (SELECT customer_id,rental_id,ROW_NUMBER() OVER(PARTITION BY customer_id
ORDER BY rental_date DESC,rental_id DESC) rn
FROM rental) SELECT customer_id,rental_id
FROM x
WHERE rn=1
ORDER BY customer_id;
```

Use rental_id to break date ties. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Find the latest rental per customer | Use rental_id to break date ties |
| 02 | Compute consecutive rental gaps in seconds | First event has no prior timestamp |
| 03 | Assign session IDs with a strict 30-minute inactivity threshold | An event exactly 1800 seconds later stays in the session |
| 04 | Find three largest payments per customer | At most three rows per customer |
| 05 | Calculate cumulative share of payment revenue by customer in descending spend order | The final share is one |
| 06 | Deduplicate customer activity to one row per month | Compare with raw rental volume |
| 07 | Measure month-one retention for the May 2005 first-rental cohort | The denominator counts distinct acquired customers |
| 08 | Calculate monthly payment growth against the same month one year earlier | Keep absent comparisons NULL |

## Stretch

Recalculate sessions with a 60-minute threshold. Explain which boundaries change and why the number of sessions cannot increase.

## Important SQL Pitfalls & Edge Cases

The Sakila observation window is short. A missing comparison year implies unknown growth. A missing return during an incomplete follow-up window cannot establish churn.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Keep absent comparisons NULL.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Session navigation

[SQL index](../README.md) · [Next session](../day-05/README.md)
