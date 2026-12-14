"""Self-checks for Day 12 on small Olist-shaped sample tables. Do not edit."""
import numpy as np
import pandas as pd

CHECKS = []


def check(func):
    CHECKS.append(func)
    return func


T = pd.Timestamp


def sample():
    orders = pd.DataFrame({
        "order_id": ["o1", "o2", "o3", "o4", "o5"],
        "customer_id": ["c1", "c2", "c3", "c4", "c5"],
        "order_status": ["delivered", "delivered", "delivered", "canceled", "delivered"],
        "order_purchase_timestamp": [T("2017-01-05"), T("2017-01-20"), T("2017-03-02"), T("2017-03-10"), T("2017-03-15")],
        "order_delivered_customer_date": [T("2017-01-10"), T("2017-02-05"), T("2017-03-06"), pd.NaT, T("2017-03-30")],
        "order_estimated_delivery_date": [T("2017-01-20"), T("2017-02-01"), T("2017-03-15"), T("2017-03-25"), T("2017-03-25")],
    })
    customers = pd.DataFrame({
        "customer_id": ["c1", "c2", "c3", "c4", "c5"],
        "customer_unique_id": ["u1", "u2", "u1", "u3", "u2"],
        "customer_state": ["SP", "RJ", "SP", "MG", "RJ"],
    })
    items = pd.DataFrame({
        "order_id": ["o1", "o1", "o2", "o3", "o4", "o5", "o5"],
        "order_item_id": [1, 2, 1, 1, 1, 1, 2],
        "product_id": ["p1", "p2", "p3", "p1", "p2", "p3", "p3"],
        "seller_id": ["s1", "s1", "s2", "s1", "s2", "s2", "s2"],
        "price": [100.0, 50.0, 200.0, 100.0, 50.0, 80.0, 80.0],
        "freight_value": [10.0, 5.0, 20.0, 10.0, 5.0, 8.0, 8.0],
    })
    payments = pd.DataFrame({
        "order_id": ["o1", "o2", "o2", "o3", "o4", "o5"],
        "payment_sequential": [1, 1, 2, 1, 1, 1],
        "payment_type": ["credit_card", "credit_card", "voucher", "boleto", "credit_card", "credit_card"],
        "payment_value": [165.0, 100.0, 120.0, 110.0, 55.0, 170.0],
    })
    products = pd.DataFrame({
        "product_id": ["p1", "p2", "p3"],
        "product_category_name_english": ["health_beauty", "sports_leisure", "toys"],
    })
    reviews = pd.DataFrame({"order_id": ["o1", "o2", "o3", "o4", "o5"], "review_score": [5, 2, 4, 1, 1]})
    return orders, customers, items, payments, products, reviews


def frames_equal(got, expected):
    pd.testing.assert_frame_equal(got.reset_index(drop=True), expected, check_dtype=False)


def untouched(func):
    """Run func on fresh sample tables and fail if any input table was modified."""
    tables = sample()
    copies = [t.copy() for t in tables]
    result = func(*tables)
    for before, after in zip(copies, tables):
        pd.testing.assert_frame_equal(before, after, obj="an input table was modified;")
    return result


@check
def e01(m):
    got = untouched(lambda o, c, i, p, pr, r: m.order_totals(i))
    expected = pd.DataFrame({"order_id": ["o1", "o2", "o3", "o4", "o5"], "n_items": [2, 1, 1, 1, 2],
                             "items_value": [150.0, 200.0, 100.0, 50.0, 160.0],
                             "freight_value": [15.0, 20.0, 10.0, 5.0, 16.0],
                             "order_value": [165.0, 220.0, 110.0, 55.0, 176.0]})
    frames_equal(got, expected)


@check
def e02(m):
    got = untouched(lambda o, c, i, p, pr, r: m.payments_per_order(p))
    expected = pd.DataFrame({"order_id": ["o1", "o2", "o3", "o4", "o5"], "n_payments": [1, 2, 1, 1, 1],
                             "payment_value": [165.0, 220.0, 110.0, 55.0, 170.0]})
    frames_equal(got, expected)


@check
def e03(m):
    got = untouched(lambda o, c, i, p, pr, r: m.fan_out_totals(o, i, p))
    assert got == {"naive": 1055.0, "correct": 720.0}, got
    got = untouched(lambda o, c, i, p, pr, r: m.fan_out_totals(o[o["order_id"] != "o5"], i, p))
    assert got == {"naive": 715.0, "correct": 550.0}, "restrict both totals to the given orders"


@check
def e04(m):
    got = untouched(lambda o, c, i, p, pr, r: m.reconcile_payments(i, p))
    frames_equal(got, pd.DataFrame({"order_id": ["o5"], "order_value": [176.0], "payment_value": [170.0], "difference": [-6.0]}))
    _, _, items, payments, _, _ = sample()
    extra = pd.concat([payments, pd.DataFrame({"order_id": ["o9"], "payment_sequential": [1],
                                               "payment_type": ["voucher"], "payment_value": [30.0]})])
    got = m.reconcile_payments(items, extra)
    assert list(got["order_id"]) == ["o5", "o9"], "an order with payments but no items must be reported"
    assert got.loc[got["order_id"] == "o9", "order_value"].iloc[0] == 0


@check
def e05(m):
    got = untouched(lambda o, c, i, p, pr, r: m.revenue_by_state(o, c, i))
    frames_equal(got, pd.DataFrame({"customer_state": ["RJ", "SP"], "revenue": [360.0, 250.0], "n_orders": [2, 2]}))


@check
def e06(m):
    got = untouched(lambda o, c, i, p, pr, r: m.monthly_summary(o, i))
    assert isinstance(got.index, pd.PeriodIndex) and got.index.name == "month", "index should be a PeriodIndex named month"
    assert [str(x) for x in got.index] == ["2017-01", "2017-02", "2017-03"], "the empty month 2017-02 is missing"
    assert list(got["n_orders"]) == [2, 0, 2] and list(got["revenue"]) == [350.0, 0.0, 260.0]
    assert got["avg_order_value"].iloc[0] == 175.0 and np.isnan(got["avg_order_value"].iloc[1]), "empty month average should be NaN"


@check
def e07(m):
    monthly = pd.DataFrame({"n_orders": [2, 0, 2, 3], "revenue": [350.0, 0.0, 260.0, 390.0]},
                           index=pd.period_range("2017-01", periods=4, freq="M", name="month"))
    before = monthly.copy()
    got = m.add_mom_growth(monthly)
    pd.testing.assert_frame_equal(before, monthly, obj="input was modified;")
    growth = list(got["revenue_mom_pct"])
    assert np.isnan(growth[0]) and growth[1] == -100.0, growth
    assert np.isnan(growth[2]), "change after a 0 month should be NaN, not inf"
    assert growth[3] == 50.0, growth


@check
def e08(m):
    got = untouched(lambda o, c, i, p, pr, r: m.top_categories_per_state(o, c, i, pr, n=2))
    frames_equal(got, pd.DataFrame({"customer_state": ["RJ", "SP", "SP"],
                                    "category": ["toys", "health_beauty", "sports_leisure"],
                                    "revenue": [360.0, 200.0, 50.0], "rank": [1, 1, 2]}))
    got = untouched(lambda o, c, i, p, pr, r: m.top_categories_per_state(o, c, i, pr, n=1))
    assert list(got["category"]) == ["toys", "health_beauty"]


@check
def e09(m):
    orders, _, _, _, _, reviews = sample()
    late = (orders["order_delivered_customer_date"] > orders["order_estimated_delivery_date"]).astype("boolean")
    late[orders["order_delivered_customer_date"].isna()] = pd.NA
    orders = orders.assign(is_late=late)
    got = m.review_score_by_lateness(orders, reviews)
    assert list(got.index) == [False, True], list(got.index)
    assert list(got["n_orders"]) == [2, 2], "undelivered orders should be excluded"
    assert list(got["mean_score"]) == [4.5, 1.5]


@check
def e10(m):
    got = untouched(lambda o, c, i, p, pr, r: m.payment_type_share(p))
    assert got.name == "share" and list(got.index) == ["credit_card", "voucher", "boleto"], list(got.index)
    assert np.isclose(got.sum(), 1.0) and np.isclose(got["credit_card"], 490 / 720)


@check
def e11(m):
    orders, customers, *_ = sample()
    shuffled = orders.iloc[[4, 0, 3, 2, 1]]
    before = shuffled.copy()
    got = m.add_order_sequence(shuffled, customers)
    pd.testing.assert_frame_equal(before, shuffled, obj="orders was modified;")
    assert list(got.index) == [4, 0, 3, 2, 1], "keep the original row order and index"
    assert list(got["order_id"]) == ["o5", "o1", "o4", "o3", "o2"]
    assert list(got["order_number"]) == [2, 1, 1, 2, 1], list(got["order_number"])
    assert list(got["customer_unique_id"]) == ["u2", "u1", "u3", "u1", "u2"]


@check
def e12(m):
    got = untouched(lambda o, c, i, p, pr, r: m.seller_summary(o, i, min_orders=2))
    frames_equal(got, pd.DataFrame({"seller_id": ["s2", "s1"], "n_orders": [2, 2],
                                    "revenue": [360.0, 250.0], "avg_delivery_days": [15.5, 4.5]}))
    got = untouched(lambda o, c, i, p, pr, r: m.seller_summary(o, i, min_orders=3))
    assert len(got) == 0, "min_orders is a HAVING filter"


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
