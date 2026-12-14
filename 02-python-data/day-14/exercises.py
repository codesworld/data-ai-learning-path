"""Fill in each function. Run python exercises.py."""
import polars as pl


# E01 — Return a new frame with stripped, uppercase state codes. Preserve nulls.
def clean_state(df):
    raise NotImplementedError


# E02 — Parse purchased as a Date using strict ISO parsing.
def parse_dates(df):
    raise NotImplementedError


# E03 — Select February 2018 using a half-open range on the parsed date.
def february(df):
    raise NotImplementedError


# E04 — Return a one-row DataFrame with the null count for every input column.
def missing(df):
    raise NotImplementedError


# E05 — Add a nullable boolean late for strictly positive days_late.
def late_flag(df):
    raise NotImplementedError


# E06 — Clean states, then return state, orders and known counts by state. Sort ascending with null last.
def by_state(df):
    raise NotImplementedError


# E07 — Return the two largest known amounts, then ascending order_id for ties.
def top_two(df):
    raise NotImplementedError


# E08 — Add state_cents using a window over cleaned states. All-null amounts must remain unknown.
def state_total(df):
    raise NotImplementedError


# E09 — Left join cleaned states to the lookup on state. Require unique lookup keys and preserve left order.
def enrich(df, lookup):
    raise NotImplementedError


# E10 — Return an uncollected LazyFrame selecting order_id and cents for known amounts, sorted by ID.
def lazy_known(df):
    raise NotImplementedError


if __name__ == "__main__":
    import sys
    from checks import run
    run(sys.modules[__name__])
