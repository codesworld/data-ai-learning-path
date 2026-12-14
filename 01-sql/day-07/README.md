# Day 07 — Chinook analytics capstone

## Status

**Not started.** This is a brief and evidence template, not a completed analysis.

## Goal

Build a reproducible sales analysis answering three business questions, with validation and defensible findings.

## Prerequisites

- Days 01–06; MySQL 8.0.16+ and the existing Chinook database.

## Estimated time

4–6 hours, split across multiple sessions if useful.

## Learning objectives

After this you can…
- Frame business questions with explicit measures, dimensions, filters, and grain.
- Select joins/aggregations/windows without double counting.
- Validate keys, NULLs, totals, date boundaries, and result-level differences.
- Document findings, assumptions, reproducibility, and limitations honestly.

## Workflow

1. Run [00-warmup.sql](00-warmup.sql) and record server and Chinook provenance.
2. Save learner queries in [exercises.sql](exercises.sql) or a clearly named SQL file.
3. Record findings and validation in [notes.md](notes.md).
4. Consult [reference-solutions.sql](reference-solutions.sql) only after an attempt.
5. Keep all Chinook operations read-only.

## Concepts

- Invoice-header measures and invoice-line measures have different grains.
- Billing country is not necessarily current customer country; no currency conversion is implied.
- Use row counts, key-level comparisons, and aggregate reconciliation together.
- Chinook is a sample database; findings are not automatically representative of a real business.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Profile table row counts, NULLs, key uniqueness, FK coverage | Enumerate exceptions; no fabricated counts |
| 02 | Which billing countries contribute most revenue? | Totals reconcile to invoice baseline |
| 03 | Which customers have highest spend and purchase frequency? | One row per customer; count invoice totals once |
| 04 | Which genres/tracks drive invoice-line revenue? | Line grain; reconcile selected line revenue |
| 05 | Monthly revenue trend with explicit date boundaries | No overlap/gap; reconcile included invoices |
| 06 | Rank customers or tracks and explain ties | Ranking policy and deterministic display ordering |
| 07 | Compare window output with independently grouped baseline | Same grain and exact DECIMAL values |
| 08 | Solve above-average spend, anti-join, or top-N-per-group challenge | Alternative explained with NULL/tie behavior |
| 09 | Perform source-to-result checks beyond row counts | Keys, sums, NULLs, anti-join and mismatch query |
| 10 | Present three findings with limitations and reproduction notes | Claims link to saved query evidence and caveats |

## Stretch

Add a cohort retention question if the dataset supports a meaningful definition; document that an invoice-level proxy is not necessarily customer activity or subscription retention.

## Important SQL Pitfalls & Edge Cases

Never sum `Invoice.Total` after joining to `InvoiceLine`; it repeats per line. Choose invoice-header or line-derived revenue and keep the grain consistent. `COUNT(*)` and `COUNT(column)` differ with NULL. Use DECIMAL without early rounding and half-open date intervals. `DISTINCT` does not fix a many-to-many join. Ranking needs explicit tie semantics and final order. Equal output counts do not prove equal data; compare keys and values. State dataset and currency limitations.

```sql
SELECT COUNT(*) AS invoice_count, SUM(Total) AS invoice_revenue
FROM Invoice;

SELECT BillingCountry, COUNT(*) AS invoice_count, SUM(Total) AS revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC, BillingCountry;

SELECT SUM(country_revenue) AS grouped_revenue
FROM (
    SELECT BillingCountry, SUM(Total) AS country_revenue
    FROM Invoice
    GROUP BY BillingCountry
) AS country_totals;
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Dataset | [Chinook upstream](https://github.com/lerocha/chinook-database) | Dataset provenance and schema variants | Core |
| Documentation | [MySQL 8.0 SELECT](https://dev.mysql.com/doc/refman/8.0/en/select.html) | Reference for final query review | Core |

## Done when

- [ ] Three business questions answered with saved queries.
- [ ] Each result has stated grain and reproducible filters.
- [ ] Revenue/counts reconcile; key and NULL checks recorded.
- [ ] Advanced challenge solution and alternative explained.
- [ ] Findings include evidence, assumptions, limitations, and one corrected mistake.


## S14 retail application

Continue with the [Olist decision memo](olist/README.md) to apply the same checks to real retail data.
