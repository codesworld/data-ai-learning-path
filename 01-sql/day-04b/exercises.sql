-- S08 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Find the latest rental per customer.
-- Check: Use rental_id to break date ties.
-- TODO

-- E02. Compute consecutive rental gaps in seconds.
-- Check: First event has no prior timestamp.
-- TODO

-- E03. Assign session IDs with a strict 30-minute inactivity threshold.
-- Check: An event exactly 1800 seconds later stays in the session.
-- TODO

-- E04. Find three largest payments per customer.
-- Check: At most three rows per customer.
-- TODO

-- E05. Calculate cumulative share of payment revenue by customer in descending spend order.
-- Check: The final share is one.
-- TODO

-- E06. Deduplicate customer activity to one row per month.
-- Check: Compare with raw rental volume.
-- TODO

-- E07. Measure month-one retention for the May 2005 first-rental cohort.
-- Check: The denominator counts distinct acquired customers.
-- TODO

-- E08. Calculate monthly payment growth against the same month one year earlier.
-- Check: Keep absent comparisons NULL.
-- TODO
