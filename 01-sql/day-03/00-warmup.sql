-- Day 03: read-only MySQL 8.0+ checks. Select the existing Chinook schema.
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;
SELECT COUNT(*) AS customers FROM Customer;
SELECT COUNT(*) AS invoices FROM Invoice;
SELECT COUNT(*) AS invoice_lines FROM InvoiceLine;

-- Predict the output before running: one row per outer value, not match.
SELECT c.CustomerId,
       EXISTS (SELECT 1 FROM Invoice AS i WHERE i.CustomerId = c.CustomerId) AS has_invoice
FROM Customer AS c
ORDER BY c.CustomerId
LIMIT 10;

-- UNION removes duplicates; UNION ALL preserves both input rows.
SELECT 'same' AS sample_value UNION SELECT 'same';
SELECT 'same' AS sample_value UNION ALL SELECT 'same';
