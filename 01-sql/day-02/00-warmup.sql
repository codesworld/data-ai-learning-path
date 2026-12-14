-- Day 02: run one statement at a time in MySQL Workbench.
-- First double-click your existing Chinook schema in SCHEMAS.
-- All statements are read-only. Match table-name case to your installation.
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;
DESCRIBE Invoice;

SELECT InvoiceId, BillingCountry, Total
FROM Invoice
ORDER BY InvoiceId
LIMIT 10;

-- Record this baseline before grouping or filtering.
SELECT COUNT(*) AS invoice_count,
       SUM(Total) AS total_revenue,
       AVG(Total) AS average_invoice_value,
       COUNT(*) - COUNT(Total) AS missing_totals,
       COUNT(*) - COUNT(BillingCountry) AS missing_billing_countries
FROM Invoice;

-- Predict each bucket before running this boundary check.
SELECT Total,
       CASE
           WHEN Total IS NULL THEN 'Unknown'
           WHEN Total < 5 THEN 'Small'
           WHEN Total < 10 THEN 'Medium'
           ELSE 'Large'
       END AS invoice_bucket
FROM (
    SELECT 4.99 AS Total
    UNION ALL SELECT 5.00
    UNION ALL SELECT 9.99
    UNION ALL SELECT 10.00
    UNION ALL SELECT NULL
) AS boundary_examples
ORDER BY Total;
