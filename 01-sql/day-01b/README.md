# S02 — Cleaning and filtering customer data

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Prepare a contact export without losing the source values.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `Chinook`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Turn blank company names into NULL and display Unknown for missing names.
- Return email candidates with missing or malformed separators.
- Read a campaign source and a missing key from JSON.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

TRIM strips surrounding spaces. NULLIF converts a specific sentinel to NULL before COALESCE supplies a display label. LOWER produces a comparison key. Preserve the original field alongside it so a reviewer can trace each change.

## Worked example

Show raw and trimmed company values by customer.

```sql
SELECT CustomerId,Company,TRIM(Company) AS trimmed
FROM Customer
ORDER BY CustomerId;
```

Keep every original ID. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Show raw and trimmed company values by customer | Keep every original ID |
| 02 | Turn blank company names into NULL and display Unknown for missing names | Test with a string containing three spaces as well |
| 03 | Build a lowercase email key alongside the original | Check the domain and preserve the original spelling |
| 04 | Extract the domain following the last @ | Spot-check one address manually |
| 05 | Return email candidates with missing or malformed separators | A simple regex checks shape only |
| 06 | Strip non-digits from phone numbers for comparison | Keep leading zeroes and missing values |
| 07 | Collapse repeated spaces in a sample city label | Expect New York |
| 08 | Read a campaign source and a missing key from JSON | An absent path yields SQL NULL |

## Stretch

Compare the result of TRIM alone with collapsing internal whitespace. Explain which changes could damage a legal name.

## Important SQL Pitfalls & Edge Cases

A shared phone or normalised name alone cannot establish identity. Collation may collapse case or accent differences. Never merge people automatically on a display key.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] An absent path yields SQL NULL.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Session navigation

[SQL index](../README.md) · [Next session](../day-01c/README.md)
