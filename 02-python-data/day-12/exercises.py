"""Day 12 exercises — pandas joins, aggregation and time series on Olist-shaped tables.

Replace each `raise NotImplementedError` with your code, then run:

    python exercises.py

Every function must return a new object and leave its inputs unchanged.
"""
import numpy as np
import pandas as pd


# E01: One row per order_id with columns order_id, n_items, items_value (sum of price),
# freight_value (sum) and order_value (items_value + freight_value).
# Sort by order_id; reset the index.
def order_totals(items):
    raise NotImplementedError


# E02: One row per order_id with columns order_id, n_payments, payment_value (sum).
# Sort by order_id; reset the index.
def payments_per_order(payments):
    raise NotImplementedError


# E03: Return {"naive": ..., "correct": ...} as floats, both restricted to orders in `orders`:
# - naive: join orders -> items -> payments on order_id and sum payment_value
# - correct: the true sum of payment_value for those orders
def fan_out_totals(orders, items, payments):
    raise NotImplementedError


# E04: Compare order_value (E01) with payment_value (E02) for every order that appears in
# either table (missing side counts as 0). Return the orders where
# abs(payment_value - order_value) > tol, with columns order_id, order_value,
# payment_value, difference (payment_value - order_value). Sort by order_id; reset index.
def reconcile_payments(items, payments, tol=0.01):
    raise NotImplementedError


# E05: For delivered orders only, revenue (sum of item price) and n_orders (distinct
# orders) per customer_state. Columns customer_state, revenue, n_orders.
# Sort by revenue descending, then customer_state ascending; reset the index.
def revenue_by_state(orders, customers, items):
    raise NotImplementedError


# E06: For delivered orders, per purchase month: n_orders, revenue (sum of item price) and
# avg_order_value (revenue / n_orders). Index: a monthly PeriodIndex named "month" covering
# every month from the first to the last month with data. Empty months get n_orders 0,
# revenue 0.0 and avg_order_value NaN.
def monthly_summary(orders, items):
    raise NotImplementedError


# E07: Return a copy of the E06 table with revenue_mom_pct: the percentage change in
# revenue from the previous month, rounded to 2 decimals. The first month, and any month
# after a month with 0 revenue, gets NaN (never inf).
def add_mom_growth(monthly):
    raise NotImplementedError


# E08: Revenue (sum of item price) per customer_state and product_category_name_english for
# delivered orders; keep the top n categories per state by revenue (ties: category name
# ascending). Columns customer_state, category, revenue, rank (1 = highest).
# Sort by customer_state, then rank; reset the index.
def top_categories_per_state(orders, customers, items, products, n=2):
    raise NotImplementedError


# E09: `orders` has an is_late column (nullable boolean, from Day 11) and `reviews` has one
# row per order. Join them and return, for is_late False and True, n_orders and mean_score
# (mean review_score rounded to 3). Exclude orders whose is_late is missing.
# Index: is_late with values [False, True].
def review_score_by_lateness(orders, reviews):
    raise NotImplementedError


# E10: Share of total payment_value per payment_type, as a Series named "share" indexed by
# payment_type, sorted descending. The shares sum to 1.
def payment_type_share(payments):
    raise NotImplementedError


# E11: Add customer_unique_id and order_number to orders: 1 for each person's first order
# by order_purchase_timestamp, 2 for the second, ... (ties: order_id ascending).
# Keep the original row order and index of `orders`.
def add_order_sequence(orders, customers):
    raise NotImplementedError


# E12: For delivered orders, per seller_id: n_orders (distinct orders), revenue (sum of item
# price) and avg_delivery_days (mean over that seller's distinct orders of days from
# purchase to customer delivery). Keep sellers with n_orders >= min_orders.
# Sort by revenue descending, then seller_id ascending; reset the index.
def seller_summary(orders, items, min_orders=2):
    raise NotImplementedError


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
