-- OPTIONAL cleanup in sql_curriculum_day05_lab only.
-- Removes the exact named practice objects; does not drop the schema or Chinook.
USE sql_curriculum_day05_lab;
DROP PROCEDURE IF EXISTS lab_count_orders;
DROP VIEW IF EXISTS lab_order_totals;
DROP TABLE IF EXISTS lab_order_lines;
DROP TABLE IF EXISTS lab_orders;
DROP TABLE IF EXISTS lab_customers;
