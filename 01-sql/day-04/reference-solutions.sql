-- Reference examples. Attempt exercises.sql first. Read-only.
-- E01
SELECT t.TrackId, t.Name, t.GenreId, t.UnitPrice,
       ROW_NUMBER() OVER (PARTITION BY t.GenreId ORDER BY t.UnitPrice DESC, t.TrackId) AS row_num
FROM Track AS t;

-- E02: ties share rank; DENSE_RANK does not leave a gap afterward.
SELECT TrackId, GenreId, UnitPrice,
       RANK() OVER (PARTITION BY GenreId ORDER BY UnitPrice DESC) AS price_rank,
       DENSE_RANK() OVER (PARTITION BY GenreId ORDER BY UnitPrice DESC) AS dense_price_rank
FROM Track
ORDER BY GenreId, UnitPrice DESC, TrackId;

-- E03: ROW_NUMBER yields no more than three rows per genre.
WITH ranked_tracks AS (
    SELECT TrackId, Name, GenreId, UnitPrice,
           ROW_NUMBER() OVER (PARTITION BY GenreId ORDER BY UnitPrice DESC, TrackId) AS row_num
    FROM Track
)
SELECT TrackId, Name, GenreId, UnitPrice, row_num
FROM ranked_tracks
WHERE row_num <= 3
ORDER BY GenreId, row_num;

-- E04: prior invoice values; one row per invoice.
SELECT InvoiceId, CustomerId, InvoiceDate, Total,
       LAG(InvoiceDate) OVER w AS previous_date,
    LAG(Total) OVER w AS previous_total
FROM Invoice
WINDOW w AS (PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId)
ORDER BY CustomerId, InvoiceDate, InvoiceId;

-- E05: next invoice date; the final row in each customer partition is NULL.
SELECT InvoiceId, CustomerId, InvoiceDate,
    LEAD(InvoiceDate) OVER w AS next_date
FROM Invoice
WINDOW w AS (PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId)
ORDER BY CustomerId, InvoiceDate, InvoiceId;

-- E06: ties can cross tile boundaries; tile sizes are approximately balanced.
SELECT InvoiceId, Total,
       NTILE(4) OVER (ORDER BY Total, InvoiceId) AS total_quartile
FROM Invoice
ORDER BY Total, InvoiceId;

-- E07: explicit whole-partition frame for an unambiguous first row.
SELECT InvoiceId, CustomerId, InvoiceDate, Total,
       FIRST_VALUE(Total) OVER (
           PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId
           ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
       ) AS first_invoice_total
FROM Invoice
ORDER BY CustomerId, InvoiceDate, InvoiceId;

-- E08: the final value per country should equal SUM(Total) for the country.
SELECT InvoiceId, BillingCountry, InvoiceDate, Total,
       SUM(Total) OVER (
           PARTITION BY BillingCountry ORDER BY InvoiceDate, InvoiceId
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_revenue
FROM Invoice
ORDER BY BillingCountry, InvoiceDate, InvoiceId;

-- E09: current invoice plus two preceding invoices, per customer.
SELECT InvoiceId, CustomerId, InvoiceDate, Total,
       AVG(Total) OVER (
           PARTITION BY CustomerId ORDER BY InvoiceDate, InvoiceId
           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
       ) AS moving_average_3
FROM Invoice
ORDER BY CustomerId, InvoiceDate, InvoiceId;

-- E10: default RANGE groups peers; ROWS with a unique key advances one row.
SELECT sample_id, sort_value, amount,
       SUM(amount) OVER (ORDER BY sort_value) AS peer_aware_default,
       SUM(amount) OVER (
           ORDER BY sort_value, sample_id
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS explicit_rows
FROM (
    SELECT 1 AS sample_id, 10 AS sort_value, 2 AS amount
    UNION ALL SELECT 2, 10, 3
    UNION ALL SELECT 3, 20, 4
) AS sample_rows;

-- E11: full-partition frame makes LAST_VALUE the customer's final invoice.
SELECT InvoiceId, CustomerId, InvoiceDate, Total,
       LAST_VALUE(Total) OVER customer_all AS final_invoice_total,
       NTH_VALUE(Total, 2) OVER customer_all AS second_invoice_total
FROM Invoice
WINDOW customer_all AS (
    PARTITION BY CustomerId
    ORDER BY InvoiceDate, InvoiceId
    ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
)
ORDER BY CustomerId, InvoiceDate, InvoiceId;

-- E12: window order keeps equal totals as peers; final order is deterministic.
SELECT InvoiceId, Total,
       PERCENT_RANK() OVER invoice_total_order AS invoice_percentile,
       CUME_DIST() OVER invoice_total_order AS cumulative_distribution
FROM Invoice
WINDOW invoice_total_order AS (ORDER BY Total)
ORDER BY Total, InvoiceId;

-- E13: complete observed calendar month series; zero-activity months are zero.
WITH RECURSIVE bounds AS (
    SELECT CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATE) AS first_month,
           CAST(DATE_FORMAT(MAX(InvoiceDate), '%Y-%m-01') AS DATE) AS last_month
    FROM Invoice
), calendar_months AS (
    SELECT first_month AS month_start FROM bounds
    UNION ALL
    SELECT DATE_ADD(calendar_months.month_start, INTERVAL 1 MONTH)
    FROM calendar_months
    CROSS JOIN bounds
    WHERE calendar_months.month_start < bounds.last_month
), monthly_revenue AS (
    SELECT months.month_start, COALESCE(SUM(i.Total), 0) AS revenue
    FROM calendar_months AS months
    LEFT JOIN Invoice AS i
      ON i.InvoiceDate >= months.month_start
     AND i.InvoiceDate < DATE_ADD(months.month_start, INTERVAL 1 MONTH)
    GROUP BY months.month_start
), with_prior AS (
    SELECT month_start, revenue,
           LAG(revenue) OVER (ORDER BY month_start) AS prior_month_revenue
    FROM monthly_revenue
)
SELECT month_start, revenue, prior_month_revenue,
       ROUND(100.0 * (revenue - prior_month_revenue)
             / NULLIF(prior_month_revenue, 0), 2) AS mom_growth_percent
FROM with_prior
ORDER BY month_start;

-- E14a: contiguous customer activity-month islands after deduplicating months.
WITH active_months AS (
    SELECT DISTINCT CustomerId,
           CAST(DATE_FORMAT(InvoiceDate, '%Y-%m-01') AS DATE) AS active_month
    FROM Invoice
), numbered_months AS (
    SELECT CustomerId, active_month,
           ROW_NUMBER() OVER (
               PARTITION BY CustomerId ORDER BY active_month
           ) AS month_number
    FROM active_months
), islands AS (
    SELECT CustomerId, active_month,
           DATE_SUB(active_month, INTERVAL month_number MONTH) AS island_key
    FROM numbered_months
)
SELECT CustomerId, MIN(active_month) AS island_start,
       MAX(active_month) AS island_end, COUNT(*) AS consecutive_active_months
FROM islands
GROUP BY CustomerId, island_key
ORDER BY CustomerId, island_start;

-- E14b: invoice-month cohort retention proxy, not subscription retention.
WITH first_invoice AS (
    SELECT CustomerId,
           CAST(DATE_FORMAT(MIN(InvoiceDate), '%Y-%m-01') AS DATE) AS cohort_month
    FROM Invoice
    GROUP BY CustomerId
), active_months AS (
    SELECT DISTINCT CustomerId,
           CAST(DATE_FORMAT(InvoiceDate, '%Y-%m-01') AS DATE) AS active_month
    FROM Invoice
), cohort_sizes AS (
    SELECT cohort_month, COUNT(*) AS cohort_size
    FROM first_invoice
    GROUP BY cohort_month
), retained AS (
    SELECT f.cohort_month,
           TIMESTAMPDIFF(MONTH, f.cohort_month, a.active_month) AS month_number,
           COUNT(DISTINCT a.CustomerId) AS active_customers
    FROM first_invoice AS f
    JOIN active_months AS a ON a.CustomerId = f.CustomerId
    GROUP BY f.cohort_month,
             TIMESTAMPDIFF(MONTH, f.cohort_month, a.active_month)
)
SELECT r.cohort_month, r.month_number, s.cohort_size, r.active_customers,
       ROUND(100.0 * r.active_customers / NULLIF(s.cohort_size, 0), 2)
           AS retained_percent
FROM retained AS r
JOIN cohort_sizes AS s ON s.cohort_month = r.cohort_month
ORDER BY r.cohort_month, r.month_number;
