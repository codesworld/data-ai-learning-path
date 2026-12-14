-- Run 00-warmup.sql in a fresh connection, then execute these in order.
USE employees;

-- E01. Inspect salary index key order.
-- Record Seq_in_index for the primary key.
SHOW INDEX
FROM salaries;

-- E02. Inspect the plan for a single employee.
-- Locate the chosen key and estimated rows.
EXPLAIN SELECT *
FROM employees
WHERE emp_no=10001;

-- E03. Explain a salary range for employee 10001 from 1996 onward.
-- Check whether equality precedes the date range.
EXPLAIN SELECT emp_no,from_date
FROM salaries
WHERE emp_no=10001 AND from_date>='1996-01-01';

-- E04. Remove the leading key predicate and compare the plan.
-- Compare access type and rows examined.
EXPLAIN SELECT emp_no,from_date
FROM salaries
WHERE from_date>='1996-01-01';

-- E05. Inspect the actual work for a selective salary lookup.
-- Record actual row counts and loops.
EXPLAIN ANALYZE SELECT salary
FROM salaries
WHERE emp_no=10001;

-- E06. Inspect a YEAR expression on employee 10001 salary history.
-- Compare residual filters with the next exercise.
EXPLAIN ANALYZE SELECT salary
FROM salaries
WHERE emp_no=10001 AND YEAR(from_date)=1995;

-- E07. Rewrite that filter as a half-open range.
-- Confirm the returned salary set matches before comparing performance.
EXPLAIN ANALYZE SELECT salary
FROM salaries
WHERE emp_no=10001 AND from_date>='1995-01-01' AND from_date<'1996-01-01';

-- E08. Measure the selectivity of department d005 among current assignments.
-- Compare matched rows with the population.
SELECT COUNT(*) population,SUM(dept_no='d005') matched,AVG(dept_no='d005') fraction
FROM dept_emp
WHERE to_date='9999-01-01';
