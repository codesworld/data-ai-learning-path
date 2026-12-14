-- S10 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Inspect salary index key order.
-- Check: Record Seq_in_index for the primary key.
-- TODO

-- E02. Inspect the plan for a single employee.
-- Check: Locate the chosen key and estimated rows.
-- TODO

-- E03. Explain a salary range for employee 10001 from 1996 onward.
-- Check: Check whether equality precedes the date range.
-- TODO

-- E04. Remove the leading key predicate and compare the plan.
-- Check: Compare access type and rows examined.
-- TODO

-- E05. Inspect the actual work for a selective salary lookup.
-- Check: Record actual row counts and loops.
-- TODO

-- E06. Inspect a YEAR expression on employee 10001 salary history.
-- Check: Compare residual filters with the next exercise.
-- TODO

-- E07. Rewrite that filter as a half-open range.
-- Check: Confirm the returned salary set matches before comparing performance.
-- TODO

-- E08. Measure the selectivity of department d005 among current assignments.
-- Check: Compare matched rows with the population.
-- TODO
