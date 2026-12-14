"""Day 11 exercises — pandas loading, profiling and cleaning on Olist-shaped tables.

Replace each `raise NotImplementedError` with your code, then run:

    python exercises.py

The checks use small sample tables with the Olist column names, so the real dataset is
not needed for them. Every function must return a new object and leave its inputs unchanged.
"""
import unicodedata

import pandas as pd

TIMESTAMP_COLUMNS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]


# E01: Read the orders CSV at `path`, parsing every column in TIMESTAMP_COLUMNS as datetime.
def load_orders(path):
    raise NotImplementedError


# E02: Return a DataFrame indexed by column name (in df's column order) with columns
# "dtype" (str), "n_missing" (int), "pct_missing" (float, 0-100, rounded to 2) and
# "n_unique" (number of distinct non-missing values).
def profile(df):
    raise NotImplementedError


# E03: Return how many rows have a key (the values in `cols`) that appears more than once.
# 0 means cols is a unique key. Count every row in a duplicated group, not just the extras.
def duplicate_key_count(df, cols):
    raise NotImplementedError


# E04: Per order_status: n_orders and n_missing_delivered (missing
# order_delivered_customer_date). Columns: order_status, n_orders, n_missing_delivered.
# Sort by n_missing_delivered descending, then order_status ascending; reset the index.
def missing_delivery_by_status(orders):
    raise NotImplementedError


# E05: Return a copy with two new columns:
# - delivery_days: float days from purchase to customer delivery (NaN if not delivered)
# - is_late: True when the delivery calendar day is after the estimated delivery day,
#   False when on time, and missing (pd.NA, dtype "boolean") when not delivered.
def add_delivery_columns(orders):
    raise NotImplementedError


# E06: Rename the misspelled columns product_name_lenght and product_description_lenght
# to ..._length, add product_category_name_english from the translation table
# (left join on product_category_name), and use "unknown" where no English name exists.
# The result must have exactly one row per input product.
def clean_products(products, translation):
    raise NotImplementedError


# E07: Keep one review per order_id: the one with the latest review_answer_timestamp
# (the column may hold strings; parse it). On equal timestamps keep the row that comes
# later in the input. Return sorted by order_id with a fresh index.
def latest_review_per_order(reviews):
    raise NotImplementedError


# E08: Trim, lowercase, remove accents and collapse inner whitespace in a Series of city
# names: " São  Paulo " -> "sao paulo". Missing values stay missing.
def normalise_city(series):
    raise NotImplementedError


# E09: Count orders per real person: join orders to customers on customer_id and count
# orders per customer_unique_id. Columns: customer_unique_id, n_orders.
# Sort by n_orders descending, then customer_unique_id ascending; reset the index.
def orders_per_person(orders, customers):
    raise NotImplementedError


# E10: Orders whose order_purchase_timestamp is >= start and < end (strings like
# "2017-01-01"). Keep the original index.
def filter_purchase_period(orders, start, end):
    raise NotImplementedError


# E11: Return a copy of df with each column in cols converted to the "category" dtype.
def to_category(df, cols):
    raise NotImplementedError


# E12: Return a sorted list of issue strings, one per problem found:
#   "<order_id>: delivered before purchase"
#   "<order_id>: approved before purchase"
#   "<order_id>: delivered status without delivery date"
# Rows with missing timestamps are not issues for the first two rules.
def validate_orders(orders):
    raise NotImplementedError


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
