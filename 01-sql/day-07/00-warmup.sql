-- Day 07: read-only Chinook profiling. Run before choosing capstone questions.
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;
SELECT 'Customer' AS table_name, COUNT(*) AS row_count FROM Customer
UNION ALL SELECT 'Invoice', COUNT(*) FROM Invoice
UNION ALL SELECT 'InvoiceLine', COUNT(*) FROM InvoiceLine
UNION ALL SELECT 'Track', COUNT(*) FROM Track;

SELECT COUNT(*) AS invoices,
       COUNT(Total) AS invoices_with_total,
       SUM(Total) AS invoice_revenue,
       MIN(InvoiceDate) AS first_invoice_date,
       MAX(InvoiceDate) AS last_invoice_date
FROM Invoice;

SELECT COUNT(*) AS invoice_lines,
       SUM(UnitPrice * Quantity) AS line_revenue
FROM InvoiceLine;
