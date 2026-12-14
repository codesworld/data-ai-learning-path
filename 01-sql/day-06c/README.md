# S13 — Point-in-time features for machine learning

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Build repeat-purchase features at April 1, 2018 and a separate April label.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `course_olist`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Find the earliest and latest available purchase times.
- Calculate prior merchandise value without multiplying order counts.
- Calculate the positive label rate by prior frequency band.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

An order-specific customer_id links the order to customers. Group longitudinal activity by customer_unique_id. At cutoff T use only events available before T. Frequency counts purchases, recency measures elapsed days and monetary value sums merchandise. A label describes a later outcome.

## Worked example

Profile order rows, order IDs and unique people.

```sql
SELECT COUNT(*) orders_n,COUNT(DISTINCT o.order_id) order_keys,COUNT(DISTINCT c.customer_unique_id) people
FROM orders o
JOIN customers c USING(customer_id);
```

Many customer IDs may map to one person. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Profile order rows, order IDs and unique people | Many customer IDs may map to one person |
| 02 | Find the earliest and latest available purchase times | Check that the label window is covered |
| 03 | Build the eligible population with purchases before April 2018 | One row per person with prior activity |
| 04 | Compute recency and purchase frequency at the cutoff | Recency cannot be negative. Frequency counts orders |
| 05 | Calculate prior merchandise value without multiplying order counts | Aggregate items before joining orders and retain missing prices |
| 06 | Create an April repeat-purchase flag for the eligible population | Keep eligible non-buyers with label zero |
| 07 | Count deliveries that would leak future information into prior orders | Only include pre-cutoff purchases delivered on or after cutoff |
| 08 | Calculate the positive label rate by prior frequency band | Check both class counts before interpreting rate |

## Stretch

Compare April repeat rates for one-time and repeat customers. Report group sizes and explain why no causal conclusion follows.

## Important SQL Pitfalls & Edge Cases

Final delivery dates and final order statuses can leak future information. This extract has no ingestion timestamp. We assume purchase and item records are available at checkout. Use a historical snapshot to validate that assumption before deployment.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Check both class counts before interpreting rate.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Data provenance

Use the [Olist Brazilian e-commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) under CC BY-NC-SA 4.0. Record the archive hash and extraction date from the setup guide. This session reads the course_olist projection. Keep individual identifiers and raw extracts outside public reports.


## Session navigation

[SQL index](../README.md) · [Next session](../day-07/olist/README.md)
