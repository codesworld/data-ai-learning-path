-- Read-only reference queries. Lab DDL is in practice-setup.sql.
-- E01: key metadata for the selected schema.
SELECT TABLE_NAME, COLUMN_NAME, CONSTRAINT_NAME, REFERENCED_TABLE_NAME,
       REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = DATABASE()
  AND TABLE_NAME IN ('Customer', 'Invoice', 'InvoiceLine')
ORDER BY TABLE_NAME, CONSTRAINT_NAME, ORDINAL_POSITION;

-- E02: key metadata plus documented grain for the Chinook tables.
-- Customer: one row per customer, PK CustomerId.
-- Invoice: one row per invoice, PK InvoiceId, FK CustomerId -> Customer.
-- InvoiceLine: one row per invoice line, PK InvoiceLineId,
-- FK InvoiceId -> Invoice and FK TrackId -> Track.
SELECT tc.TABLE_NAME, tc.CONSTRAINT_TYPE, kcu.COLUMN_NAME,
       kcu.REFERENCED_TABLE_NAME, kcu.REFERENCED_COLUMN_NAME
FROM information_schema.TABLE_CONSTRAINTS AS tc
JOIN information_schema.KEY_COLUMN_USAGE AS kcu
  ON kcu.CONSTRAINT_SCHEMA = tc.CONSTRAINT_SCHEMA
 AND kcu.TABLE_NAME = tc.TABLE_NAME
 AND kcu.CONSTRAINT_NAME = tc.CONSTRAINT_NAME
WHERE tc.CONSTRAINT_SCHEMA = DATABASE()
  AND tc.TABLE_NAME IN ('Customer', 'Invoice', 'InvoiceLine')
  AND tc.CONSTRAINT_TYPE IN ('PRIMARY KEY', 'FOREIGN KEY')
ORDER BY tc.TABLE_NAME, tc.CONSTRAINT_TYPE, kcu.ORDINAL_POSITION;

-- E03: repeated item attributes at line grain illustrate a normalization
-- anomaly: changing an item's name/price requires consistent line updates.
-- A normalized design stores item attributes once in a product dimension and
-- references its key from each line. This read-only lab query changes nothing.
SELECT item_name, COUNT(*) AS line_occurrences,
       COUNT(DISTINCT unit_price) AS distinct_prices
FROM sql_curriculum_day05_lab.lab_order_lines
GROUP BY item_name
ORDER BY item_name;

-- E04: run these one at a time in sql_curriculum_day05_lab after setup.
-- Each statement is expected to fail without inserting a row.
-- Duplicate primary key:
-- INSERT INTO sql_curriculum_day05_lab.lab_orders
-- VALUES (101, 1, '2025-03-01 09:00:00', 'paid');
-- Invalid foreign key:
-- INSERT INTO sql_curriculum_day05_lab.lab_orders
-- VALUES (999, 999, '2025-03-01 09:00:00', 'paid');
-- Confirm the seed count remains three after each attempted statement:
SELECT COUNT(*) AS lab_order_count
FROM sql_curriculum_day05_lab.lab_orders;

-- E05: plan for the indexed customer_id predicate; plans are estimates.
EXPLAIN SELECT order_id, customer_id, order_date
FROM sql_curriculum_day05_lab.lab_orders
WHERE customer_id = 1;

-- E06: this predicate does not match the leading customer_id index column.
EXPLAIN SELECT order_id, customer_id, order_date
FROM sql_curriculum_day05_lab.lab_orders
WHERE order_date >= '2025-01-01' AND order_date < '2026-01-01';

-- E07: run only after reviewing the lab setup script.
SELECT * FROM sql_curriculum_day05_lab.lab_order_totals ORDER BY order_id;

-- E08: read-only procedure; compare with SELECT COUNT(*) FROM lab_orders.
CALL sql_curriculum_day05_lab.lab_count_orders();

-- E09: compare non-sargable year extraction with an observed half-open year.
WITH year_bounds AS (
    SELECT YEAR(MIN(InvoiceDate)) AS first_year
    FROM Invoice
)
SELECT i.InvoiceId, i.InvoiceDate, i.Total
FROM Invoice AS i
CROSS JOIN year_bounds AS b
WHERE YEAR(i.InvoiceDate) = b.first_year
ORDER BY i.InvoiceDate, i.InvoiceId;

WITH year_bounds AS (
    SELECT YEAR(MIN(InvoiceDate)) AS first_year
    FROM Invoice
)
SELECT i.InvoiceId, i.InvoiceDate, i.Total
FROM Invoice AS i
CROSS JOIN year_bounds AS b
WHERE i.InvoiceDate >= MAKEDATE(b.first_year, 1)
  AND i.InvoiceDate < MAKEDATE(b.first_year + 1, 1)
ORDER BY i.InvoiceDate, i.InvoiceId;

-- E10: compatible estimated-plan fallback for MySQL 8.0.16+.
EXPLAIN FORMAT=JSON
SELECT order_id, customer_id, order_date
FROM sql_curriculum_day05_lab.lab_orders
WHERE customer_id = 1;

-- On MySQL 8.0.18+, EXPLAIN ANALYZE may be used for actual plan data.
-- It executes the bounded SELECT; do not run on a mutating statement.

-- E11: normalization explanation for the lab's sales-order facts.
-- 1NF: one atomic item and quantity per order-line row; no repeating item list.
-- 2NF: in a composite-key line table, line-specific facts depend on both the
-- order and line number; product description/standard price belong to Product.
-- 3NF: customer attributes depend on CustomerId, not transitively on OrderId.
-- A normalized design therefore separates Customer, Order, Product, OrderLine.
SELECT item_name, COUNT(*) AS repeated_line_facts,
       COUNT(DISTINCT unit_price) AS distinct_unit_prices
FROM sql_curriculum_day05_lab.lab_order_lines
GROUP BY item_name
ORDER BY item_name;

-- E12: star schema sketch at invoice-line grain (conceptual, no DDL).
-- FactSalesLine(InvoiceId, InvoiceLineId, CustomerKey, TrackKey, DateKey,
--               Quantity, UnitPrice, ExtendedAmount)
-- DimCustomer(CustomerKey, CustomerId, country, ...)
-- DimTrack(TrackKey, TrackId, title, album, artist, genre, ...)
-- DimDate(DateKey, calendar_date, month, quarter, year, ...)
-- InvoiceLineId is the fact grain; ExtendedAmount is additive. Keep invoice
-- header totals in a separate invoice-grain fact to avoid repeating measures.
SELECT COUNT(*) AS sample_line_grain,
       SUM(quantity * unit_price) AS sample_extended_amount
FROM sql_curriculum_day05_lab.lab_order_lines;

-- E13: the existing secondary index is (customer_id, order_date). InnoDB
-- stores the primary key in secondary-index entries, so this may be covering.
EXPLAIN SELECT order_id, customer_id, order_date
FROM sql_curriculum_day05_lab.lab_orders
WHERE customer_id = 1;

-- E14: calculate observed selectivity; do not infer it from plan estimates.
SELECT 'customer_id = 1' AS predicate,
       SUM(customer_id = 1) AS matching_rows,
       COUNT(*) AS total_rows,
       ROUND(100.0 * SUM(customer_id = 1) / NULLIF(COUNT(*), 0), 2)
           AS selectivity_percent
FROM sql_curriculum_day05_lab.lab_orders
UNION ALL
SELECT 'status = paid',
       SUM(status = 'paid'),
       COUNT(*),
       ROUND(100.0 * SUM(status = 'paid') / NULLIF(COUNT(*), 0), 2)
FROM sql_curriculum_day05_lab.lab_orders;
