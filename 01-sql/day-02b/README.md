# S05 — Join cardinality and reconciliation

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Explain exactly why a sales report can overstate revenue.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `Chinook`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Measure header duplication after joining invoice lines.
- Find headers with missing lines or different line totals.
- Reconcile gross sales after rolling up lines first.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

A child join repeats the parent once per matching child. Group line amounts to one row per invoice before joining a header measure. A left join preserves missing matches until a right-side WHERE condition removes them.

## Worked example

Count invoice headers and sum sales.

```sql
SELECT COUNT(*) AS invoices,SUM(Total) AS revenue
FROM Invoice;
```

Record the control totals. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Count invoice headers and sum sales | Record the control totals |
| 02 | Measure header duplication after joining invoice lines | Compare joined row count with distinct invoices |
| 03 | Find the five invoices with the most lines | Break ties by invoice ID |
| 04 | Count invoices above 15 for every customer | Customers without matches must remain |
| 05 | Find headers with missing lines or different line totals | Compare exact decimals at invoice grain |
| 06 | Emulate full outer coverage of customer and billing countries | Each distinct country appears once including right-only keys |
| 07 | Report customers with at least one large invoice without multiplying them | Compare IDs with exercise 4 where n is positive |
| 08 | Reconcile gross sales after rolling up lines first | Compare both measures to exercise 1 |

## Stretch

Build two invoices of equal value with different line counts. Show three totals using a naive join, SUM DISTINCT and pre-aggregation.

## Important SQL Pitfalls & Edge Cases

Two genuine invoices may share a total. SUM(DISTINCT Total) collapses them and cannot repair fan-out. For full key coverage keep matches and left-only keys, then append only unmatched right keys.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Compare both measures to exercise 1.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Session navigation

[SQL index](../README.md) · [Next session](../day-03/README.md)
