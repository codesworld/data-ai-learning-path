USE northwind;
SELECT VERSION(),DATABASE();
-- New session. Synthetic examples, independent of the retail tables.
CREATE TEMPORARY TABLE path_changes(seq INT PRIMARY KEY,cid INT,op CHAR(1),region VARCHAR(10),changed DATETIME);
INSERT INTO path_changes VALUES (1,1,'I','East','2024-01-01'),(2,2,'I','North','2024-01-02'),(3,1,'U','West','2024-02-01'),(4,2,'D',NULL,'2024-02-01');
CREATE TEMPORARY TABLE path_current(cid INT PRIMARY KEY,region VARCHAR(10),deleted BOOLEAN,ver INT) ENGINE=InnoDB;
CREATE TEMPORARY TABLE path_history(cid INT,region VARCHAR(10),valid_from DATE,valid_to DATE,PRIMARY KEY(cid,valid_from)) ENGINE=InnoDB;
INSERT INTO path_history VALUES(1,'East','2024-01-01','9999-12-31');
CREATE TEMPORARY TABLE path_sales(cid INT,sold DATE);
INSERT INTO path_sales VALUES(1,'2024-01-31'),(1,'2024-02-01');
SELECT * FROM path_changes ORDER BY seq;
