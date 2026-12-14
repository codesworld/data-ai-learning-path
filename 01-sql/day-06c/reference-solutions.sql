-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE course_olist;

-- E01. Profile order rows, order IDs and unique people.
-- Many customer IDs may map to one person.
SELECT COUNT(*) orders_n,COUNT(DISTINCT o.order_id) order_keys,COUNT(DISTINCT c.customer_unique_id) people
FROM orders o
JOIN customers c USING(customer_id);

-- E02. Find the earliest and latest available purchase times.
-- Check that the label window is covered.
SELECT MIN(purchased),MAX(purchased)
FROM orders;

-- E03. Build the eligible population with purchases before April 2018.
-- One row per person with prior activity.
SELECT c.customer_unique_id,MIN(o.purchased) first_purchase
FROM orders o
JOIN customers c USING(customer_id)
WHERE o.purchased<'2018-04-01'
GROUP BY c.customer_unique_id
ORDER BY c.customer_unique_id;

-- E04. Compute recency and purchase frequency at the cutoff.
-- Recency cannot be negative. Frequency counts orders.
SELECT c.customer_unique_id,DATEDIFF('2018-04-01',MAX(o.purchased)) recency_days,COUNT(*) frequency_n
FROM orders o
JOIN customers c USING(customer_id)
WHERE o.purchased<'2018-04-01'
GROUP BY c.customer_unique_id
ORDER BY c.customer_unique_id;

-- E05. Calculate prior merchandise value without multiplying order counts.
-- Aggregate items before joining orders and retain missing prices.
WITH v AS (SELECT order_id,SUM(price) amount
FROM order_items
GROUP BY order_id) SELECT c.customer_unique_id,SUM(v.amount) spend,COUNT(*)-COUNT(v.amount) missing_orders
FROM orders o
JOIN customers c USING(customer_id)
LEFT JOIN v USING(order_id)
WHERE o.purchased<'2018-04-01'
GROUP BY c.customer_unique_id
ORDER BY c.customer_unique_id;

-- E06. Create an April repeat-purchase flag for the eligible population.
-- Keep eligible non-buyers with label zero.
SELECT c.customer_unique_id,MAX(o.purchased>='2018-04-01') bought_april
FROM orders o
JOIN customers c USING(customer_id)
WHERE o.purchased<'2018-05-01'
GROUP BY c.customer_unique_id
HAVING MIN(o.purchased)<'2018-04-01'
ORDER BY c.customer_unique_id;

-- E07. Count deliveries that would leak future information into prior orders.
-- Only include pre-cutoff purchases delivered on or after cutoff.
SELECT COUNT(*) leakage_candidates
FROM orders
WHERE purchased<'2018-04-01' AND delivered>='2018-04-01';

-- E08. Calculate the positive label rate by prior frequency band.
-- Check both class counts before interpreting rate.
WITH x AS (SELECT c.customer_unique_id,SUM(o.purchased<'2018-04-01') prior_n,MAX(o.purchased>='2018-04-01') y
FROM orders o
JOIN customers c USING(customer_id)
WHERE o.purchased<'2018-05-01'
GROUP BY c.customer_unique_id) SELECT IF(prior_n=1,'one','repeat') band,COUNT(*) people,SUM(y) positives,AVG(y) rate
FROM x
WHERE prior_n>0
GROUP BY band
ORDER BY band;
