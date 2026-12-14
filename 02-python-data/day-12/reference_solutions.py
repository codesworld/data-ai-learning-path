"""Reference examples for Day 12 — not evidence of completed learning.

Try exercises.py first. Run `python reference_solutions.py` to see these pass the same checks.
"""
import numpy as np
import pandas as pd


# E01: named aggregation at the order grain.
def order_totals(items):
    totals = items.groupby("order_id", as_index=False).agg(
        n_items=("order_item_id", "size"),
        items_value=("price", "sum"),
        freight_value=("freight_value", "sum"),
    )
    totals["order_value"] = totals["items_value"] + totals["freight_value"]
    return totals.sort_values("order_id").reset_index(drop=True)


# E02
def payments_per_order(payments):
    per_order = payments.groupby("order_id", as_index=False).agg(
        n_payments=("payment_sequential", "size"),
        payment_value=("payment_value", "sum"),
    )
    return per_order.sort_values("order_id").reset_index(drop=True)


# E03: the naive join pairs every item with every payment of the same order.
def fan_out_totals(orders, items, payments):
    keys = orders[["order_id"]]
    naive = keys.merge(items, on="order_id").merge(payments, on="order_id")["payment_value"].sum()
    correct = payments[payments["order_id"].isin(keys["order_id"])]["payment_value"].sum()
    return {"naive": float(naive), "correct": float(correct)}


# E04: an outer join keeps orders that exist on only one side; treat the missing side as 0.
def reconcile_payments(items, payments, tol=0.01):
    both = order_totals(items)[["order_id", "order_value"]].merge(
        payments_per_order(payments)[["order_id", "payment_value"]],
        on="order_id", how="outer", validate="one_to_one",
    )
    both[["order_value", "payment_value"]] = both[["order_value", "payment_value"]].fillna(0.0)
    both["difference"] = both["payment_value"] - both["order_value"]
    return both[both["difference"].abs() > tol].sort_values("order_id").reset_index(drop=True)


def _delivered(orders):
    return orders[orders["order_status"] == "delivered"]


# E05: join at the item grain, count distinct orders, sum prices.
def revenue_by_state(orders, customers, items):
    joined = (_delivered(orders)[["order_id", "customer_id"]]
              .merge(customers[["customer_id", "customer_state"]], on="customer_id", validate="many_to_one")
              .merge(items[["order_id", "price"]], on="order_id", validate="one_to_many"))
    summary = joined.groupby("customer_state", as_index=False).agg(
        revenue=("price", "sum"), n_orders=("order_id", "nunique"))
    return summary.sort_values(["revenue", "customer_state"], ascending=[False, True]).reset_index(drop=True)


# E06: aggregate items to the order grain first, then group orders by month and reindex.
def monthly_summary(orders, items):
    revenue = items.groupby("order_id")["price"].sum().rename("revenue")
    delivered = _delivered(orders).join(revenue, on="order_id")
    month = delivered["order_purchase_timestamp"].dt.to_period("M").rename("month")
    monthly = delivered.groupby(month).agg(n_orders=("order_id", "size"), revenue=("revenue", "sum"))
    full = pd.period_range(monthly.index.min(), monthly.index.max(), freq="M", name="month")
    monthly = monthly.reindex(full, fill_value=0)
    monthly["revenue"] = monthly["revenue"].astype(float)
    monthly["avg_order_value"] = monthly["revenue"] / monthly["n_orders"].replace(0, np.nan)
    return monthly


# E07: pct_change divides by the previous value; dividing by 0 gives inf, which we hide.
def add_mom_growth(monthly):
    growth = (monthly["revenue"].pct_change() * 100).replace([np.inf, -np.inf], np.nan).round(2)
    return monthly.assign(revenue_mom_pct=growth)


# E08: sort by state, revenue desc, category asc; cumcount is ROW_NUMBER().
def top_categories_per_state(orders, customers, items, products, n=2):
    joined = (_delivered(orders)[["order_id", "customer_id"]]
              .merge(customers[["customer_id", "customer_state"]], on="customer_id", validate="many_to_one")
              .merge(items[["order_id", "product_id", "price"]], on="order_id", validate="one_to_many")
              .merge(products[["product_id", "product_category_name_english"]], on="product_id", validate="many_to_one"))
    revenue = (joined.groupby(["customer_state", "product_category_name_english"], as_index=False)["price"].sum()
               .rename(columns={"product_category_name_english": "category", "price": "revenue"}))
    revenue = revenue.sort_values(["customer_state", "revenue", "category"], ascending=[True, False, True])
    revenue["rank"] = revenue.groupby("customer_state").cumcount() + 1
    return revenue[revenue["rank"] <= n].reset_index(drop=True)


# E09: drop missing is_late before grouping so the denominator is explicit.
def review_score_by_lateness(orders, reviews):
    known = orders[orders["is_late"].notna()][["order_id", "is_late"]].astype({"is_late": bool})
    joined = known.merge(reviews[["order_id", "review_score"]], on="order_id", validate="one_to_one")
    result = joined.groupby("is_late").agg(n_orders=("order_id", "size"), mean_score=("review_score", "mean"))
    return result.assign(mean_score=result["mean_score"].round(3)).sort_index()


# E10
def payment_type_share(payments):
    totals = payments.groupby("payment_type")["payment_value"].sum()
    return (totals / totals.sum()).sort_values(ascending=False).rename("share")


# E11: sort a copy, number within each person, then restore the original order by index.
def add_order_sequence(orders, customers):
    joined = orders.join(customers.set_index("customer_id")["customer_unique_id"], on="customer_id")
    ordered = joined.sort_values(["customer_unique_id", "order_purchase_timestamp", "order_id"])
    ordered["order_number"] = ordered.groupby("customer_unique_id").cumcount() + 1
    return ordered.loc[orders.index]


# E12: build one row per (seller, order) for delivery days, so multi-item orders count once.
def seller_summary(orders, items, min_orders=2):
    delivered = _delivered(orders)
    days = ((delivered["order_delivered_customer_date"] - delivered["order_purchase_timestamp"])
            .dt.total_seconds() / 86400)
    delivered = delivered.assign(delivery_days=days)[["order_id", "delivery_days"]]
    lines = items.merge(delivered, on="order_id", validate="many_to_one")
    revenue = lines.groupby("seller_id")["price"].sum().rename("revenue")
    per_order = lines.drop_duplicates(["seller_id", "order_id"])
    stats = per_order.groupby("seller_id").agg(n_orders=("order_id", "size"), avg_delivery_days=("delivery_days", "mean"))
    summary = stats.join(revenue).reset_index()[["seller_id", "n_orders", "revenue", "avg_delivery_days"]]
    summary = summary[summary["n_orders"] >= min_orders]
    return summary.sort_values(["revenue", "seller_id"], ascending=[False, True]).reset_index(drop=True)


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
