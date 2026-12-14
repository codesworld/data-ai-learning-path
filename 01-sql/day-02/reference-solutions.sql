-- Reference examples, not evidence of completed learning.
-- Try exercises.sql first. Select the correct schema in Workbench.
-- E01: one row per billing country.
SELECT BillingCountry, COUNT(*) AS invoice_count
FROM Invoice
GROUP BY BillingCountry
ORDER BY BillingCountry;

-- E02: one row per billing country. Do not round reconciliation values.
SELECT BillingCountry, COUNT(*) AS invoice_count,
       SUM(Total) AS revenue, AVG(Total) AS average_invoice_value
FROM Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC, BillingCountry ASC;

-- E03: one row per billing country, at most five countries.
SELECT BillingCountry, SUM(Total) AS revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC, BillingCountry ASC
LIMIT 5;

-- E04: one row per qualifying billing country.
SELECT BillingCountry, COUNT(*) AS invoice_count
FROM Invoice
GROUP BY BillingCountry
HAVING COUNT(*) >= 10
ORDER BY invoice_count DESC, BillingCountry ASC;

-- E05: one row per qualifying billing country, using filtered invoices.
SELECT BillingCountry, COUNT(*) AS invoice_count, SUM(Total) AS revenue
FROM Invoice
WHERE Total >= 5
GROUP BY BillingCountry
HAVING SUM(Total) >= 100
ORDER BY revenue DESC, BillingCountry ASC;

-- Check the row-filtered baseline against E05 with HAVING removed.
SELECT COUNT(*) AS invoice_count, SUM(Total) AS revenue
FROM Invoice
WHERE Total >= 5;

-- E06: one row per invoice. CASE stops at the first matching condition.
SELECT InvoiceId, BillingCountry, Total,
       CASE
           WHEN Total IS NULL THEN 'Unknown'
           WHEN Total < 5 THEN 'Small'
           WHEN Total < 10 THEN 'Medium'
           ELSE 'Large'
       END AS invoice_bucket
FROM Invoice
ORDER BY InvoiceId;

-- E07: one row per observed bucket. MySQL permits GROUP BY aliases.
SELECT CASE
           WHEN Total IS NULL THEN 'Unknown'
           WHEN Total < 5 THEN 'Small'
           WHEN Total < 10 THEN 'Medium'
           ELSE 'Large'
       END AS invoice_bucket,
       COUNT(*) AS invoice_count, SUM(Total) AS revenue
FROM Invoice
GROUP BY invoice_bucket
ORDER BY invoice_bucket;

-- E08: one row per billing country; ELSE 0 preserves zero-match counts.
SELECT BillingCountry, COUNT(*) AS invoice_count,
       SUM(CASE WHEN Total >= 10 THEN 1 ELSE 0 END) AS large_invoice_count
FROM Invoice
GROUP BY BillingCountry
ORDER BY BillingCountry;

-- E09: one row per billing country; denominator includes NULL totals.
SELECT BillingCountry,
       ROUND(100.0 * SUM(CASE WHEN Total >= 10 THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS large_invoice_percentage
FROM Invoice
GROUP BY BillingCountry
ORDER BY large_invoice_percentage DESC, BillingCountry ASC;

-- E10: one reconciliation row. Each inner row represents one country.
-- Scalar subqueries return the whole-table baselines for comparison.
SELECT (SELECT COUNT(*) FROM Invoice) AS overall_invoice_count,
       COALESCE(SUM(invoice_count), 0) AS grouped_invoice_count,
       (SELECT SUM(Total) FROM Invoice) AS overall_revenue,
       SUM(revenue) AS grouped_revenue
FROM (
    SELECT BillingCountry, COUNT(*) AS invoice_count, SUM(Total) AS revenue
    FROM Invoice
    GROUP BY BillingCountry
) AS country_totals;

-- E11: LEFT JOIN preserves every customer. COUNT(InvoiceId) returns zero
-- for an unmatched customer; COUNT(*) counts its NULL-extended row.
SELECT c.CustomerId, COUNT(i.InvoiceId) AS invoice_count
FROM Customer AS c
INNER JOIN Invoice AS i ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId
ORDER BY c.CustomerId;

SELECT c.CustomerId, COUNT(*) AS joined_rows,
       COUNT(i.InvoiceId) AS invoice_count
FROM Customer AS c
LEFT JOIN Invoice AS i ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId
ORDER BY c.CustomerId;

-- E12: independently aggregate Invoice and the one-to-one customer join.
-- A mismatch can expose dropped keys or an unintended join multiplier.
WITH direct_totals AS (
    SELECT BillingCountry, COUNT(*) AS invoice_count, SUM(Total) AS revenue
    FROM Invoice
    GROUP BY BillingCountry
), joined_totals AS (
    SELECT i.BillingCountry, COUNT(i.InvoiceId) AS invoice_count,
           SUM(i.Total) AS revenue
    FROM Invoice AS i
    JOIN Customer AS c ON c.CustomerId = i.CustomerId
    GROUP BY i.BillingCountry
)
SELECT d.BillingCountry,
       d.invoice_count AS direct_count,
       j.invoice_count AS joined_count,
       d.revenue AS direct_revenue,
       j.revenue AS joined_revenue,
       d.invoice_count <=> j.invoice_count AS counts_match,
       d.revenue <=> j.revenue AS revenue_matches
FROM direct_totals AS d
LEFT JOIN joined_totals AS j
    ON d.BillingCountry <=> j.BillingCountry
ORDER BY d.BillingCountry;

-- E13a: Employee self join; employees without a manager remain visible.
SELECT e.EmployeeId, e.FirstName, e.LastName, e.ReportsTo,
       m.FirstName AS manager_first_name, m.LastName AS manager_last_name
FROM Employee AS e
LEFT JOIN Employee AS m ON m.EmployeeId = e.ReportsTo
ORDER BY e.EmployeeId;

-- E13b: CROSS JOIN yields all four combinations.
SELECT country, bucket
FROM (SELECT 'US' AS country UNION ALL SELECT 'CA') AS countries
CROSS JOIN (SELECT 'small' AS bucket UNION ALL SELECT 'large') AS buckets
ORDER BY country, bucket;

-- E13c: one ordered pair per same-customer invoice pair; intentionally bounded.
SELECT earlier.CustomerId, earlier.InvoiceId AS earlier_invoice,
       later.InvoiceId AS later_invoice,
       earlier.InvoiceDate AS earlier_date, later.InvoiceDate AS later_date
FROM Invoice AS earlier
JOIN Invoice AS later
    ON later.CustomerId = earlier.CustomerId
   AND (later.InvoiceDate, later.InvoiceId) > (earlier.InvoiceDate, earlier.InvoiceId)
ORDER BY earlier.CustomerId, earlier.InvoiceDate, earlier.InvoiceId,
         later.InvoiceDate, later.InvoiceId
LIMIT 20;

-- E13d: semi-join returns each customer with a match once.
SELECT c.CustomerId, c.FirstName, c.LastName
FROM Customer AS c
WHERE EXISTS (SELECT 1 FROM Invoice AS i WHERE i.CustomerId = c.CustomerId)
ORDER BY c.CustomerId;

-- E13e: anti-join returns customers with no matching invoice.
SELECT c.CustomerId, c.FirstName, c.LastName
FROM Customer AS c
WHERE NOT EXISTS (SELECT 1 FROM Invoice AS i WHERE i.CustomerId = c.CustomerId)
ORDER BY c.CustomerId;

-- E14: GROUPING() labels the rollup row rather than conflating it with NULL.
SELECT BillingCountry,
       CASE WHEN GROUPING(BillingCountry) = 1 THEN 'ALL COUNTRIES'
            WHEN BillingCountry IS NULL THEN 'UNKNOWN COUNTRY'
            ELSE BillingCountry END AS country_label,
       SUM(Total) AS revenue,
       GROUPING(BillingCountry) AS is_rollup_row
FROM Invoice
GROUP BY BillingCountry WITH ROLLUP
ORDER BY is_rollup_row, BillingCountry;

-- Stretch: one row per country. The four buckets cover every invoice.
SELECT BillingCountry, COUNT(*) AS invoice_count,
       SUM(CASE WHEN Total < 5 THEN 1 ELSE 0 END) AS small_count,
       SUM(CASE WHEN Total >= 5 AND Total < 10 THEN 1 ELSE 0 END) AS medium_count,
       SUM(CASE WHEN Total >= 10 THEN 1 ELSE 0 END) AS large_count,
       SUM(CASE WHEN Total IS NULL THEN 1 ELSE 0 END) AS unknown_count
FROM Invoice
GROUP BY BillingCountry
ORDER BY BillingCountry;


-- Extension 1. Pivot invoice counts below 5 and at least 5 by billing country. MySQL 8.0.31+
SELECT BillingCountry,SUM(CASE WHEN Total<5 THEN 1 ELSE 0 END) AS small_n,SUM(CASE WHEN Total>=5 THEN 1 ELSE 0 END) AS other_n,COUNT(*) AS total_n
FROM Invoice
GROUP BY BillingCountry
ORDER BY BillingCountry;
