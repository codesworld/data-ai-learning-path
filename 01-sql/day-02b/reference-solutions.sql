-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE Chinook;

-- E01. Count invoice headers and sum sales.
-- Record the control totals.
SELECT COUNT(*) AS invoices,SUM(Total) AS revenue
FROM Invoice;

-- E02. Measure header duplication after joining invoice lines.
-- Compare joined row count with distinct invoices.
SELECT COUNT(*) AS joined_rows,COUNT(DISTINCT i.InvoiceId) AS invoices,SUM(i.Total) AS inflated
FROM Invoice i
JOIN InvoiceLine l USING(InvoiceId);

-- E03. Find the five invoices with the most lines.
-- Break ties by invoice ID.
SELECT InvoiceId,COUNT(*) AS n
FROM InvoiceLine
GROUP BY InvoiceId
ORDER BY n DESC,InvoiceId
LIMIT 5;

-- E04. Count invoices above 15 for every customer.
-- Customers without matches must remain.
SELECT c.CustomerId,COUNT(i.InvoiceId) AS n
FROM Customer c
LEFT JOIN Invoice i ON i.CustomerId=c.CustomerId AND i.Total>15
GROUP BY c.CustomerId
ORDER BY c.CustomerId;

-- E05. Find headers with missing lines or different line totals.
-- Compare exact decimals at invoice grain.
SELECT i.InvoiceId,i.Total,x.v
FROM Invoice i
LEFT JOIN (SELECT InvoiceId,SUM(Quantity*UnitPrice) v
FROM InvoiceLine
GROUP BY InvoiceId) x USING(InvoiceId)
WHERE NOT(i.Total<=>x.v)
ORDER BY i.InvoiceId;

-- E06. Emulate full outer coverage of customer and billing countries.
-- Each distinct country appears once including right-only keys.
SELECT c.Country AS customer_country,i.BillingCountry
FROM (SELECT DISTINCT Country
FROM Customer) c
LEFT JOIN (SELECT DISTINCT BillingCountry
FROM Invoice) i ON c.Country=i.BillingCountry
UNION ALL SELECT NULL,i.BillingCountry
FROM (SELECT DISTINCT BillingCountry
FROM Invoice) i
LEFT JOIN (SELECT DISTINCT Country
FROM Customer) c ON c.Country=i.BillingCountry
WHERE c.Country IS NULL;

-- E07. Report customers with at least one large invoice without multiplying them.
-- Compare IDs with exercise 4 where n is positive.
SELECT DISTINCT c.CustomerId
FROM Customer c
JOIN Invoice i ON i.CustomerId=c.CustomerId
WHERE i.Total>15
ORDER BY c.CustomerId;

-- E08. Reconcile gross sales after rolling up lines first.
-- Compare both measures to exercise 1.
SELECT COUNT(*) AS invoices,SUM(i.Total) AS headers,SUM(x.v) AS lines_total
FROM Invoice i
LEFT JOIN (SELECT InvoiceId,SUM(Quantity*UnitPrice) v
FROM InvoiceLine
GROUP BY InvoiceId) x USING(InvoiceId);
