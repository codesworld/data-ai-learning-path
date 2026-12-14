# Day 02 — Aggregation and joins

## Status

**Not started.** Materials are prepared; queries have not been run against your local database.

## Goal

Summarize Chinook sales by billing country, reason about grouping grain and join cardinality, and validate grouped output against row-level baselines.

## Prerequisites

- Day 01 SQL fundamentals and a working MySQL Workbench connection to Chinook.

## Estimated time

2–3 hours, including grouped-total and cardinality checks.

## Learning objectives

After this you can…
- Distinguish `WHERE` from `HAVING` and state the grain of grouped results.
- Use aggregate and conditional aggregate functions with explicit NULL policy.
- Choose join forms and predict row multiplication from key cardinality.
- Reconcile counts and measures at a matching grain without hiding defects with `DISTINCT`.

## Workflow

1. Select your Chinook schema in Workbench and review Day 01 aggregates.
2. Run [00-warmup.sql](00-warmup.sql); record baselines in [notes.md](notes.md).
3. Solve [exercises.sql](exercises.sql) yourself and save each query.
4. Compare with [reference-solutions.sql](reference-solutions.sql) only after an attempt.
5. Record actual checks and findings; update [progress](../../PROGRESS.md) only after completion evidence exists.

## Concepts

- `GROUP BY` changes output grain; `WHERE` filters rows before grouping, `HAVING` filters groups.
- `COUNT(*)` counts rows; `COUNT(column)` ignores NULL. `SUM` and `AVG` ignore NULL inputs.
- `INNER JOIN` keeps matches; `LEFT JOIN` keeps every left row; `RIGHT JOIN` can be rewritten by swapping sides. MySQL lacks native `FULL OUTER JOIN`; emulate with unmatched branches and `UNION ALL` when needed.
- A semi-join tests existence without multiplying outer rows; an anti-join returns non-matches.
- Self joins, cross joins, and non-equi joins answer different relationship questions and require explicit cardinality checks.
- `ROLLUP` adds subtotal rows; `GROUPING()` distinguishes those rows from source NULL values.

Use `Invoice.BillingCountry`; it may differ from the customer's current country. Revenue means recorded invoice totals, with no currency conversion. No expected row counts are hard-coded.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | Count invoices by BillingCountry | One row per country, including NULL if present; counts sum to baseline |
| 02 | Invoice count, revenue, and average by billing country | Revenue reconciles to baseline; retain full precision |
| 03 | Top five billing countries by revenue | At most five rows; deterministic tie-breaker |
| 04 | Countries with at least 10 invoices | Every retained group meets HAVING threshold |
| 05 | Filter Total >= 5, group by country, retain revenue >= 100 | Reconcile before HAVING to filtered-row baseline |
| 06 | Classify invoices as Small, Medium, Large, or Unknown | Test boundaries 5, 10, and NULL |
| 07 | Count and sum invoices per CASE bucket | Counts cover all rows; NULL policy stated |
| 08 | Per-country invoice count and count with Total >= 10 | Conditional count is within total count |
| 09 | Per-country percentage with Total >= 10 | Use non-integer arithmetic; percentage in [0,100] |
| 10 | Compare overall and summed-country counts/revenue | Both measures reconcile, including empty-input semantics |
| 11 | Compare customer/invoice INNER and LEFT joins | LEFT retains customers with no invoices; count a non-NULL invoice key |
| 12 | Independently compare source and grouped revenue by country | Equal counts alone are insufficient; compare keys and sums |
| 13 | Practice Employee self join, CROSS JOIN, invoice non-equi join, semi-join, and anti-join | State each output grain; constrain potentially large results |
| 14 | Group revenue by country with `WITH ROLLUP` and `GROUPING()` | Distinguish subtotal rows from actual NULL BillingCountry |

## Stretch

Per country, return each invoice bucket as a separate conditional count. Check that bucket counts sum to `COUNT(*)`; explain why `HAVING` changes total coverage. Then try exercises on rollup, hierarchy joins, and join types from the requested content additions.

## Important SQL Pitfalls & Edge Cases

`SUM`/`AVG` ignore NULL, and SUM over no non-NULL values is NULL. Do not substitute zero without a business rule. Joining invoice headers to lines repeats invoice values. `DISTINCT` can mask legitimate repeated values or source duplicates but cannot fix incorrect cardinality. A right-side predicate in `WHERE` removes NULL-extended unmatched rows from a LEFT JOIN; place it in `ON` if unmatched left rows must remain.

A self join can multiply rows unless its relationship predicate is exact. A CROSS JOIN returns a Cartesian product. A non-equi join can grow quadratically; constrain and order sample output. `EXISTS` is a semi-join and `NOT EXISTS` an anti-join. `WITH ROLLUP` introduces NULLs for subtotal dimensions; `GROUPING()` distinguishes these from data NULLs.

```sql
SELECT COUNT(*) AS invoice_rows,
    COUNT(Total) AS nonnull_totals,
    SUM(Total) AS sum_ignoring_null,
    AVG(Total) AS average_of_nonnull
FROM Invoice;

SELECT c.CustomerId, i.InvoiceId
FROM Customer AS c
LEFT JOIN Invoice AS i
    ON i.CustomerId = c.CustomerId AND i.Total >= 10;

SELECT c.CustomerId, i.InvoiceId
FROM Customer AS c
LEFT JOIN Invoice AS i ON i.CustomerId = c.CustomerId
WHERE i.Total >= 10;

SELECT SUM(CAST(0.10 AS DECIMAL(10, 2))) AS decimal_sum,
    SUM(CAST(0.10 AS FLOAT)) AS approximate_sum,
    1 / 2 AS noninteger_division,
    1 DIV 2 AS integer_division;

SELECT BillingCountry,
    CASE WHEN GROUPING(BillingCountry) = 1 THEN 'ALL COUNTRIES'
         WHEN BillingCountry IS NULL THEN 'UNKNOWN COUNTRY'
         ELSE BillingCountry END AS country_label,
    SUM(Total) AS revenue,
    GROUPING(BillingCountry) AS is_rollup_row
FROM Invoice
GROUP BY BillingCountry WITH ROLLUP;
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Documentation | [MySQL 8.0 aggregate functions](https://dev.mysql.com/doc/refman/8.0/en/aggregate-functions.html) | Aggregate and NULL behavior | Core |
| Documentation | [MySQL 8.0 JOIN syntax](https://dev.mysql.com/doc/refman/8.0/en/join.html) | Join forms and conditions | Core |
| Documentation | [MySQL 8.0 GROUP BY modifiers](https://dev.mysql.com/doc/refman/8.0/en/group-by-modifiers.html) | ROLLUP and GROUPING | Further |

## Done when

- [ ] All fourteen exercises attempted and saved.
- [ ] Results checked against stated conditions.
- [ ] Grouped counts and revenue reconcile to a baseline at the same grain.
- [ ] Three observations and one corrected mistake documented.
- [ ] Able to explain WHERE versus HAVING, join cardinality, and NULL aggregates independently.


### Extension 1 · MySQL 8.0.31+

Pivot invoice counts below 5 and at least 5 by billing country. Each bucket becomes one output column. Check that both columns sum to COUNT(*) because Total is required.


## Session navigation

[SQL index](../README.md) · [Next session](../day-02b/README.md)
