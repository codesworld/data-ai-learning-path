"""Self-checks for Day 11 on small Olist-shaped sample tables. Do not edit."""
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

CHECKS = []


def check(func):
    CHECKS.append(func)
    return func


T = pd.Timestamp


def sample_orders():
    return pd.DataFrame({
        "order_id": ["o1", "o2", "o3", "o4", "o5"],
        "customer_id": ["c1", "c2", "c3", "c4", "c5"],
        "order_status": ["delivered", "delivered", "shipped", "canceled", "invoiced"],
        "order_purchase_timestamp": [T("2017-01-01 10:00"), T("2017-01-15 09:00"), T("2017-02-01 08:00"),
                                     T("2017-02-01 00:00"), T("2017-03-10 12:00")],
        "order_approved_at": [T("2017-01-01 11:00"), T("2017-01-15 10:00"), T("2017-02-01 09:00"),
                              pd.NaT, T("2017-03-09 12:00")],
        "order_delivered_carrier_date": [T("2017-01-03"), T("2017-01-17"), T("2017-02-03"), pd.NaT, T("2017-03-12")],
        "order_delivered_customer_date": [T("2017-01-06 18:00"), T("2017-01-30 15:00"), pd.NaT, pd.NaT,
                                          pd.NaT],
        "order_estimated_delivery_date": [T("2017-01-10"), T("2017-01-30"), T("2017-02-20"), T("2017-02-20"),
                                          T("2017-03-30")],
    })


def unchanged(before, after, name="input"):
    pd.testing.assert_frame_equal(before, after, obj=f"{name} was modified;")


@check
def e01(m):
    orders = sample_orders()
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "orders.csv"
        orders.to_csv(path, index=False)
        loaded = m.load_orders(path)
    for col in m.TIMESTAMP_COLUMNS:
        assert pd.api.types.is_datetime64_any_dtype(loaded[col]), f"{col} is not parsed as datetime"
    assert loaded["order_delivered_customer_date"].isna().sum() == 3


@check
def e02(m):
    df = pd.DataFrame({"a": [1, 2, 2, None], "b": ["x", "y", "y", "y"]})
    p = m.profile(df)
    assert list(p.index) == ["a", "b"], "one row per column, in column order"
    assert list(p.columns) == ["dtype", "n_missing", "pct_missing", "n_unique"], list(p.columns)
    assert p.loc["a", "n_missing"] == 1 and p.loc["a", "pct_missing"] == 25.0
    assert p.loc["a", "n_unique"] == 2 and p.loc["b", "n_unique"] == 2, "n_unique ignores missing"
    assert p["dtype"].tolist() == [str(dtype) for dtype in df.dtypes], "report the actual dtype of each input column"


@check
def e03(m):
    items = pd.DataFrame({"order_id": ["o1", "o1", "o2", "o2"], "order_item_id": [1, 2, 1, 1]})
    assert m.duplicate_key_count(items, ["order_id", "order_item_id"]) == 2
    assert m.duplicate_key_count(items, ["order_id"]) == 4
    assert m.duplicate_key_count(sample_orders(), ["order_id"]) == 0


@check
def e04(m):
    orders = sample_orders()
    before = orders.copy()
    got = m.missing_delivery_by_status(orders)
    expected = pd.DataFrame({"order_status": ["canceled", "invoiced", "shipped", "delivered"],
                             "n_orders": [1, 1, 1, 2], "n_missing_delivered": [1, 1, 1, 0]})
    pd.testing.assert_frame_equal(got.reset_index(drop=True), expected, check_dtype=False)
    unchanged(before, orders)


@check
def e05(m):
    orders = sample_orders()
    before = orders.copy()
    out = m.add_delivery_columns(orders)
    unchanged(before, orders)
    assert np.isclose(out.loc[0, "delivery_days"], 5 + 8 / 24), out.loc[0, "delivery_days"]
    assert np.isnan(out.loc[2, "delivery_days"]), "undelivered order should have NaN delivery_days"
    assert str(out["is_late"].dtype) == "boolean", f"is_late dtype should be 'boolean', got {out['is_late'].dtype}"
    assert out.loc[0, "is_late"] == False  # noqa: E712 - explicit value check
    assert out.loc[1, "is_late"] == False, "delivered on the estimated day is on time"  # noqa: E712
    assert pd.isna(out.loc[2, "is_late"]), "undelivered order should be missing, not False"


@check
def e06(m):
    products = pd.DataFrame({
        "product_id": ["p1", "p2", "p3"],
        "product_category_name": ["beleza_saude", None, "categoria_nova"],
        "product_name_lenght": [40, 50, 60],
        "product_description_lenght": [300, 400, 500],
    })
    translation = pd.DataFrame({"product_category_name": ["beleza_saude", "esporte_lazer"],
                                "product_category_name_english": ["health_beauty", "sports_leisure"]})
    before = products.copy()
    out = m.clean_products(products, translation)
    unchanged(before, products, "products")
    assert len(out) == 3, "row count changed"
    assert "product_name_length" in out and "product_name_lenght" not in out
    assert "product_description_length" in out
    assert list(out["product_category_name_english"]) == ["health_beauty", "unknown", "unknown"]


@check
def e07(m):
    reviews = pd.DataFrame({
        "review_id": ["r1", "r2", "r3", "r4", "r5"],
        "order_id": ["o2", "o1", "o1", "o3", "o3"],
        "review_score": [5, 1, 4, 3, 2],
        "review_answer_timestamp": ["2017-02-01 10:00", "2017-01-05 10:00", "2017-01-07 10:00",
                                    "2017-03-01 10:00", "2017-03-01 10:00"],
    })
    before = reviews.copy()
    out = m.latest_review_per_order(reviews)
    unchanged(before, reviews, "reviews")
    assert list(out["order_id"]) == ["o1", "o2", "o3"]
    assert list(out["review_id"]) == ["r3", "r1", "r5"], list(out["review_id"])
    assert list(out.index) == [0, 1, 2], "reset the index"


@check
def e08(m):
    cities = pd.Series([" São  Paulo ", "RIO DE JANEIRO", "brasília", None])
    out = m.normalise_city(cities)
    assert list(out[:3]) == ["sao paulo", "rio de janeiro", "brasilia"], list(out[:3])
    assert pd.isna(out[3]), "missing should stay missing"


@check
def e09(m):
    orders = pd.DataFrame({"order_id": ["o1", "o2", "o3", "o4"], "customer_id": ["c1", "c2", "c3", "c4"]})
    customers = pd.DataFrame({"customer_id": ["c1", "c2", "c3", "c4"],
                              "customer_unique_id": ["u9", "u1", "u9", "u2"]})
    out = m.orders_per_person(orders, customers)
    expected = pd.DataFrame({"customer_unique_id": ["u9", "u1", "u2"], "n_orders": [2, 1, 1]})
    pd.testing.assert_frame_equal(out.reset_index(drop=True), expected, check_dtype=False)


@check
def e10(m):
    orders = sample_orders()
    out = m.filter_purchase_period(orders, "2017-02-01", "2017-03-01")
    assert list(out["order_id"]) == ["o3", "o4"], "start is included (o4 is exactly at midnight)"
    assert list(out.index) == [2, 3], "keep the original index"
    assert list(m.filter_purchase_period(orders, "2017-01-01", "2017-01-01 10:00")["order_id"]) == [], "end is excluded"


@check
def e11(m):
    df = pd.DataFrame({"state": ["SP", "RJ", "SP"], "n": [1, 2, 3]})
    before = df.copy()
    out = m.to_category(df, ["state"])
    unchanged(before, df)
    assert str(out["state"].dtype) == "category" and str(out["n"].dtype) == "int64"
    assert list(out["state"].astype(str)) == ["SP", "RJ", "SP"]


@check
def e12(m):
    orders = sample_orders()
    orders.loc[4, "order_status"] = "delivered"  # o5 becomes: delivered status, no delivery date, approved before purchase
    orders.loc[1, "order_delivered_customer_date"] = T("2017-01-10")  # o2: delivered before purchase
    issues = m.validate_orders(orders)
    assert issues == [
        "o2: delivered before purchase",
        "o5: approved before purchase",
        "o5: delivered status without delivery date",
    ], issues


def run(module):
    passed = failed = todo = 0
    for func in CHECKS:
        name = func.__name__.upper()
        try:
            func(module)
        except NotImplementedError:
            todo += 1
            print(f"{name}  TODO")
        except AssertionError as error:
            failed += 1
            print(f"{name}  FAIL  {error}")
        except Exception as error:  # report any crash as a failure, keep going
            failed += 1
            print(f"{name}  ERROR {type(error).__name__}: {error}")
        else:
            passed += 1
            print(f"{name}  PASS")
    print(f"\n{passed} passed, {failed} failed, {todo} not attempted (of {len(CHECKS)})")
    return failed == 0 and todo == 0
