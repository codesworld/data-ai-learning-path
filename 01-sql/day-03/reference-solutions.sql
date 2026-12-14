-- Reference examples. Attempt exercises.sql first. SELECT statements only.
-- E01: one row per invoice.
SELECT i.InvoiceId, i.InvoiceDate, c.CustomerId, c.FirstName, c.LastName, i.Total
FROM Invoice AS i
JOIN Customer AS c ON c.CustomerId = i.CustomerId
ORDER BY i.InvoiceId;

-- E02: one row per invoice line.
SELECT il.InvoiceId, il.InvoiceLineId, t.TrackId, t.Name, il.Quantity, il.UnitPrice
FROM InvoiceLine AS il
JOIN Track AS t ON t.TrackId = il.TrackId
ORDER BY il.InvoiceId, il.InvoiceLineId;

-- E03: compare amounts at invoice grain; line values repeat invoice header totals.
SELECT i.InvoiceId, i.Total AS header_total,
       SUM(il.UnitPrice * il.Quantity) AS line_total,
       i.Total - SUM(il.UnitPrice * il.Quantity) AS difference
FROM Invoice AS i
LEFT JOIN InvoiceLine AS il ON il.InvoiceId = i.InvoiceId
GROUP BY i.InvoiceId, i.Total
ORDER BY i.InvoiceId;

-- E04: preserve customers with no invoices.
SELECT c.CustomerId, c.FirstName, c.LastName, COUNT(i.InvoiceId) AS invoice_count
FROM Customer AS c
LEFT JOIN Invoice AS i ON i.CustomerId = c.CustomerId
GROUP BY c.CustomerId, c.FirstName, c.LastName
ORDER BY c.CustomerId;

-- E05: scalar aggregate subquery returns one value.
SELECT InvoiceId, CustomerId, Total
FROM Invoice
WHERE Total > (SELECT AVG(Total) FROM Invoice)
ORDER BY Total DESC, InvoiceId;

-- E06: one row per matching customer, regardless of invoice count.
SELECT c.CustomerId, c.FirstName, c.LastName
FROM Customer AS c
WHERE EXISTS (SELECT 1 FROM Invoice AS i WHERE i.CustomerId = c.CustomerId)
ORDER BY c.CustomerId;

-- E07: robust anti-match. A NULL in a NOT IN subquery can poison the result.
SELECT c.CustomerId, c.FirstName, c.LastName
FROM Customer AS c
WHERE NOT EXISTS (SELECT 1 FROM Invoice AS i WHERE i.CustomerId = c.CustomerId)
ORDER BY c.CustomerId;
SELECT 3 AS candidate
WHERE 3 NOT IN (SELECT value FROM (SELECT 1 AS value UNION ALL SELECT NULL) AS x);
SELECT 3 AS candidate
WHERE NOT EXISTS (
    SELECT 1 FROM (SELECT 1 AS value UNION ALL SELECT NULL) AS x WHERE x.value = 3
);

-- E08: customer grain; average uses only customers with invoice rows.
WITH customer_totals AS (
    SELECT c.CustomerId, c.FirstName, c.LastName, COALESCE(SUM(i.Total), 0) AS spend
    FROM Customer AS c
    LEFT JOIN Invoice AS i ON i.CustomerId = c.CustomerId
    GROUP BY c.CustomerId, c.FirstName, c.LastName
)
SELECT CustomerId, FirstName, LastName, spend
FROM customer_totals
WHERE spend > (SELECT AVG(spend) FROM customer_totals)
ORDER BY spend DESC, CustomerId;

-- E09: labels prevent equal names from being mistaken for duplicate people.
SELECT 'customer' AS person_type, FirstName, LastName FROM Customer
UNION ALL
SELECT 'employee' AS person_type, FirstName, LastName FROM Employee
ORDER BY person_type, LastName, FirstName;

SELECT 'customer' AS person_type, FirstName, LastName FROM Customer
UNION
SELECT 'employee' AS person_type, FirstName, LastName FROM Employee
ORDER BY person_type, LastName, FirstName;

-- E10: bounded recursion.
WITH RECURSIVE number_series AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM number_series WHERE n < 10
)
SELECT n FROM number_series ORDER BY n;

-- E11: hierarchy traversal, with a depth cap and a delimited cycle guard.
WITH RECURSIVE employee_hierarchy AS (
    SELECT e.EmployeeId, e.ReportsTo, e.FirstName, e.LastName,
        0 AS hierarchy_depth,
        CAST(CONCAT('/', e.EmployeeId, '/') AS CHAR(1000)) AS employee_path
    FROM Employee AS e
    WHERE e.ReportsTo IS NULL

    UNION ALL

    SELECT child.EmployeeId, child.ReportsTo, child.FirstName, child.LastName,
        parent.hierarchy_depth + 1,
        CONCAT(parent.employee_path, child.EmployeeId, '/')
    FROM employee_hierarchy AS parent
    JOIN Employee AS child ON child.ReportsTo = parent.EmployeeId
    WHERE parent.hierarchy_depth < 20
      AND LOCATE(CONCAT('/', child.EmployeeId, '/'), parent.employee_path) = 0
)
SELECT EmployeeId, ReportsTo, FirstName, LastName, hierarchy_depth, employee_path
FROM employee_hierarchy
ORDER BY hierarchy_depth, ReportsTo, EmployeeId;


-- Extension 1. Find shared customer and employee country values. MySQL 8.0.31+
SELECT Country
FROM Customer INTERSECT SELECT Country
FROM Employee
ORDER BY Country;


-- Extension 2. Return customer countries absent from Employee. MySQL 8.0.31+
SELECT Country
FROM Customer EXCEPT SELECT Country
FROM Employee
ORDER BY Country;
