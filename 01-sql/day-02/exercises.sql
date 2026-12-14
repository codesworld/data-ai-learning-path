-- Day 02: write your own solutions below. Select Chinook in Workbench first.
-- State each query's output grain. Record actual results/checks in notes.md.
-- E01: Invoice counts by BillingCountry, ordered by country ascending.
-- TODO

-- E02: Invoice count, revenue and average invoice value by billing country.
-- Order by revenue descending, country ascending; keep full precision.
-- TODO

-- E03: Top five billing countries by revenue, with country as tie-breaker.
-- TODO

-- E04: Countries with at least 10 invoices; show country and count.
-- Order by count descending, country ascending.
-- TODO

-- E05: Keep invoices with Total >= 5, then group by billing country.
-- Show count/revenue; retain groups with revenue >= 100.
-- Order by revenue descending, country ascending.
-- TODO

-- E06: Show invoice ID, country, Total and a CASE bucket, ordered by ID.
-- Small: < 5; Medium: >= 5 and < 10; Large: >= 10; Unknown: NULL.
-- TODO

-- E07: Invoice count and revenue by the E06 bucket; order by bucket name.
-- TODO

-- E08: Per country, count all invoices and those with Total >= 10.
-- Order by country ascending.
-- TODO

-- E09: Per country, percentage of all invoices with Total >= 10.
-- Round to two decimals; order by percentage descending, country ascending.
-- TODO

-- E10: Return overall and summed country counts/revenue side by side.
-- Hint: use a derived table (a SELECT inside FROM) for the country groups.
-- Scalar subqueries (SELECT expressions) can supply the overall baselines.
-- TODO

-- Stretch: Per country, count each of the four buckets in separate columns.
-- Include COUNT(*) and verify that the bucket counts add up to it.
-- TODO

-- E11: Compare customer/invoice INNER and LEFT joins; count invoices per customer.
-- Keep customers without invoices and explain COUNT(*) versus COUNT(InvoiceId).
-- TODO

-- E12: Return source and grouped invoice counts/revenue, then compare a
-- key-level country summary rather than relying only on matching row counts.
-- TODO

-- E13: Write five read-only join patterns: Employee self join via ReportsTo,
-- CROSS JOIN, non-equi invoice pairs, customer semi-join, customer anti-join.
-- State grain and constrain potentially large results.
-- TODO

-- E14: Revenue by BillingCountry WITH ROLLUP; use GROUPING() to label totals.
-- Explain source NULL versus rollup-generated NULL.
-- TODO


-- Extension 1. Pivot invoice counts below 5 and at least 5 by billing country. MySQL 8.0.31+
-- TODO
