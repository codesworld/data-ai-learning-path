"""Fill in each function. Run python exercises.py."""
import polars as pl
import pandas as pd


# E01 — Return Q1 2018 order_id and month (YYYY-MM), preserving input order. Use all statuses.
def pandas_q1(orders):
    raise NotImplementedError


# E02 — Build the equivalent Polars cohort, returning order_id and month.
def polars_q1(orders):
    raise NotImplementedError


# E03 — Sum valid two-decimal price strings per order as integer cents. Return order_id and cents sorted by ID.
def pandas_lines(items):
    raise NotImplementedError


# E04 — Produce the same cents summary in Polars.
def polars_lines(items):
    raise NotImplementedError


# E05 — Return one row per observed month with month, orders, missing and cents. Keep orders without lines. Check join cardinality.
def pandas_report(orders, items):
    raise NotImplementedError


# E06 — Reproduce the same four columns and chronological order in Polars. Validate a one-to-one join.
def polars_report(orders, items):
    raise NotImplementedError


# E07 — Compare the pandas and Polars reports in order. Return True for identical columns and values, False otherwise.
def compare(left, right):
    raise NotImplementedError


# E08 — For positive timings in seconds return a tuple of median, minimum and maximum. Reject empty or nonpositive input.
def summary(times):
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from checks import run
    run(sys.modules[__name__])
