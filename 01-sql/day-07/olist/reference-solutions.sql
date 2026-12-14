-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE course_olist;

-- E01. Count Q1 orders and distinct order keys.
-- Reconcile both counts before joining.
SELECT COUNT(*) n,COUNT(DISTINCT order_id) keys_n
FROM orders
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01';

-- E02. Calculate gross merchandise and freight directly from item rows.
-- Keep the two measures separate.
SELECT SUM(i.price) merchandise,SUM(i.freight_value) freight
FROM orders o
JOIN order_items i USING(order_id)
WHERE o.purchased>='2018-01-01' AND o.purchased<'2018-04-01';

-- E03. Build a monthly summary retaining orders with no lines.
-- Sum monthly order counts to E01 and prices to E02.
WITH v AS (SELECT order_id,SUM(price) gross
FROM order_items
GROUP BY order_id) SELECT DATE_FORMAT(purchased,'%Y-%m') m,COUNT(*) orders_n,COUNT(*)-COUNT(v.gross) missing,SUM(v.gross) gross
FROM orders o
LEFT JOIN v USING(order_id)
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01'
GROUP BY m
ORDER BY m;

-- E04. Report delivered, comparable and late counts with a percentage among comparable orders.
-- Do not code unknown outcomes as on time.
SELECT COUNT(delivered) delivered_n,COUNT(delivered>promised) comparable,SUM(delivered>promised) late_n,ROUND(100*AVG(delivered>promised),2) late_pct
FROM orders
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01';

-- E05. Rank states with at least 100 comparable deliveries by late rate.
-- Keep tied rates together and show denominator.
WITH s AS (SELECT c.customer_state,COUNT(*) n,AVG(o.delivered>o.promised) rate
FROM orders o
JOIN customers c USING(customer_id)
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01' AND delivered IS NOT NULL AND promised IS NOT NULL
GROUP BY c.customer_state
HAVING COUNT(*)>=100) SELECT s.*,DENSE_RANK() OVER(ORDER BY rate DESC) rate_rank
FROM s
ORDER BY rate DESC,customer_state;

-- E06. Quantify people with more than one Q1 order.
-- Compare unique people to order counts.
WITH x AS (SELECT c.customer_unique_id,COUNT(*) n
FROM orders o
JOIN customers c USING(customer_id)
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01'
GROUP BY c.customer_unique_id) SELECT COUNT(*) people,SUM(n>1) repeat_people,SUM(n) orders_n
FROM x;

-- E07. Find Q1 orders missing a customer match.
-- Expect no exceptions. Explain any discrepancy.
SELECT o.order_id
FROM orders o
LEFT JOIN customers c USING(customer_id)
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01' AND c.customer_id IS NULL;

-- E08. Compare timestamp and calendar-date lateness on the same population.
-- Use this sensitivity check in three written findings.
SELECT COUNT(*) n,SUM(delivered>promised) late_time,SUM(DATE(delivered)>DATE(promised)) late_day
FROM orders
WHERE purchased>='2018-01-01' AND purchased<'2018-04-01' AND delivered IS NOT NULL AND promised IS NOT NULL;
