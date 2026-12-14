-- S12 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Read the bounded change batch after sequence 1 through 4.
-- Check: Include both events with the same timestamp.
-- TODO

-- E02. Rank events within each customer from newest to oldest.
-- Check: Use sequence as the authoritative ordering.
-- TODO

-- E03. Produce the latest live state per customer.
-- Check: Rank before excluding deletes.
-- TODO

-- E04. Apply all events to path_current in sequence and repeat the statement.
-- Check: Keep the latest tombstone and prevent older changes replacing newer ones.
-- TODO

-- E05. Check target identity, latest versions and tombstones after replay.
-- Check: Expect two keys and versions 3 and 4.
-- TODO

-- E06. Close the East version and insert West from February 1 in a transaction.
-- Check: Run once per fresh warm-up. Check exactly one open version.
-- TODO

-- E07. Find gaps or overlaps between successive dimension versions.
-- Check: Expect zero exceptions.
-- TODO

-- E08. Resolve sales on January 31 and February 1 to historical regions.
-- Check: Expect East then West with one match per sale.
-- TODO
