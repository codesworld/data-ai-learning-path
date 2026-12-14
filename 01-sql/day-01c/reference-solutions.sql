-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE Chinook;

-- E01. Inspect first and last invoice dates.
-- Choose a covered month for further tests.
SELECT MIN(InvoiceDate),MAX(InvoiceDate)
FROM Invoice;

-- E02. Return January 2010 invoices in chronological order.
-- Exclude February midnight.
SELECT InvoiceId,InvoiceDate
FROM Invoice
WHERE InvoiceDate>='2010-01-01' AND InvoiceDate<'2010-02-01'
ORDER BY InvoiceDate,InvoiceId;

-- E03. Show the last day of February 2024 and the next period start.
-- Expect a leap day and March 1.
SELECT LAST_DAY('2024-02-01'),DATE_ADD('2024-02-01',INTERVAL 1 MONTH);

-- E04. Compare dates crossed with complete hours over midnight.
-- Two minutes cross a date but complete no hour.
SELECT DATEDIFF('2024-01-02 00:01','2024-01-01 23:59'),TIMESTAMPDIFF(HOUR,'2024-01-01 23:59','2024-01-02 00:01');

-- E05. Convert 23:30 UTC to a fixed offset two hours ahead.
-- Confirm the calendar date changes.
SELECT CONVERT_TZ('2024-01-01 23:30:00','+00:00','+02:00');

-- E06. Compare ordinary and null-safe equality.
-- Expect UNKNOWN and true respectively.
SELECT NULL=NULL AS ordinary_eq,NULL<=>NULL AS safe_eq;

-- E07. Calculate a percentage with zero denominator.
-- Leave the undefined result NULL.
SELECT 100.0*3/NULLIF(0,0) AS undefined_pct;

-- E08. Produce the first day and exclusive upper bound of every invoiced month.
-- Do not merge months from separate years.
SELECT DISTINCT DATE_FORMAT(InvoiceDate,'%Y-%m-01') AS month_start,DATE_ADD(LAST_DAY(InvoiceDate),INTERVAL 1 DAY) AS next_month
FROM Invoice
ORDER BY month_start;
