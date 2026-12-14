-- Day 05: read-only MySQL metadata and plan checks.
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;
SHOW CREATE TABLE Customer;
SHOW CREATE TABLE Invoice;
SHOW INDEX FROM Invoice;

EXPLAIN SELECT InvoiceId, InvoiceDate, Total
FROM Invoice
WHERE InvoiceDate >= '2021-01-01' AND InvoiceDate < '2022-01-01'
ORDER BY InvoiceDate, InvoiceId;
