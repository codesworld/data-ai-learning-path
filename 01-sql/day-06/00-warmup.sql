-- Day 06: temporary InnoDB practice data only; run in one Workbench session.
-- Closing the connection discards these tables. No persistent tables are changed.
DROP TEMPORARY TABLE IF EXISTS lab_source;
DROP TEMPORARY TABLE IF EXISTS lab_target;
DROP TEMPORARY TABLE IF EXISTS lab_raw_events;

CREATE TEMPORARY TABLE lab_raw_events (
    record_id INT NULL,
    amount DECIMAL(10, 2) NULL,
    ingested_at DATETIME NOT NULL
) ENGINE = InnoDB;

CREATE TEMPORARY TABLE lab_source (
    record_id INT NOT NULL PRIMARY KEY,
    customer_id INT NOT NULL,
    amount DECIMAL(10, 2) NULL,
    updated_at DATETIME NOT NULL
) ENGINE = InnoDB;

CREATE TEMPORARY TABLE lab_target (
    record_id INT NOT NULL PRIMARY KEY,
    customer_id INT NOT NULL,
    amount DECIMAL(10, 2) NULL,
    updated_at DATETIME NOT NULL
) ENGINE = InnoDB;

INSERT INTO lab_source VALUES
    (1, 10, 12.50, '2025-01-01 10:00:00'),
    (2, 20, NULL, '2025-01-02 10:00:00'),
    (3, 30, 8.25, '2025-01-03 10:00:00');

-- Same row count as source, but key 3 is missing, key 4 is unexpected,
-- and key 1 has a different amount. This is intentional practice data.
INSERT INTO lab_target VALUES
    (1, 10, 12.00, '2025-01-01 10:00:00'),
    (2, 20, NULL, '2025-01-02 10:00:00'),
    (4, 40, 5.00, '2025-01-04 10:00:00');

-- Raw staging intentionally has a duplicate key, a NULL amount, and a
-- negative amount so quality checks can find defects before key enforcement.
INSERT INTO lab_raw_events VALUES
    (1, 12.50, '2025-01-01 10:00:00'),
    (1, 12.50, '2025-01-01 10:01:00'),
    (2, NULL, '2025-01-02 10:00:00'),
    (3, -1.00, '2025-01-03 10:00:00');

SELECT 'temporary lab ready' AS status,
       (SELECT COUNT(*) FROM lab_source) AS source_rows,
       (SELECT COUNT(*) FROM lab_target) AS target_rows;
