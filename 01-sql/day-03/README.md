# Day 03 — Subqueries, CTEs and set operations

## Status

**Not started.** This practice pack has not been executed.

## Goal

Use scalar, multi-row, correlated, and existence subqueries; build CTEs; use recursive CTEs; and choose between `UNION` and `UNION ALL` while validating grain and cardinality.

## Prerequisites

- Day 02 grouping, joins, and grain; MySQL 8.0+ for CTEs.

## Estimated time

2–3 hours.

## Learning objectives

After this you can…
- Choose scalar, correlated, EXISTS, and anti-join patterns for a question.
- Refactor nested queries into CTEs without changing their result grain.
- Bound recursive CTEs and explain the stopping condition.
- Predict deduplication and type alignment across UNION inputs.

## Workflow

Run [00-warmup.sql](00-warmup.sql), solve [exercises.sql](exercises.sql), and record evidence in [notes.md](notes.md). Consult [reference-solutions.sql](reference-solutions.sql) only after an attempt. All Chinook examples are read-only.

## Concepts

- Scalar subqueries must return at most one row; correlated subqueries reference the outer row.
- `EXISTS` tests presence without multiplying the outer row; `NOT EXISTS` expresses an anti-match.
- CTEs name query stages; recursive CTEs need an anchor, recursive member, and termination bound.
- `UNION` removes duplicate rows; `UNION ALL` preserves them.
- Join invoice and invoice-line measures only after respecting their separate grains.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | List invoice-grain customer and invoice fields | Result count equals Invoice row count; state join keys |
| 02 | Show invoice lines with track and invoice details | Line count agrees with InvoiceLine; explain line grain |
| 03 | Compare invoice-header revenue with summed line revenue per invoice | Investigate differences; do not sum repeated invoice totals |
| 04 | Include every customer and count invoices, including zero-invoice customers | One row per customer; result count matches Customer |
| 05 | Find invoices greater than overall average with a scalar subquery | Each total exceeds the unrounded baseline |
| 06 | Find customers with an invoice using correlated `EXISTS` | One row per customer; compare with join result |
| 07 | Find customers without invoices using `NOT EXISTS` | Verify anti-match and compare a NULL-containing `NOT IN` set |
| 08 | CTE of customer lifetime totals; retain above-average customers | Compare with nested-subquery approach |
| 09 | Combine customer and employee names with source label using both UNION forms | Explain deduplication; compare counts |
| 10 | Generate 1 through 10 with a recursive CTE | Ten values; ordering and termination verified |
| 11 | Traverse Employee.ReportsTo from top-level employees with a recursive CTE | Depth is bounded; each employee appears once in the acyclic hierarchy |

## Stretch

Compare a correlated subquery with a derived-table or CTE solution on the same question. Record plans only after confirming equal results.

## Important SQL Pitfalls & Edge Cases

`NOT IN` becomes UNKNOWN when its subquery includes NULL and no equal value resolves the predicate. Prefer `NOT EXISTS` when anti-match semantics are intended. `EXISTS` tests presence, not number of matches. An invoice joined to lines repeats header values. `UNION` may hide legitimate duplicate events; columns align by position and compatible type. Recursive CTEs need safe termination; scalar subqueries must not return multiple rows. Employee hierarchies can have orphans, multiple roots, or cycles; a path guard plus depth cap limits recursion, while unreachable employees need a separate check.

```sql
SELECT 3 AS candidate
WHERE 3 NOT IN (SELECT value FROM (SELECT 1 AS value UNION ALL SELECT NULL) AS x);

SELECT 3 AS candidate
WHERE NOT EXISTS (
    SELECT 1 FROM (SELECT 1 AS value UNION ALL SELECT NULL) AS x
    WHERE x.value = 3
);

WITH RECURSIVE number_series AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM number_series WHERE n < 10
)
SELECT n FROM number_series ORDER BY n;
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Documentation | [MySQL 8.0 WITH (CTE) syntax](https://dev.mysql.com/doc/refman/8.0/en/with.html) | CTE and recursive CTE syntax/limits | Core |
| Documentation | [MySQL 8.0 UNION clause](https://dev.mysql.com/doc/refman/8.0/en/union.html) | Set operation behavior | Core |

## Done when

- [ ] All eleven exercises attempted and saved.
- [ ] Recursive Employee hierarchy traversal attempted and checked.
- [ ] Invoice-header and line-level grain explained without double counting.
- [ ] `EXISTS`/`NOT EXISTS`, NULL behavior, and UNION semantics explained.
- [ ] Recursive query termination tested.
- [ ] Actual checks and one corrected mistake recorded.


### Extension 1 · MySQL 8.0.31+

Find shared customer and employee country values. Compare with an EXISTS or NOT EXISTS query. Use null-safe equality for nullable country values. INTERSECT keeps common tuples and EXCEPT returns left-only tuples.


### Extension 2 · MySQL 8.0.31+

Return customer countries absent from Employee. Compare with an EXISTS or NOT EXISTS query. Use null-safe equality for nullable country values. INTERSECT keeps common tuples and EXCEPT returns left-only tuples.


## Session navigation

[SQL index](../README.md) · [Next session](../day-04/README.md)
