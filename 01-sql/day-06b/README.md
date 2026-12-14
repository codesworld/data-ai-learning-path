# S12 — Change capture, replay and historical dimensions

## Status

**Not started.** Record your own practice in [notes.md](notes.md).

## Goal

Apply a small change feed twice and reconstruct the correct customer region at sale time.

## Prerequisites

Follow the [SQL sequence](../README.md) through the previous session. Use MySQL 8.0.31+ with `northwind`. See [setup](../../docs/setup.md).

## Estimated time

2–3 hours including validation and reflection.

## Learning objectives

- Rank events within each customer from newest to oldest.
- Check target identity, latest versions and tombstones after replay.
- Resolve sales on January 31 and February 1 to historical regions.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in a new connection. Write your own SQL in [exercises.sql](exercises.sql). Record actual results and a counterexample in [notes.md](notes.md). Compare with [reference-solutions.sql](reference-solutions.sql) after your attempt. Run the warm-up again in a fresh session before testing the answer batch.

## Concepts

A CDC feed records inserts, updates and tombstones. Sequence numbers break time ties. Retain delete versions so an old replay cannot resurrect a key. Type 1 overwrites current attributes. Type 2 closes the old interval and adds a version. Use inclusive starts and exclusive ends.

## Worked example

Read the bounded change batch after sequence 1 through 4.

```sql
SELECT *
FROM path_changes
WHERE seq>1 AND seq<=4
ORDER BY seq;
```

Include both events with the same timestamp. Predict the result grain before running it.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Read the bounded change batch after sequence 1 through 4 | Include both events with the same timestamp |
| 02 | Rank events within each customer from newest to oldest | Use sequence as the authoritative ordering |
| 03 | Produce the latest live state per customer | Rank before excluding deletes |
| 04 | Apply all events to path_current in sequence and repeat the statement | Keep the latest tombstone and prevent older changes replacing newer ones |
| 05 | Check target identity, latest versions and tombstones after replay | Expect two keys and versions 3 and 4 |
| 06 | Close the East version and insert West from February 1 in a transaction | Run once per fresh warm-up. Check exactly one open version |
| 07 | Find gaps or overlaps between successive dimension versions | Expect zero exceptions |
| 08 | Resolve sales on January 31 and February 1 to historical regions | Expect East then West with one match per sale |

## Stretch

Insert a late event with an old business date and a higher sequence. Explain which checkpoint would detect it.

## Important SQL Pitfalls & Edge Cases

The exercise uses a synthetic sequence and complete input. A source timestamp alone can miss equal timestamps and late arrivals. In production keep a durable watermark and commit it with the target or use an idempotent recovery protocol.

## Resources

[Dataset setup and source links](../../docs/setup.md) · [MySQL reference](https://dev.mysql.com/doc/refman/8.4/en/)

## Done when

- [ ] All eight queries attempted and saved.
- [ ] Expect East then West with one match per sale.
- [ ] Explain one incorrect approach and show evidence for the correction.
- [ ] Document assumptions, data limitations and a reproducible result.


## Replay and history protocol

Use a fresh connection with autocommit enabled. The input feed is synthetic. A later sequence wins even when timestamps tie. E04 applies the same ordered feed twice. E06 is a separate single-use Type 2 transition. The instant February 1 belongs to West. Reopen the session and repeat the warm-up before rerunning the full solution. A production writer must roll back the whole transition on error.


## Session navigation

[SQL index](../README.md) · [Next session](../day-06c/README.md)
