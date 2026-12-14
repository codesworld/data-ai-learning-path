"""Day 12 warm-up: the fan-out trap on a tiny example. Run with `python 00-warmup.py`."""
import pandas as pd

items = pd.DataFrame({"order_id": ["o1", "o1", "o2"], "price": [100.0, 50.0, 200.0]})
payments = pd.DataFrame({"order_id": ["o1", "o2", "o2"], "payment_value": [150.0, 100.0, 100.0]})

print("items rows:", len(items), "| payments rows:", len(payments))
joined = items.merge(payments, on="order_id")
print("rows after joining items and payments:", len(joined))
print(joined)

print("\nnaive payment total :", joined["payment_value"].sum())
print("true payment total  :", payments["payment_value"].sum())

per_order = payments.groupby("order_id", as_index=False)["payment_value"].sum()
fixed = items.groupby("order_id", as_index=False)["price"].sum().merge(per_order, on="order_id", validate="one_to_one")
print("\naggregate first, then join one row per order:")
print(fixed)
print("fixed payment total :", fixed["payment_value"].sum())

try:
    items.merge(payments, on="order_id", validate="one_to_one")
except pd.errors.MergeError as error:
    print("\nvalidate= catches the wrong assumption:", error)
