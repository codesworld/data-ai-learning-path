"""Reference answers. Try the exercises first."""
import polars as pl
import pandas as pd


# E01 — Return Q1 2018 order_id and month (YYYY-MM), preserving input order. Use all statuses.
def pandas_q1(orders):
    t = pd.to_datetime(orders['order_purchase_timestamp'], format='%Y-%m-%d %H:%M:%S')
    mask = (t >= '2018-01-01') & (t < '2018-04-01')
    return orders.loc[mask, ['order_id']].assign(month=t[mask].dt.strftime('%Y-%m'))


# E02 — Build the equivalent Polars cohort, returning order_id and month.
def polars_q1(orders):
    t = pl.col('order_purchase_timestamp').str.to_datetime('%Y-%m-%d %H:%M:%S')
    return (orders.filter(t.is_between(pl.datetime(2018,1,1),pl.datetime(2018,4,1),closed='left'))
            .select('order_id',t.dt.strftime('%Y-%m').alias('month')))


# E03 — Sum valid two-decimal price strings per order as integer cents. Return order_id and cents sorted by ID.
def pandas_lines(items):
    from decimal import Decimal
    cents = items['price'].map(lambda x: int(Decimal(x) * 100))
    return items.assign(cents=cents).groupby('order_id',as_index=False)['cents'].sum()


# E04 — Produce the same cents summary in Polars.
def polars_lines(items):
    cents = (pl.col('price').cast(pl.Decimal(precision=16,scale=2))*100).cast(pl.Int64)
    return items.group_by('order_id').agg(cents.sum().alias('cents')).sort('order_id')


# E05 — Return one row per observed month with month, orders, missing and cents. Keep orders without lines. Check join cardinality.
def pandas_report(orders, items):
    lines = pandas_lines(items).astype({'cents':'Int64'})
    x = pandas_q1(orders).merge(lines,on='order_id',how='left',validate='one_to_one')
    return (x.assign(missing=x.cents.isna()).groupby('month',as_index=False)
            .agg(orders=('order_id','size'),missing=('missing','sum'),cents=('cents','sum')))


# E06 — Reproduce the same four columns and chronological order in Polars. Validate a one-to-one join.
def polars_report(orders, items):
    x = polars_q1(orders).join(polars_lines(items),on='order_id',how='left',validate='1:1')
    return (x.group_by('month').agg(pl.len().alias('orders'),
            pl.col('cents').null_count().alias('missing'),pl.col('cents').sum())
            .sort('month'))


# E07 — Compare the pandas and Polars reports in order. Return True for identical columns and values, False otherwise.
def compare(left, right):
    return (list(left.columns) == right.columns and
            list(left.itertuples(index=False, name=None)) == right.rows())


# E08 — For positive timings in seconds return a tuple of median, minimum and maximum. Reject empty or nonpositive input.
def summary(times):
    from statistics import median
    if not times or min(times) <= 0:
        raise ValueError('Expected positive durations')
    return median(times), min(times), max(times)


if __name__ == "__main__":
    import sys
    from checks import run
    run(sys.modules[__name__])
