-- S03 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Inspect first and last invoice dates.
-- Check: Choose a covered month for further tests.
-- TODO

-- E02. Return January 2010 invoices in chronological order.
-- Check: Exclude February midnight.
-- TODO

-- E03. Show the last day of February 2024 and the next period start.
-- Check: Expect a leap day and March 1.
-- TODO

-- E04. Compare dates crossed with complete hours over midnight.
-- Check: Two minutes cross a date but complete no hour.
-- TODO

-- E05. Convert 23:30 UTC to a fixed offset two hours ahead.
-- Check: Confirm the calendar date changes.
-- TODO

-- E06. Compare ordinary and null-safe equality.
-- Check: Expect UNKNOWN and true respectively.
-- TODO

-- E07. Calculate a percentage with zero denominator.
-- Check: Leave the undefined result NULL.
-- TODO

-- E08. Produce the first day and exclusive upper bound of every invoiced month.
-- Check: Do not merge months from separate years.
-- TODO
