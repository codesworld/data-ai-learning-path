# Day 01 — SQL foundations

## Status

**Not started.** Materials are prepared; queries have not been run against your local database.

## Goal

Explore Chinook and write correct foundational queries using filtering, ordering, NULL semantics, scalar functions, data types, and basic aggregates.

## Prerequisites

- MySQL Workbench connected to the existing Chinook schema.
- No prior SQL experience required.

## Estimated time

2–3 hours, including running queries and recording checks.

## Learning objectives

After this you can…
- Explain logical query processing order and distinguish filtering rows from filtering results.
- Use predicates, NULL tests, `IN`, `LIKE`, `BETWEEN`, `CASE`, and half-open date ranges.
- Explain three-valued logic, `NOT IN` with NULL, and MySQL's `<=>` operator.
- Select appropriate types, cast values, and explain DECIMAL/FLOAT and NULL aggregate behavior.

## Workflow

1. Select your Chinook schema in Workbench.
2. Run [00-warmup.sql](00-warmup.sql) statement by statement; record server/schema details in [notes.md](notes.md).
3. Solve [exercises.sql](exercises.sql) yourself. Run each query separately and save it.
4. Compare with [reference-solutions.sql](reference-solutions.sql) only after an attempt.
5. Record actual checks and findings in notes; update [progress](../../PROGRESS.md) only after completion evidence exists.

## Concepts

- `FROM`/`JOIN`, `WHERE`, grouping/`HAVING`, `SELECT`, `DISTINCT`, `ORDER BY`, and `LIMIT` are logically processed in that order (with `LIMIT` after ordering); this is a logical model, not a promise about the physical execution plan.
- `WHERE` keeps only predicates that evaluate TRUE; FALSE and UNKNOWN are filtered out.
- Use explicit columns, deterministic tie-breakers, and actual schema types. Chinook is read-only in this lesson.
- No hard-coded row counts are supplied because Chinook releases can differ.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | First 10 customers by CustomerId; show ID, first/last name, country | At most 10 rows; IDs ascending |
| 02 | Customers in Brazil, ordered by CustomerId | Every Country is Brazil |
| 03 | Distinct customer countries, alphabetically | No duplicate countries; NULL group noted if present |
| 04 | Tracks longer than 5 minutes; show minutes rounded to 2 decimals | Every Milliseconds > 300000; duration descending, ID ascending |
| 05 | Top 10 invoices by Total | Total descending; break ties with InvoiceId ascending |
| 06 | Customers whose State is missing | Use `IS NULL`, not `= NULL` |
| 07 | Customers in USA or Canada with Company present | Parenthesize OR; use `IS NOT NULL`; discuss blank strings |
| 08 | Tracks whose name contains 'love' | Record collation case sensitivity; `%` wildcard behavior |
| 09 | Invoice count, total sales and average invoice value | Compare SUM(Total)/COUNT(*) with unrounded AVG(Total) |
| 10 | Customer count and number with Company present | COUNT(Company) <= COUNT(*); explain NULL behavior |
| 11 | Choose an observed invoice month; filter with a half-open interval and compare with `BETWEEN` | Check boundaries; no following-month rows |
| 12 | On a derived set containing NULL, compare `NOT IN` with `NOT EXISTS` and ordinary equality with `<=>` | Explain UNKNOWN and the null-safe result |
| 13 | Trace logical processing order in a grouped invoice query; identify which clauses can see a SELECT alias | Explain FROM/WHERE/GROUP BY/HAVING/SELECT/DISTINCT/ORDER BY/LIMIT and why alias-in-WHERE is invalid |
| 14 | Apply COALESCE, IFNULL, NULLIF, string functions, and date functions to Chinook | Check NULL fallback, blank strings, and that date filters remain half-open |

The reference file also has a stretch query; keep it separate from the twelve numbered exercises.

## Stretch

Write a query for the three longest tracks priced at least 0.99. Specify a deterministic tie-breaker. Explain logical query order, and compare `COALESCE`, `IFNULL`, and `NULLIF` on derived values. Practice `CONCAT`, `CHAR_LENGTH`, `LOWER`, `TRIM`, `YEAR`, `MONTH`, `DATE_FORMAT`, and `DATEDIFF` with Chinook columns.

## Important SQL Pitfalls & Edge Cases

A predicate involving NULL is UNKNOWN, so `WHERE` excludes it. `IS NULL` is the correct test. MySQL's `<=>` is null-safe equality. `NOT IN` can return no rows when its subquery includes NULL; use `NOT EXISTS` when anti-match semantics are intended.

```sql
SELECT NULL = NULL AS ordinary_equality,
    NULL <=> NULL AS null_safe_equality,
    5 <=> NULL AS value_vs_null;

SELECT 3 AS candidate
WHERE 3 NOT IN (
    SELECT valueset.value
    FROM (SELECT 1 AS value UNION ALL SELECT NULL) AS valueset
);

SELECT 3 AS candidate
WHERE NOT EXISTS (
    SELECT 1
    FROM (SELECT 1 AS value UNION ALL SELECT NULL) AS valueset
    WHERE valueset.value = 3
);
```

`BETWEEN` includes both endpoints. For DATETIME values, a half-open interval includes every time on the final day and excludes the next period. DECIMAL is exact within its declared range; FLOAT is approximate. Casts can round, overflow, or coerce input depending on SQL mode. `LIKE` case sensitivity depends on collation. Logical query order does not mean SELECT aliases are available in WHERE.

`COALESCE` can take multiple arguments; `IFNULL` takes two. Replacing a missing amount with zero changes its meaning and affects averages. In MySQL `CONCAT` returns NULL if an argument is NULL, so decide whether to coalesce names first. Date functions applied to a date column in WHERE can prevent an index range scan; use a half-open range on the original column for filtering.

```sql
SELECT CAST(0.10 AS DECIMAL(10, 2)) + CAST(0.20 AS DECIMAL(10, 2)) AS exact_decimal,
    CAST(0.10 AS FLOAT) + CAST(0.20 AS FLOAT) AS approximate_float,
    1 / 2 AS decimal_division,
    1 DIV 2 AS integer_division,
    ROUND(2.5, 0) AS rounded_value;

WITH month_bounds AS (
    SELECT CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATETIME) AS month_start,
        DATE_ADD(CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATETIME),
            INTERVAL 1 MONTH) AS next_month
    FROM Invoice
)
SELECT i.InvoiceId, i.InvoiceDate
FROM Invoice AS i
CROSS JOIN month_bounds AS b
WHERE i.InvoiceDate >= b.month_start
    AND i.InvoiceDate < b.next_month;

SELECT COALESCE(NULL, 'fallback') AS coalesce_value,
    IFNULL(NULL, 'fallback') AS ifnull_value,
    NULLIF(1, 1) AS nullif_value,
    CONCAT(FirstName, ' ', LastName) AS customer_name,
    CHAR_LENGTH(FirstName) AS first_name_length,
    LOWER(TRIM(Email)) AS normalized_email,
    YEAR(InvoiceDate) AS invoice_year,
    MONTH(InvoiceDate) AS invoice_month,
    DATE_FORMAT(InvoiceDate, '%Y-%m') AS year_month,
    DATEDIFF(CURRENT_DATE, InvoiceDate) AS days_since_invoice
FROM Customer
JOIN Invoice USING (CustomerId)
LIMIT 5;
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Documentation | [MySQL 8.0 SELECT](https://dev.mysql.com/doc/refman/8.0/en/select.html) | Query clauses and logical behavior | Core |
| Documentation | [MySQL 8.0 flow control functions](https://dev.mysql.com/doc/refman/8.0/en/flow-control-functions.html) | `CASE`, `IFNULL`, `NULLIF`, and `COALESCE` | Core |

## Done when

- [ ] All fourteen exercises attempted and saved.
- [ ] Results checked against stated conditions.
- [ ] Server version and schema differences recorded.
- [ ] Three observations and one corrected mistake documented.
- [ ] Able to explain NULL, `NOT IN`, logical order, and deterministic ordering independently.


## Session navigation

[SQL index](../README.md) · [Next session](../day-01b/README.md)
