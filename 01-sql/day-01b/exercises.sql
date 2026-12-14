-- S02 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Show raw and trimmed company values by customer.
-- Check: Keep every original ID.
-- TODO

-- E02. Turn blank company names into NULL and display Unknown for missing names.
-- Check: Test with a string containing three spaces as well.
-- TODO

-- E03. Build a lowercase email key alongside the original.
-- Check: Check the domain and preserve the original spelling.
-- TODO

-- E04. Extract the domain following the last @.
-- Check: Spot-check one address manually.
-- TODO

-- E05. Return email candidates with missing or malformed separators.
-- Check: A simple regex checks shape only.
-- TODO

-- E06. Strip non-digits from phone numbers for comparison.
-- Check: Keep leading zeroes and missing values.
-- TODO

-- E07. Collapse repeated spaces in a sample city label.
-- Check: Expect New York.
-- TODO

-- E08. Read a campaign source and a missing key from JSON.
-- Check: An absent path yields SQL NULL.
-- TODO
