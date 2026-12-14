"""Reference answers. Try the exercises first."""
import polars as pl


# E01 — Return a new frame with stripped, uppercase state codes. Preserve nulls.
def clean_state(df):
    return df.with_columns(pl.col('state').str.strip_chars().str.to_uppercase())


# E02 — Parse purchased as a Date using strict ISO parsing.
def parse_dates(df):
    return df.with_columns(pl.col('purchased').str.to_date('%Y-%m-%d'))


# E03 — Select February 2018 using a half-open range on the parsed date.
def february(df):
    return parse_dates(df).filter(pl.col('purchased').is_between(pl.date(2018,2,1), pl.date(2018,3,1), closed='left'))


# E04 — Return a one-row DataFrame with the null count for every input column.
def missing(df):
    return df.null_count()


# E05 — Add a nullable boolean late for strictly positive days_late.
def late_flag(df):
    return df.with_columns((pl.col('days_late') > 0).alias('late'))


# E06 — Clean states, then return state, orders and known counts by state. Sort ascending with null last.
def by_state(df):
    return (clean_state(df).group_by('state')
            .agg(pl.len().alias('orders'), pl.col('cents').count().alias('known'))
            .sort('state', nulls_last=True))


# E07 — Return the two largest known amounts, then ascending order_id for ties.
def top_two(df):
    return df.drop_nulls('cents').sort(['cents','order_id'], descending=[True,False]).head(2)


# E08 — Add state_cents using a window over cleaned states. All-null amounts must remain unknown.
def state_total(df):
    value = pl.col('cents')
    return clean_state(df).with_columns(
        pl.when(value.count().over('state') > 0)
        .then(value.sum().over('state')).otherwise(None).alias('state_cents')
    )


# E09 — Left join cleaned states to the lookup on state. Require unique lookup keys and preserve left order.
def enrich(df, lookup):
    return clean_state(df).join(lookup,on='state',how='left',validate='m:1',maintain_order='left')


# E10 — Return an uncollected LazyFrame selecting order_id and cents for known amounts, sorted by ID.
def lazy_known(df):
    return (df.lazy().filter(pl.col('cents').is_not_null())
            .select('order_id','cents').sort('order_id'))


if __name__ == "__main__":
    import sys
    from checks import run
    run(sys.modules[__name__])
