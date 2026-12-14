USE course_olist;
SELECT VERSION(),DATABASE();
SELECT order_status,COUNT(*) FROM orders GROUP BY order_status ORDER BY order_status;
