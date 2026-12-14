-- S05 | Run 00-warmup.sql first. Keep this connection open.
-- Record the output grain, checks and findings in notes.md.

-- E01. Count invoice headers and sum sales.
-- Check: Record the control totals.
-- TODO

-- E02. Measure header duplication after joining invoice lines.
-- Check: Compare joined row count with distinct invoices.
-- TODO

-- E03. Find the five invoices with the most lines.
-- Check: Break ties by invoice ID.
-- TODO

-- E04. Count invoices above 15 for every customer.
-- Check: Customers without matches must remain.
-- TODO

-- E05. Find headers with missing lines or different line totals.
-- Check: Compare exact decimals at invoice grain.
-- TODO

-- E06. Emulate full outer coverage of customer and billing countries.
-- Check: Each distinct country appears once including right-only keys.
-- TODO

-- E07. Report customers with at least one large invoice without multiplying them.
-- Check: Compare IDs with exercise 4 where n is positive.
-- TODO

-- E08. Reconcile gross sales after rolling up lines first.
-- Check: Compare both measures to exercise 1.
-- TODO
