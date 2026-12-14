-- Reference examples, not evidence of completed learning.
-- Try exercises.sql first. Select the correct schema in Workbench.
-- E01
SELECT CustomerId, FirstName, LastName, Country
FROM Customer ORDER BY CustomerId LIMIT 10;

-- E02
SELECT CustomerId, FirstName, LastName, Country
FROM Customer WHERE Country = 'Brazil' ORDER BY CustomerId;

-- E03
SELECT DISTINCT Country FROM Customer ORDER BY Country;

-- E04: one minute = 60,000 milliseconds.
SELECT TrackId, Name, Milliseconds, ROUND(Milliseconds / 60000.0, 2) AS minutes
FROM Track
WHERE Milliseconds > 300000
ORDER BY Milliseconds DESC, TrackId ASC;

-- E05
SELECT InvoiceId, CustomerId, InvoiceDate, Total
FROM Invoice ORDER BY Total DESC, InvoiceId ASC LIMIT 10;

-- E06
SELECT CustomerId, FirstName, LastName, State
FROM Customer WHERE State IS NULL ORDER BY CustomerId;

-- E07: AND binds more tightly than OR; parentheses preserve intent.
SELECT CustomerId, Country, Company
FROM Customer
WHERE (Country = 'USA' OR Country = 'Canada') AND Company IS NOT NULL
ORDER BY CustomerId;

-- E08: LIKE's case behaviour depends on the column collation.
SELECT TrackId, Name
FROM Track WHERE Name LIKE '%love%' ORDER BY TrackId;

-- E09: keep full precision when validating; round only for presentation.
SELECT COUNT(*) AS invoice_count,
       SUM(Total) AS total_sales,
       AVG(Total) AS average_invoice_value,
       SUM(Total) / NULLIF(COUNT(*), 0) AS average_cross_check
FROM Invoice;

-- E10: COUNT(column) ignores NULL; COUNT(*) counts rows.
SELECT COUNT(*) AS customer_count, COUNT(Company) AS customers_with_company
FROM Customer;

-- Stretch
SELECT TrackId, Name, Milliseconds, UnitPrice
FROM Track WHERE UnitPrice >= 0.99
ORDER BY Milliseconds DESC, TrackId ASC LIMIT 3;

-- E11: derive an observed month so the sample adapts to the installed dataset.
WITH month_bounds AS (
                SELECT CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATETIME) AS month_start,
                                         DATE_ADD(CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATETIME),
                                                                                INTERVAL 1 MONTH) AS next_month
                FROM Invoice
)
SELECT i.InvoiceId, i.InvoiceDate, i.Total
FROM Invoice AS i
CROSS JOIN month_bounds AS b
WHERE i.InvoiceDate >= b.month_start
        AND i.InvoiceDate < b.next_month
ORDER BY i.InvoiceDate, i.InvoiceId;

-- BETWEEN is inclusive at both ends, so this also admits next_month midnight.
WITH month_bounds AS (
        SELECT CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATETIME) AS month_start,
                   DATE_ADD(CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATETIME),
                                        INTERVAL 1 MONTH) AS next_month
        FROM Invoice
)
SELECT i.InvoiceId, i.InvoiceDate, i.Total
FROM Invoice AS i
CROSS JOIN month_bounds AS b
WHERE i.InvoiceDate BETWEEN b.month_start AND b.next_month
ORDER BY i.InvoiceDate, i.InvoiceId;

-- E12: NOT IN is UNKNOWN when the subquery has NULL; NOT EXISTS is robust.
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

SELECT NULL = NULL AS ordinary_equality,
             NULL <=> NULL AS null_safe_equality,
             5 <=> NULL AS value_vs_null;

-- E13: logical order explains why the SELECT alias is not available in WHERE.
WITH year_bounds AS (
                SELECT YEAR(MIN(InvoiceDate)) AS first_year
                FROM Invoice
)
SELECT BillingCountry, COUNT(*) AS invoice_count
FROM Invoice
CROSS JOIN year_bounds
WHERE InvoiceDate >= MAKEDATE(first_year, 1)
        AND InvoiceDate < MAKEDATE(first_year + 1, 1)
GROUP BY BillingCountry
HAVING COUNT(*) >= 1
ORDER BY invoice_count DESC, BillingCountry
LIMIT 5;

-- E14: preserve missing-value semantics and filter dates without wrapping them.
SELECT COALESCE(NULL, 'unknown') AS coalesce_example,
       IFNULL(NULL, 'unknown') AS ifnull_example,
       NULLIF('', '') AS null_for_blank,
       CONCAT(COALESCE(FirstName, ''), ' ', COALESCE(LastName, '')) AS full_name,
       CHAR_LENGTH(FirstName) AS first_name_length,
       LOWER(TRIM(Email)) AS normalized_email,
       YEAR(InvoiceDate) AS invoice_year,
       DATE_FORMAT(InvoiceDate, '%Y-%m') AS invoice_month
FROM Customer
JOIN Invoice USING (CustomerId)
WHERE InvoiceDate >= '2009-01-01' AND InvoiceDate < '2010-01-01'
LIMIT 10;
