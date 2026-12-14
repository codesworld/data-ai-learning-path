-- Reference examples. Run 00-warmup.sql first and use the same session.
-- Temporary tables only; the transaction examples explicitly roll back.
-- E01: raw staging intentionally allows duplicate record_id values.
SELECT COUNT(*) AS rows_total,
       COUNT(amount) AS amount_present,
       COUNT(*) - COUNT(amount) AS amount_missing,
       SUM(CASE WHEN amount < 0 THEN 1 ELSE 0 END) AS negative_amounts
FROM lab_raw_events;

SELECT record_id, COUNT(*) AS duplicate_count
FROM lab_raw_events
GROUP BY record_id
HAVING COUNT(*) > 1;

-- E02: unmatched keys in each direction.
SELECT s.record_id AS source_only_key
FROM lab_source AS s
LEFT JOIN lab_target AS t ON t.record_id = s.record_id
WHERE t.record_id IS NULL;

SELECT t.record_id AS target_only_key
FROM lab_target AS t
LEFT JOIN lab_source AS s ON s.record_id = t.record_id
WHERE s.record_id IS NULL;

-- E03: both counts equal three but keys differ.
SELECT (SELECT COUNT(*) FROM lab_source) AS source_rows,
       (SELECT COUNT(*) FROM lab_target) AS target_rows;

-- E04: null-safe field check and exact decimal sum comparison.
SELECT s.record_id, s.amount AS source_amount, t.amount AS target_amount
FROM lab_source AS s
JOIN lab_target AS t ON t.record_id = s.record_id
WHERE NOT (s.amount <=> t.amount);
SELECT SUM(amount) AS source_amount_sum FROM lab_source;
SELECT SUM(amount) AS target_amount_sum FROM lab_target;

-- E05: inspect then rollback; do not commit this demonstration.
START TRANSACTION;
UPDATE lab_target SET amount = 999.99 WHERE record_id = 1;
SELECT * FROM lab_target WHERE record_id = 1;
ROLLBACK;
SELECT * FROM lab_target WHERE record_id = 1;

-- E06: preview and rollback a bounded delete.
SELECT * FROM lab_target WHERE record_id = 4;
START TRANSACTION;
DELETE FROM lab_target WHERE record_id = 4;
SELECT ROW_COUNT() AS deleted_rows;
ROLLBACK;

-- E07: source is authoritative in this exercise. Target-only keys are retained.
DROP TEMPORARY TABLE IF EXISTS path_after_first;
INSERT INTO lab_target(record_id, customer_id, amount, updated_at)
SELECT s.record_id,s.customer_id,s.amount,s.updated_at FROM lab_source s
ON DUPLICATE KEY UPDATE customer_id=s.customer_id, amount=s.amount, updated_at=s.updated_at;
CREATE TEMPORARY TABLE path_after_first AS SELECT * FROM lab_target;
INSERT INTO lab_target(record_id, customer_id, amount, updated_at)
SELECT s.record_id,s.customer_id,s.amount,s.updated_at FROM lab_source s
ON DUPLICATE KEY UPDATE customer_id=s.customer_id, amount=s.amount, updated_at=s.updated_at;

-- E08: a bounded batch. Pair the timestamp with record_id to resolve ties.
SET @last_time='2025-01-01 10:00:00', @last_key=1;
SELECT * FROM lab_source WHERE (updated_at,record_id) > (@last_time,@last_key)
  AND updated_at < '2025-01-04' ORDER BY updated_at,record_id;

-- E09: both result sets should be empty after replay.
SELECT a.record_id FROM path_after_first a LEFT JOIN lab_target t USING(record_id)
WHERE t.record_id IS NULL OR NOT(a.customer_id <=> t.customer_id)
   OR NOT(a.amount <=> t.amount) OR NOT(a.updated_at <=> t.updated_at);
SELECT t.record_id FROM lab_target t LEFT JOIN path_after_first a USING(record_id)
WHERE a.record_id IS NULL;
DROP TEMPORARY TABLE path_after_first;

-- E10: compare both directions without reopening a MySQL temporary table.
-- Each side has a primary key on record_id. Stack the two inputs once.
-- For a shared key, COUNT(field) = 1 detects NULL versus a present value.
-- COUNT(DISTINCT field) > 1 detects two different non-NULL values.
-- Immediately after warm-up expect 1 source-only, 1 target-only, 1 changed.
-- After E07 expect only target-only key 4. An upsert does not delete rows.
WITH stacked AS (
    SELECT 'S' AS origin, record_id, customer_id, amount, updated_at FROM lab_source
    UNION ALL
    SELECT 'T', record_id, customer_id, amount, updated_at FROM lab_target
), classified AS (
    SELECT record_id,
           CASE
               WHEN SUM(origin = 'T') = 0 THEN 'source_only'
               WHEN SUM(origin = 'S') = 0 THEN 'target_only'
               WHEN COUNT(customer_id) = 1 OR COUNT(DISTINCT customer_id) > 1
                 OR COUNT(amount) = 1 OR COUNT(DISTINCT amount) > 1
                 OR COUNT(updated_at) = 1 OR COUNT(DISTINCT updated_at) > 1
                   THEN 'value_mismatch'
               ELSE 'match'
           END AS issue
    FROM stacked
    GROUP BY record_id
)
SELECT CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS reconciliation_status,
       COUNT(CASE WHEN issue = 'source_only' THEN 1 END) AS source_only,
       COUNT(CASE WHEN issue = 'target_only' THEN 1 END) AS target_only,
       COUNT(CASE WHEN issue = 'value_mismatch' THEN 1 END) AS value_mismatch,
       COUNT(*) AS exception_count,
       GROUP_CONCAT(CONCAT(issue, '=', record_id) ORDER BY record_id) AS details
FROM classified
WHERE issue <> 'match';

-- E11: transaction-level setting applies to the next transaction only.
-- Repeat with READ UNCOMMITTED, REPEATABLE READ, and SERIALIZABLE to compare.
SELECT @@transaction_isolation AS current_session_isolation;
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
SELECT record_id, amount FROM lab_target ORDER BY record_id;
ROLLBACK;

-- E12: temporary tables are session-private, so use named advisory locks for
-- a two-session contention demonstration. These commands change no table.
-- SESSION A: SELECT GET_LOCK('sql_curriculum_day06_demo', 0) AS acquired;
--            Expected result: 1. Leave this session open with the lock held.
-- SESSION B: SELECT GET_LOCK('sql_curriculum_day06_demo', 0) AS acquired;
--            Expected result while A owns it: 0 (immediate contention result).
-- SESSION A: SELECT RELEASE_LOCK('sql_curriculum_day06_demo') AS released;
--            Expected result: 1. A can then reacquire; B can retry and get 1.
-- GET_LOCK is advisory, not a row lock, and must be released explicitly.
