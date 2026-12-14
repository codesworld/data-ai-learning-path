-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE sakila;

-- E01. Find the latest rental per customer.
-- Use rental_id to break date ties.
WITH x AS (SELECT customer_id,rental_id,ROW_NUMBER() OVER(PARTITION BY customer_id
ORDER BY rental_date DESC,rental_id DESC) rn
FROM rental) SELECT customer_id,rental_id
FROM x
WHERE rn=1
ORDER BY customer_id;

-- E02. Compute consecutive rental gaps in seconds.
-- First event has no prior timestamp.
SELECT rental_id,TIMESTAMPDIFF(SECOND,LAG(rental_date) OVER(PARTITION BY customer_id
ORDER BY rental_date,rental_id),rental_date) AS gap_s
FROM rental
ORDER BY customer_id,rental_date,rental_id;

-- E03. Assign session IDs with a strict 30-minute inactivity threshold.
-- An event exactly 1800 seconds later stays in the session.
WITH a AS (SELECT customer_id,rental_id,rental_date,LAG(rental_date) OVER(PARTITION BY customer_id
ORDER BY rental_date,rental_id) prev
FROM rental) SELECT customer_id,rental_id,SUM(CASE WHEN prev IS NULL OR rental_date>prev+INTERVAL 30 MINUTE THEN 1 ELSE 0 END) OVER(PARTITION BY customer_id
ORDER BY rental_date,rental_id ROWS UNBOUNDED PRECEDING) session_id
FROM a
ORDER BY customer_id,rental_date,rental_id;

-- E04. Find three largest payments per customer.
-- At most three rows per customer.
WITH x AS (SELECT customer_id,payment_id,amount,ROW_NUMBER() OVER(PARTITION BY customer_id
ORDER BY amount DESC,payment_id) rn
FROM payment) SELECT *
FROM x
WHERE rn<=3
ORDER BY customer_id,rn;

-- E05. Calculate cumulative share of payment revenue by customer in descending spend order.
-- The final share is one.
WITH s AS (SELECT customer_id,SUM(amount) v
FROM payment
GROUP BY customer_id) SELECT customer_id,SUM(v) OVER(ORDER BY v DESC,customer_id ROWS UNBOUNDED PRECEDING)/NULLIF(SUM(v) OVER(),0) share_so_far
FROM s
ORDER BY v DESC,customer_id;

-- E06. Deduplicate customer activity to one row per month.
-- Compare with raw rental volume.
SELECT DISTINCT customer_id,DATE_FORMAT(rental_date,'%Y-%m-01') m
FROM rental
ORDER BY customer_id,m;

-- E07. Measure month-one retention for the May 2005 first-rental cohort.
-- The denominator counts distinct acquired customers.
WITH c AS (SELECT customer_id,MIN(rental_date) first_seen
FROM rental
GROUP BY customer_id) SELECT COUNT(DISTINCT c.customer_id) acquired,COUNT(DISTINCT r.customer_id) returned,COUNT(DISTINCT r.customer_id)/NULLIF(COUNT(DISTINCT c.customer_id),0) retention
FROM c
LEFT JOIN rental r ON c.customer_id=r.customer_id AND r.rental_date>='2005-06-01' AND r.rental_date<'2005-07-01'
WHERE first_seen>='2005-05-01' AND first_seen<'2005-06-01';

-- E08. Calculate monthly payment growth against the same month one year earlier.
-- Keep absent comparisons NULL.
WITH m AS (SELECT CAST(DATE_FORMAT(payment_date,'%Y-%m-01') AS DATE) d,SUM(amount) v
FROM payment
GROUP BY d) SELECT a.d,a.v,b.v prior_v,100*(a.v-b.v)/NULLIF(b.v,0) yoy_pct
FROM m a
LEFT JOIN m b ON b.d=DATE_SUB(a.d,INTERVAL 1 YEAR)
ORDER BY a.d;
