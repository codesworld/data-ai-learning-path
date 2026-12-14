# Day 05 — Database design and query optimization

## Status

**Not started.** Chinook is read-only; durable-object examples are isolated in an optional named practice schema.

## Goal

Design relational structures and reason about constraints, indexes, and access paths while separating logical correctness from query performance.

## Prerequisites

- Days 01–04; MySQL 8.0.16+ recommended for enforced CHECK constraints.

## Estimated time

3–4 hours, including lab setup and cleanup.

## Learning objectives

After this you can…
- State keys and grain; describe normalization and fact/dimension modeling.
- Inspect constraints and distinguish logical design from physical indexing.
- Read EXPLAIN output, reason about selectivity/covering indexes, and compare plans carefully.
- Use views and stored procedures in a dedicated lab without modifying Chinook.

## Workflow

1. Inspect [practice-setup.sql](practice-setup.sql) before running; it creates only `sql_curriculum_day05_lab` objects and drops/recreates named `lab_*` objects there.
2. Run the read-only [00-warmup.sql](00-warmup.sql) against Chinook.
3. Run the lab setup only if that named schema is disposable; complete [exercises.sql](exercises.sql), consult [reference-solutions.sql](reference-solutions.sql), and record results in [notes.md](notes.md).
4. Use [practice-cleanup.sql](practice-cleanup.sql) to remove the lab objects; it leaves the schema itself.

## Concepts

- Keys, constraints, normalization, indexes, views, stored procedures, and query optimization.
- 1NF removes repeating groups and requires atomic values; 2NF removes partial dependencies on a composite key; 3NF removes transitive dependencies on non-key attributes.
- A star schema has a fact table at a declared event grain linked to descriptive dimensions.
- `EXPLAIN` shows optimizer estimates; `EXPLAIN ANALYZE` runs the query and is available from MySQL 8.0.18.
- Enforced CHECK constraints require MySQL 8.0.16; earlier 8.0 versions may parse but ignore them.
- Persistent lab DDL is not transactional in the same way as InnoDB row DML; inspect scripts before execution.

## Exercises and checks

| ID | Task | Validation |
|---|---|---|
| 01 | Inspect Chinook primary and foreign keys using metadata | Every FK points to a referenced key |
| 02 | Describe customer/order/line facts and identify repeating groups | State key and grain |
| 03 | Explain update anomalies in a denormalized line-level example | Identify repeated attributes and normalization boundary |
| 04 | Review lab constraints; test duplicate key and invalid reference | Expected constraint rejection; seed count remains unchanged |
| 05 | Compare EXPLAIN plans for indexed and unindexed practice predicates | Explain access type/key without treating estimates as measurements |
| 06 | Compare composite index leftmost-prefix queries | Explain eligible predicates |
| 07 | Query lab view and compare with its definition | Same rows and grain |
| 08 | Call read-only lab stored procedure and compare with SELECT | Same result; procedure only in lab schema |
| 09 | Rewrite non-sargable date filter as a half-open range | Same rows and correct boundaries |
| 10 | Use EXPLAIN ANALYZE where supported | Report version, estimates, actual rows, and limits |
| 11 | Explain 1NF, 2NF, and 3NF using a sales-order example | Identify repeating groups, partial dependencies, and transitive dependencies |
| 12 | Sketch a sales star schema with fact and dimension tables | Declare fact grain, keys, and additive measures |
| 13 | Identify a covering index for a lab query | Explain included columns and optimizer/engine choices |
| 14 | Compare predicate selectivity on lab columns | Compute selectivity from observed counts; tiny-table plans are not benchmarks |

## Stretch

Extend the star schema with slowly changing dimensions and identify which dimensions need historical versions. Do not create production objects.

## Important SQL Pitfalls & Edge Cases

Indexes cost storage and writes. A composite `(a,b)` index normally supports predicates beginning with `a`; applying a function to an indexed column can prevent a range lookup. Low-selectivity indexes may not be useful. A covering index supplies every required query column, but the optimizer may still choose a table scan. Tiny sample tables are poor performance benchmarks. `EXPLAIN` estimates are not measured execution; `EXPLAIN ANALYZE` executes the query and is available only from MySQL 8.0.18.

Constraints enforce rules on writes. A view stores a query definition, not necessarily rows. Avoid `SELECT *` in persistent view definitions. Never create lesson views or procedures in Chinook. The setup script may destroy only its specifically named objects in the lab schema; review it and use no personal data there.

```sql
SHOW CREATE TABLE Invoice;
EXPLAIN SELECT InvoiceId, InvoiceDate, Total
FROM Invoice
WHERE InvoiceDate >= '2021-01-01' AND InvoiceDate < '2022-01-01';

USE sql_curriculum_day05_lab;
SELECT * FROM lab_order_totals ORDER BY order_id;
CALL lab_count_orders();
```

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Documentation | [MySQL 8.0 EXPLAIN](https://dev.mysql.com/doc/refman/8.0/en/explain.html) | Plan estimates and ANALYZE | Core |
| Guide | [Use The Index, Luke!](https://use-the-index-luke.com/) | Index and selectivity concepts | Core |
| Documentation | [MySQL 8.0 EXPLAIN output](https://dev.mysql.com/doc/refman/8.0/en/explain-output.html) | Access type, key, rows, and Extra fields | Further |

## Done when

- [ ] All fourteen exercises attempted and results recorded.
- [ ] Keys, grain, normalization, and star-schema sketch explained.
- [ ] Plan estimates separated from measured execution claims.
- [ ] Lab setup and cleanup scopes reviewed.
- [ ] No Chinook objects or data changed.


## Session navigation

[SQL index](../README.md) · [Next session](../day-05b/README.md)
