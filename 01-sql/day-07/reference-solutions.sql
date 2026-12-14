-- Reference query patterns only; capstone findings must be based on actual runs.
-- E01: basic referential-integrity and uniqueness checks.
SELECT COUNT(*) AS invoice_count,
       COUNT(Total) AS invoices_with_total,
       COUNT(*) - COUNT(Total) AS missing_totals,
       SUM(Total) AS invoice_revenue
FROM Invoice;

SELECT c.CustomerId, COUNT(*) AS duplicate_rows
FROM Customer AS c
GROUP BY c.CustomerId
HAVING COUNT(*) > 1;

SELECT i.CustomerId AS invoice_customer_without_customer
FROM Invoice AS i
LEFT JOIN Customer AS c ON c.CustomerId = i.CustomerId
WHERE c.CustomerId IS NULL;

SELECT il.InvoiceId AS invoice_line_without_invoice
FROM InvoiceLine AS il
LEFT JOIN Invoice AS i ON i.InvoiceId = il.InvoiceId
WHERE i.InvoiceId IS NULL;

-- E02: one row per billing country; sums should reconcile to Invoice.Total.
SELECT BillingCountry, COUNT(*) AS invoice_count, SUM(Total) AS revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC, BillingCountry;

-- E03: one row per customer; aggregate Invoice before any line join.
SELECT c.CustomerId, c.FirstName, c.LastName,
       COUNT(i.InvoiceId) AS invoice_count,
       COALESCE(SUM(i.Total), 0) AS lifetime_invoice_spend
FROM Customer AS c
LEFT JOIN Invoice AS i ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId, c.FirstName, c.LastName
ORDER BY lifetime_invoice_spend DESC, c.CustomerId;

-- E04: one row per genre using invoice-line amounts.
SELECT g.GenreId, g.Name AS genre_name,
       SUM(il.UnitPrice * il.Quantity) AS line_revenue
FROM InvoiceLine AS il
JOIN Track AS t ON t.TrackId = il.TrackId
JOIN Genre AS g ON g.GenreId = t.GenreId
GROUP BY g.GenreId, g.Name
ORDER BY line_revenue DESC, g.GenreId;

-- E05: cover the full observed range. Calendar rows preserve zero months.
WITH RECURSIVE months(m, last_m) AS (
    SELECT CAST(DATE_FORMAT(MIN(InvoiceDate),'%Y-%m-01') AS DATE),
           CAST(DATE_FORMAT(MAX(InvoiceDate),'%Y-%m-01') AS DATE)
    FROM Invoice HAVING COUNT(*) > 0
    UNION ALL
    SELECT m + INTERVAL 1 MONTH, last_m FROM months WHERE m < last_m
)
SELECT m, COUNT(i.InvoiceId) AS invoice_count, COALESCE(SUM(i.Total),0) AS revenue
FROM months LEFT JOIN Invoice i ON i.InvoiceDate >= m AND i.InvoiceDate < m + INTERVAL 1 MONTH
GROUP BY m ORDER BY m;

-- E06: rank customers by spend; tie policy and final order are separate.
WITH customer_spend AS (
    SELECT CustomerId, SUM(Total) AS spend
    FROM Invoice GROUP BY CustomerId
)
SELECT CustomerId, spend,
       RANK() OVER (ORDER BY spend DESC) AS spend_rank
FROM customer_spend
ORDER BY spend DESC, CustomerId;

-- E07: one row per customer per invoice, running totals with explicit ROWS.
SELECT CustomerId, InvoiceId, InvoiceDate, Total,
       SUM(Total) OVER (
           PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_customer_spend
FROM Invoice;

-- E07 check: the final running amount must equal the independently grouped sum.
WITH w AS (
    SELECT CustomerId,
           ROW_NUMBER() OVER(PARTITION BY CustomerId ORDER BY InvoiceDate DESC, InvoiceId DESC) AS last_n,
           SUM(Total) OVER(PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId ROWS UNBOUNDED PRECEDING) AS running
    FROM Invoice
), g AS (SELECT CustomerId, SUM(Total) AS baseline FROM Invoice GROUP BY CustomerId)
SELECT g.CustomerId, g.baseline, w.running
FROM g LEFT JOIN w ON w.CustomerId=g.CustomerId AND w.last_n=1
WHERE w.CustomerId IS NULL OR NOT (g.baseline <=> w.running);

-- E08: equivalent above-average spend solutions for interview practice.
SELECT CustomerId, SUM(Total) AS spend
FROM Invoice
GROUP BY CustomerId
HAVING SUM(Total) > (
    SELECT AVG(customer_spend.spend)
    FROM (
        SELECT CustomerId, SUM(Total) AS spend
        FROM Invoice
        GROUP BY CustomerId
    ) AS customer_spend
)
ORDER BY spend DESC, CustomerId;

WITH customer_spend AS (
    SELECT CustomerId, SUM(Total) AS spend
    FROM Invoice
    GROUP BY CustomerId
)
SELECT CustomerId, spend
FROM customer_spend
WHERE spend > (SELECT AVG(spend) FROM customer_spend)
ORDER BY spend DESC, CustomerId;

-- E09: reconcile country aggregates independently and report mismatches.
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
             d.invoice_count <=> j.invoice_count AS counts_match,
             d.revenue <=> j.revenue AS revenue_matches
FROM direct_totals AS d
LEFT JOIN joined_totals AS j
    ON d.BillingCountry <=> j.BillingCountry
WHERE NOT (d.invoice_count <=> j.invoice_count)
     OR NOT (d.revenue <=> j.revenue)
ORDER BY d.BillingCountry;

-- E10: evidence queries for candidate findings. Execute and record actual
-- outputs, checks, and caveats in notes.md; this file asserts no results.
SELECT BillingCountry, SUM(Total) AS invoice_revenue
FROM Invoice
GROUP BY BillingCountry
ORDER BY invoice_revenue DESC, BillingCountry
LIMIT 3;

SELECT CustomerId, COUNT(*) AS invoice_count, SUM(Total) AS lifetime_spend
FROM Invoice
GROUP BY CustomerId
ORDER BY lifetime_spend DESC, CustomerId
LIMIT 3;

SELECT g.GenreId, g.Name AS genre_name,
       SUM(il.UnitPrice * il.Quantity) AS line_revenue
FROM InvoiceLine AS il
JOIN Track AS t ON t.TrackId = il.TrackId
JOIN Genre AS g ON g.GenreId = t.GenreId
GROUP BY g.GenreId, g.Name
ORDER BY line_revenue DESC, g.GenreId
LIMIT 3;
