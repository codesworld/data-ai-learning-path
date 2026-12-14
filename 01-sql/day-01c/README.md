# S03 — Dates, time zones and missing values

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Define the exact order population in a monthly report.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `Chinook`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Return January 2010 invoices in chronological order.
- Convert 23:30 UTC to a fixed offset two hours ahead.
- Produce the first day and exclusive upper bound of every invoiced month.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

Use a closed start and open end for adjacent reporting periods. DATEDIFF counts calendar boundaries. TIMESTAMPDIFF counts complete elapsed units. Convert timestamps into the reporting zone before assigning a local date.

## Worked example

Inspect first and last invoice dates.

```sql
SELECT MIN(InvoiceDate),MAX(InvoiceDate)
FROM Invoice;
```

Choose a covered month for further tests. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Inspect first and last invoice dates | Choose a covered month for further tests |
| 02 | Return January 2010 invoices in chronological order | Exclude February midnight |
| 03 | Show the last day of February 2024 and the next period start | Expect a leap day and March 1 |
| 04 | Compare dates crossed with complete hours over midnight | Two minutes cross a date but complete no hour |
| 05 | Convert 23:30 UTC to a fixed offset two hours ahead | Confirm the calendar date changes |
| 06 | Compare ordinary and null-safe equality | Expect UNKNOWN and true respectively |
| 07 | Calculate a percentage with zero denominator | Leave the undefined result NULL |
| 08 | Produce the first day and exclusive upper bound of every invoiced month | Do not merge months from separate years |

## Stretch

Use a spring-forward date to compare UTC and a named local zone. Record whether your server knows the zone.

## Important SQL Pitfalls & Edge Cases

A DATETIME does not encode its original time zone. Fixed offsets demonstrate arithmetic only. Daylight-saving rules require named zones and populated MySQL time zone tables.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Do not merge months from separate years.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Session navigation

[SQL index](../README.md) · [Next session](../day-02/README.md)
