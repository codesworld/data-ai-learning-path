-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE northwind;

-- E01. Read the bounded change batch after sequence 1 through 4.
-- Include both events with the same timestamp.
SELECT *
FROM path_changes
WHERE seq>1 AND seq<=4
ORDER BY seq;

-- E02. Rank events within each customer from newest to oldest.
-- Use sequence as the authoritative ordering.
SELECT cid,seq,op,ROW_NUMBER() OVER(PARTITION BY cid
ORDER BY seq DESC) rn
FROM path_changes
ORDER BY cid,rn;

-- E03. Produce the latest live state per customer.
-- Rank before excluding deletes.
WITH x AS (SELECT c.*,ROW_NUMBER() OVER(PARTITION BY cid
ORDER BY seq DESC) rn
FROM path_changes c) SELECT cid,region
FROM x
WHERE rn=1 AND op<>'D'
ORDER BY cid;

-- E04. Apply all events to path_current in sequence and repeat the statement.
-- Keep the latest tombstone and prevent older changes replacing newer ones.
INSERT INTO path_current(cid,region,deleted,ver) SELECT incoming_id,incoming_region,is_deleted,incoming_seq
FROM (SELECT cid incoming_id,region incoming_region,op='D' is_deleted,seq incoming_seq
FROM path_changes) src
ORDER BY incoming_seq
ON DUPLICATE KEY UPDATE region=IF(incoming_seq>ver,incoming_region,region),deleted=IF(incoming_seq>ver,is_deleted,deleted),ver=GREATEST(ver,incoming_seq);
SELECT * FROM path_current ORDER BY cid;
-- Replay the exact batch. Compare with E05.
INSERT INTO path_current(cid,region,deleted,ver) SELECT incoming_id,incoming_region,is_deleted,incoming_seq
FROM (SELECT cid incoming_id,region incoming_region,op='D' is_deleted,seq incoming_seq
FROM path_changes) src
ORDER BY incoming_seq
ON DUPLICATE KEY UPDATE region=IF(incoming_seq>ver,incoming_region,region),deleted=IF(incoming_seq>ver,is_deleted,deleted),ver=GREATEST(ver,incoming_seq);

-- E05. Check target identity, latest versions and tombstones after replay.
-- Expect two keys and versions 3 and 4.
SELECT cid,region,deleted,ver
FROM path_current
ORDER BY cid;

-- E06. Close the East version and insert West from February 1 in a transaction.
-- Run once per fresh warm-up. Check exactly one open version.
START TRANSACTION;
UPDATE path_history SET valid_to='2024-02-01'
WHERE cid=1 AND valid_from='2024-01-01' AND valid_to='9999-12-31';
INSERT INTO path_history VALUES(1,'West','2024-02-01','9999-12-31');
COMMIT;
SELECT cid,SUM(valid_to='9999-12-31') open_versions
FROM path_history
GROUP BY cid;

-- E07. Find gaps or overlaps between successive dimension versions.
-- Expect zero exceptions.
WITH h AS (SELECT cid,valid_from,valid_to,LAG(valid_to) OVER(PARTITION BY cid
ORDER BY valid_from) prev_end
FROM path_history) SELECT *
FROM h
WHERE valid_from>=valid_to OR prev_end<>valid_from;

-- E08. Resolve sales on January 31 and February 1 to historical regions.
-- Expect East then West with one match per sale.
SELECT s.sold,h.region
FROM path_sales s
JOIN path_history h ON s.cid=h.cid AND s.sold>=h.valid_from AND s.sold<h.valid_to
ORDER BY s.sold;
