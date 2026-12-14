-- OPTIONAL, PERSISTENT DDL. Read the Day 05 README first.
-- Creates/uses ONLY this dedicated schema; drops/recreates exact lab_* objects.
-- Do not run if this schema contains anything you need. Never use Chinook here.
CREATE DATABASE IF NOT EXISTS sql_curriculum_day05_lab;
USE sql_curriculum_day05_lab;

DROP PROCEDURE IF EXISTS lab_count_orders;
DROP VIEW IF EXISTS lab_order_totals;
DROP TABLE IF EXISTS lab_order_lines;
DROP TABLE IF EXISTS lab_orders;
DROP TABLE IF EXISTS lab_customers;

CREATE TABLE lab_customers (
    customer_id INT NOT NULL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE
) ENGINE = InnoDB;

CREATE TABLE lab_orders (
    order_id INT NOT NULL PRIMARY KEY,
    customer_id INT NOT NULL,
    order_date DATETIME NOT NULL,
    status VARCHAR(20) NOT NULL,
    CONSTRAINT fk_lab_orders_customer
        FOREIGN KEY (customer_id) REFERENCES lab_customers (customer_id),
    INDEX ix_lab_orders_customer_date (customer_id, order_date)
) ENGINE = InnoDB;

CREATE TABLE lab_order_lines (
    order_id INT NOT NULL,
    line_no INT NOT NULL,
    item_name VARCHAR(100) NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price DECIMAL(10, 2) NOT NULL CHECK (unit_price >= 0),
    PRIMARY KEY (order_id, line_no),
    CONSTRAINT fk_lab_lines_order
        FOREIGN KEY (order_id) REFERENCES lab_orders (order_id)
) ENGINE = InnoDB;

INSERT INTO lab_customers VALUES
    (1, 'Avery Example', 'avery@example.invalid'),
    (2, 'Blake Example', 'blake@example.invalid');
INSERT INTO lab_orders VALUES
    (101, 1, '2025-01-05 09:00:00', 'paid'),
    (102, 1, '2025-02-10 12:30:00', 'open'),
    (103, 2, '2025-02-11 08:15:00', 'paid');
INSERT INTO lab_order_lines VALUES
    (101, 1, 'Notebook', 2, 4.25),
    (101, 2, 'Pen', 3, 1.50),
    (102, 1, 'Folder', 1, 3.00),
    (103, 1, 'Notebook', 1, 4.25);

CREATE VIEW lab_order_totals AS
SELECT o.order_id, o.customer_id, o.order_date, o.status,
       SUM(ol.quantity * ol.unit_price) AS line_total
FROM lab_orders AS o
JOIN lab_order_lines AS ol ON ol.order_id = o.order_id
GROUP BY o.order_id, o.customer_id, o.order_date, o.status;

DELIMITER $$
CREATE PROCEDURE lab_count_orders()
BEGIN
    SELECT COUNT(*) AS order_count FROM lab_orders;
END$$
DELIMITER ;

-- A bounded data check; expected: 3 orders and 3 view rows.
SELECT COUNT(*) AS orders FROM lab_orders;
SELECT COUNT(*) AS orders_with_lines FROM lab_order_totals;
