# Day 04 — Window functions

## Status

**Not started.** This practice pack has not been executed.

## Goal

Use MySQL window functions for ranking, navigation, distribution, running and moving calculations while preserving row-level output.

## Prerequisites

- Day 02 grouping and Day 03 CTEs; MySQL 8.0+.

## Estimated time

3–4 hours.

## Learning objectives

After this you can…
- Select and explain ranking, navigation, distribution, and value window functions.
- Define named windows, partitions, deterministic orders, and explicit frames.
- Build running totals, moving averages, MoM growth, gaps-and-islands, and simple cohorts.
- Reconcile window output to grouped baselines and explain tie behavior.

## Workflow

Run [00-warmup.sql](00-warmup.sql), solve [exercises.sql](exercises.sql), and record evidence in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) only after an attempt. Chinook queries are read-only.

## Concepts

- `ROW_NUMBER`, `RANK`, and `DENSE_RANK` differ when ordering values tie.
- `LAG`/`LEAD`, `FIRST_VALUE`/`LAST_VALUE`/`NTH_VALUE`, `NTILE`, `PERCENT_RANK`, and `CUME_DIST` answer ordered-partition questions.
- Named `WINDOW` definitions reduce repeated specifications.
- `ROWS` is row-count framing; `RANGE` includes peers. Explicitly state the desired frame.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Number tracks by price within genre with ROW_NUMBER | One row per track; deterministic tie-breaker |
| 02 | Compare RANK and DENSE_RANK for tied track prices | Ties share rank; gap behavior is visible |
| 03 | Return top three tracks per genre | State whether ties extend the result |
| 04 | Show each customer's invoices with prior date and amount using LAG | First row has no prior; date/ID order |
| 05 | Add next invoice date with LEAD | Last row has no next value |
| 06 | Divide invoices into four NTILE groups by Total | Tiles 1–4; sizes differ by at most one |
| 07 | Show each customer's first invoice amount with FIRST_VALUE | Constant within partition; explicit order/frame |
| 08 | Calculate running invoice revenue by billing country | Final value reconciles to country sum |
| 09 | Calculate three-invoice moving average per customer | Frame is current plus at most two preceding rows |
| 10 | Compare default peer-aware frame with explicit ROWS | Tied ordering demonstrates different cumulative output |
| 11 | Use LAST_VALUE and NTH_VALUE for each customer's final and second invoice totals | Explicit whole-partition frame; fewer than two invoices yields NULL NTH_VALUE |
| 12 | Use a named WINDOW with PERCENT_RANK and CUME_DIST for invoice totals | Tied totals share distribution; compare edge values |
| 13 | Compute monthly revenue growth with a calendar series and LAG | Missing months are zero; first month has no prior month |
| 14 | Find customer active-month islands and calculate cohort retention | Consecutive-month groups correct; denominator is cohort size |

## Stretch

Compare invoice-month cohorts with a business-defined acquisition cohort. State why sample invoice activity is only a proxy for retention.

## Important SQL Pitfalls & Edge Cases

Window ordering must be deterministic when a unique sequence is required. `RANK` leaves gaps; `DENSE_RANK` does not; `ROW_NUMBER` breaks ties. `ROWS` counts ordered rows while `RANGE` groups peers. `LAST_VALUE`/`NTH_VALUE` depend on frame boundaries. `PERCENT_RANK` is 0 for the first row or a one-row partition; `CUME_DIST` is at least $1/N$. `NTILE` can split equal values. A LAG over observed months compares adjacent observed periods, not necessarily calendar-adjacent months; build a calendar series when zero-activity months matter. Deduplicate periods before gaps-and-islands. Cohort retention is a business definition, not automatically subscription retention.

```sql
SELECT InvoiceId, InvoiceDate, Total,
    SUM(Total) OVER (
        ORDER BY InvoiceDate, InvoiceId
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total,
    AVG(Total) OVER (
        ORDER BY InvoiceDate, InvoiceId
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ) AS moving_average
FROM Invoice
ORDER BY InvoiceDate, InvoiceId;

SELECT sample_id, sort_value,
    SUM(amount) OVER (ORDER BY sort_value) AS peer_aware_default,
    SUM(amount) OVER (
        ORDER BY sort_value, sample_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS explicit_rows
FROM (
    SELECT 1 AS sample_id, 10 AS sort_value, 2 AS amount
    UNION ALL SELECT 2, 10, 3
    UNION ALL SELECT 3, 20, 4
) AS sample_rows;
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Documentation | [MySQL 8.0 window function concepts and syntax](https://dev.mysql.com/doc/refman/8.0/en/window-functions-usage.html) | Partitions, ordering, and frames | Core |
| Documentation | [MySQL 8.0 window function descriptions](https://dev.mysql.com/doc/refman/8.0/en/window-function-descriptions.html) | Function-specific behavior | Core |

## Done when

- [ ] All fourteen exercises attempted and saved.
- [ ] MoM, gaps-and-islands, and cohort assumptions validated.
- [ ] Tie behavior and frame explained from output.
- [ ] Running and moving aggregates reconciled to grouped baselines.
- [ ] No assumed ordering where ties are possible.
- [ ] Actual checks and one corrected mistake recorded.


## Session navigation

[SQL index](../README.md) · [Next session](../day-04b/README.md)
