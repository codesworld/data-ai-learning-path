# Day 06 — Data quality and reliable data changes

## Status

**Not started.** DML examples use only explicitly created temporary InnoDB practice tables.

## Goal

Check data quality and reconciliation, and practice transactions, safe mutations, upserts, incremental loads, and slowly changing dimensions without modifying Chinook.

## Prerequisites

- Days 01–05; MySQL 8.0.16+; ability to keep one Workbench connection open.

## Estimated time

3–4 hours; allow extra time for the optional two-session locking demonstration.

## Learning objectives

After this you can…
- Detect duplicates, missing values, invalid references, and mismatched values.
- Explain ACID and MySQL isolation levels and observe a lock wait safely.
- Preview and rollback bounded UPDATE/DELETE operations.
- Design idempotent upserts, high-water-mark loads, and an SCD Type 2 history concept.

## Workflow

Run [00-warmup.sql](00-warmup.sql) in one Workbench connection to create temporary tables. Keep it open while running exercises. Temporary tables disappear when the session closes; [cleanup.sql](cleanup.sql) removes only the named temporary tables. No setup statement changes persistent data. For the locking demo, open a second session to the same server; do not create permanent tables.

## Concepts

- ACID guarantees depend on a transactional engine such as InnoDB; DDL can implicitly commit.
- Isolation levels trade off concurrency and anomalies; locks are acquired and released according to transaction and statement behavior.
- Upsert idempotency depends on the conflict key and freshness policy.
- SCD Type 2 preserves historical dimension states with effective dates/current flags rather than overwriting old values.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Report NULL counts, duplicate keys, and invalid staged values | Counts and sample keys are actionable |
| 02 | Check source/target key coverage using anti-joins | Every orphan is listed; NULL policy is explicit |
| 03 | Reconcile counts then compare keys and values | Demonstrate equal counts with differing data |
| 04 | Compare sums and null-safe fields by business key | DECIMAL totals and mismatches reported |
| 05 | Guarded UPDATE in transaction; inspect then ROLLBACK | Before/after verifies restoration |
| 06 | Preview DELETE; execute in transaction; ROLLBACK | Preview and affected-row counts agree |
| 07 | Upsert staged rows; run twice | Second run leaves keys and values unchanged |
| 08 | Simulate incremental load using high-water mark | Boundary semantics documented |
| 09 | Compare single and repeated load | No duplicate rows or unintended value change |
| 10 | Pass/fail reconciliation plus SCD Type 2 design sketch | Both exception directions reported; history rule explicit |
| 11 | Inspect and compare InnoDB isolation levels using only session settings and temporary data | Record current level; explain dirty/nonrepeatable/phantom-read guarantees without changing GLOBAL settings |
| 12 | Two-session lock-contention demo with MySQL named advisory locks | Session A acquires, Session B receives immediate contention result, Session A releases |

## Stretch

MySQL temporary tables are private to the creating connection, so two sessions cannot contend on the same temporary-table row. Under the temporary-table-only constraint, use `GET_LOCK()`/`RELEASE_LOCK()` to demonstrate two-session advisory-lock contention instead. This is a server-level cooperative named lock, not an InnoDB row lock; do not describe it as one. No persistent table or data is created or changed.

## Important SQL Pitfalls & Edge Cases

Equal counts do not prove equal data. Compare keys in both directions and values with `<=>` to treat NULL-to-NULL as equal. `SUM`/`AVG` ignore NULL. Preview mutation predicates and counts, use InnoDB transactions, inspect results, and rollback practice changes. Transactions do not make DDL rollback-safe. Isolation behavior depends on level and locking reads. Temporary tables are session-local and cannot demonstrate cross-session row-lock contention; the exercise uses named advisory locks instead, which are cooperative and are not row locks.

`ON DUPLICATE KEY UPDATE` may overwrite newer target state with stale source data. A high-water mark can miss late-arriving records unless overlap/reprocessing is designed. SCD2 requires non-overlapping effective ranges and exactly one current row per entity. Advisory locks are cooperative and are not automatically transaction-scoped; release them explicitly even after an error.

```sql
SELECT (SELECT COUNT(*) FROM lab_source) AS source_rows,
    (SELECT COUNT(*) FROM lab_target) AS target_rows;

SELECT s.record_id, s.amount AS source_amount, t.amount AS target_amount
FROM lab_source AS s
LEFT JOIN lab_target AS t ON t.record_id = s.record_id
WHERE t.record_id IS NULL OR NOT (s.amount <=> t.amount);

START TRANSACTION;
UPDATE lab_target SET amount = 999.99 WHERE record_id = 1;
SELECT * FROM lab_target WHERE record_id = 1;
ROLLBACK;
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Documentation | [MySQL 8.0 InnoDB transaction model](https://dev.mysql.com/doc/refman/8.0/en/innodb-transaction-model.html) | Transaction and ACID concepts | Core |
| Documentation | [MySQL 8.0 InnoDB isolation levels](https://dev.mysql.com/doc/refman/8.0/en/innodb-transaction-isolation-levels.html) | Isolation and concurrency behavior | Core |
| Documentation | [MySQL 8.0 locking functions](https://dev.mysql.com/doc/refman/8.0/en/locking-functions.html) | GET_LOCK/RELEASE_LOCK advisory-lock behavior | Further |

## Done when

- [ ] All twelve exercises attempted with checks recorded.
- [ ] Equal counts but mismatched data demonstrated.
- [ ] Rollback verified in the same session.
- [ ] Upsert/incremental rerun idempotency checked.
- [ ] SCD2 history concept and isolation behavior explained.
- [ ] Advisory lock released; limitation versus row locking understood.
- [ ] No DML was directed at Chinook or persistent practice data.


## Automated quality checks

[quality_checks.py](quality_checks.py) uses the classic mysql client and Python's standard library. Configure a local MySQL login path named course for the isolated lab using mysql_config_editor with the password prompt. From this directory run `python quality_checks.py --login-path course`. Use --mysql with the full client executable path if necessary.

Each case creates fresh temporary tables. The seed should expose three defects. After replay, target-only record 4 remains because an upsert does not propagate deletions. A reconciled copy must pass. Replacing a missing amount with zero must trigger a mismatch. A test passes when the report matches the expected outcome, including intentional FAIL results. Record your own observations in notes.md.


## Session navigation

[SQL index](../README.md) · [Next session](../day-06b/README.md)
