-- Day 04: read-only MySQL 8.0+ window examples using Chinook.
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;

SELECT InvoiceId, CustomerId, InvoiceDate, Total,
       ROW_NUMBER() OVER (
           PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId
       ) AS customer_invoice_number,
       LAG(Total) OVER (
           PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId
       ) AS previous_total
FROM Invoice
ORDER BY CustomerId, InvoiceDate, InvoiceId
LIMIT 20;
