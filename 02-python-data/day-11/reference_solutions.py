"""Reference examples for Day 11 — not evidence of completed learning.

Try exercises.py first. Run `python reference_solutions.py` to see these pass the same checks.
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


# E01: parse at load time so every later step works with real datetimes.
def load_orders(path):
    return pd.read_csv(path, parse_dates=TIMESTAMP_COLUMNS)


# E02: build each column of the profile as a Series aligned on column names.
def profile(df):
    n_missing = df.isna().sum()
    return pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "n_missing": n_missing,
        "pct_missing": (100 * n_missing / len(df)).round(2),
        "n_unique": df.nunique(),
    })


# E03: keep=False marks every member of a duplicated group.
def duplicate_key_count(df, cols):
    return int(df.duplicated(subset=cols, keep=False).sum())


# E04: named aggregation; isna() turns "missing" into a countable boolean.
def missing_delivery_by_status(orders):
    summary = (
        orders.assign(missing=orders["order_delivered_customer_date"].isna())
        .groupby("order_status", as_index=False)
        .agg(n_orders=("order_id", "size"), n_missing_delivered=("missing", "sum"))
    )
    return summary.sort_values(["n_missing_delivered", "order_status"], ascending=[False, True]).reset_index(drop=True)


# E05: comparisons with NaT give False, so set the undelivered rows to NA explicitly.
def add_delivery_columns(orders):
    delivered = orders["order_delivered_customer_date"]
    delivery_days = (delivered - orders["order_purchase_timestamp"]).dt.total_seconds() / 86400
    is_late = (delivered.dt.normalize() > orders["order_estimated_delivery_date"].dt.normalize()).astype("boolean")
    is_late[delivered.isna()] = pd.NA
    return orders.assign(delivery_days=delivery_days, is_late=is_late)


# E06: validate="many_to_one" fails loudly if the translation table has duplicate keys.
def clean_products(products, translation):
    renamed = products.rename(columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length",
    })
    merged = renamed.merge(translation, on="product_category_name", how="left", validate="many_to_one")
    return merged.assign(product_category_name_english=merged["product_category_name_english"].fillna("unknown"))


# E07: a stable sort keeps input order on ties, so keep="last" picks the later row.
def latest_review_per_order(reviews):
    ordered = reviews.assign(_answered=pd.to_datetime(reviews["review_answer_timestamp"]))
    ordered = ordered.sort_values("_answered", kind="stable")
    latest = ordered.drop_duplicates("order_id", keep="last").drop(columns="_answered")
    return latest.sort_values("order_id").reset_index(drop=True)


# E08: NFKD splits "ã" into "a" + a combining tilde; drop the combining marks.
def _strip_accents(text):
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def normalise_city(series):
    cleaned = series.str.strip().str.lower().str.replace(r"\s+", " ", regex=True)
    return cleaned.map(_strip_accents, na_action="ignore")


# E09: customer_id is per order; customer_unique_id identifies the person.
def orders_per_person(orders, customers):
    joined = orders.merge(customers, on="customer_id", how="left", validate="many_to_one")
    counts = joined.groupby("customer_unique_id", as_index=False).agg(n_orders=("order_id", "size"))
    return counts.sort_values(["n_orders", "customer_unique_id"], ascending=[False, True]).reset_index(drop=True)


# E10: half-open interval, as in SQL Day 01.
def filter_purchase_period(orders, start, end):
    ts = orders["order_purchase_timestamp"]
    return orders[(ts >= pd.Timestamp(start)) & (ts < pd.Timestamp(end))]


# E11: astype on a dict returns a new frame.
def to_category(df, cols):
    return df.astype({col: "category" for col in cols})


# E12: comparisons involving NaT are False, so missing timestamps never trigger the rules.
def validate_orders(orders):
    issues = []
    purchase = orders["order_purchase_timestamp"]
    rules = [
        (orders["order_delivered_customer_date"] < purchase, "delivered before purchase"),
        (orders["order_approved_at"] < purchase, "approved before purchase"),
        ((orders["order_status"] == "delivered") & orders["order_delivered_customer_date"].isna(),
         "delivered status without delivery date"),
    ]
    for mask, message in rules:
        issues.extend(f"{order_id}: {message}" for order_id in orders.loc[mask, "order_id"])
    return sorted(issues)


if __name__ == "__main__":
    import sys

    from checks import run

    run(sys.modules[__name__])
