-- S13 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Profile order rows, order IDs and unique people.
-- Check: Many customer IDs may map to one person.
-- TODO

-- E02. Find the earliest and latest available purchase times.
-- Check: Check that the label window is covered.
-- TODO

-- E03. Build the eligible population with purchases before April 2018.
-- Check: One row per person with prior activity.
-- TODO

-- E04. Compute recency and purchase frequency at the cutoff.
-- Check: Recency cannot be negative. Frequency counts orders.
-- TODO

-- E05. Calculate prior merchandise value without multiplying order counts.
-- Check: Aggregate items before joining orders and retain missing prices.
-- TODO

-- E06. Create an April repeat-purchase flag for the eligible population.
-- Check: Keep eligible non-buyers with label zero.
-- TODO

-- E07. Count deliveries that would leak future information into prior orders.
-- Check: Only include pre-cutoff purchases delivered on or after cutoff.
-- TODO

-- E08. Calculate the positive label rate by prior frequency band.
-- Check: Check both class counts before interpreting rate.
-- TODO
