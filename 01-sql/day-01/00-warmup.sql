-- Day 01: run one statement at a time in MySQL Workbench.
-- First double-click your existing Chinook schema in SCHEMAS.
-- No CREATE, DROP, INSERT, UPDATE or DELETE statements are needed.
SELECT DATABASE() AS selected_schema, VERSION() AS mysql_version;
SHOW TABLES;
-- Match table-name case to your local installation.
DESCRIBE Customer;
DESCRIBE Track;
DESCRIBE Invoice;
SELECT CustomerId, FirstName, LastName, Country
FROM Customer
ORDER BY CustomerId
LIMIT 5;
