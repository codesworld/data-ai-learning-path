-- S14 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Count Q1 orders and distinct order keys.
-- Check: Reconcile both counts before joining.
-- TODO

-- E02. Calculate gross merchandise and freight directly from item rows.
-- Check: Keep the two measures separate.
-- TODO

-- E03. Build a monthly summary retaining orders with no lines.
-- Check: Sum monthly order counts to E01 and prices to E02.
-- TODO

-- E04. Report delivered, comparable and late counts with a percentage among comparable orders.
-- Check: Do not code unknown outcomes as on time.
-- TODO

-- E05. Rank states with at least 100 comparable deliveries by late rate.
-- Check: Keep tied rates together and show denominator.
-- TODO

-- E06. Quantify people with more than one Q1 order.
-- Check: Compare unique people to order counts.
-- TODO

-- E07. Find Q1 orders missing a customer match.
-- Check: Expect no exceptions. Explain any discrepancy.
-- TODO

-- E08. Compare timestamp and calendar-date lateness on the same population.
-- Check: Use this sensitivity check in three written findings.
-- TODO
