# Day 12 — Pandas II: joins, aggregation and time series (Olist)

## Status

**Not started.** Materials are prepared; no exercise has been run or checked, and no Olist result is recorded.

## Goal

Combine Olist tables without inflating totals, summarise them at a stated grain, reconcile the numbers two ways, and answer business questions over time — the pandas version of SQL Day 02 and Day 04.

## Prerequisites

- [Day 11](../day-11/README.md), including Olist downloaded into `data/raw/olist/`.
- SQL Day 02 (joins, cardinality, reconciliation) and Day 04 (window functions).

## Estimated time

One study week (~10 h): ~3 h lesson, ~5 h exercises, ~2 h applying them to the real data and plotting.

## Learning objectives

After this you can…
- Predict the row count of a merge from key cardinality, and protect it with `validate=` and `indicator=`.
- Aggregate to the right grain *before* joining, so measures are not multiplied.
- Use `groupby` with named aggregations, filter groups (SQL `HAVING`), and rank within groups.
- Build a monthly series with no silent gaps, and compute month-over-month change safely.
- Reconcile one measure computed two ways and investigate the differences.
- Draw a simple, labelled chart from a summary table.

## Workflow

1. Read the concepts below and run [00-warmup.py](00-warmup.py) — it shows the fan-out trap on a tiny example.
2. Solve [exercises.py](exercises.py); `python exercises.py` runs [checks.py](checks.py) on small Olist-shaped tables.
3. Compare with [reference_solutions.py](reference_solutions.py) only after an attempt.
4. Apply your functions to the real data (see *Apply to Olist*) and record actual results in [notes.md](notes.md).

## Concepts

### 1. merge = SQL JOIN

```python
orders.merge(customers, on="customer_id", how="left", validate="many_to_one", indicator=True)
```

| SQL | pandas |
|---|---|
| `INNER JOIN` | `how="inner"` (default) |
| `LEFT JOIN` | `how="left"` |
| `FULL OUTER JOIN` | `how="outer"` |
| anti join (`NOT EXISTS`) | `merge(..., how="left", indicator=True)` then keep `_merge == "left_only"` |

`validate="one_to_one" | "one_to_many" | "many_to_one"` raises an error if the keys do not have the cardinality you claim — a cheap guard that turns a silent wrong total into a loud failure. `indicator=True` adds a `_merge` column so you can count unmatched rows.

### 2. The fan-out trap

An Olist order can have several items **and** several payments. Joining orders → items → payments pairs every item with every payment of the same order:

| order | items | payments | rows after joining both |
|---|---|---|---|
| o1 | 2 | 1 | 2 |
| o2 | 1 | 2 | 2 |
| o5 | 2 | 1 | 2 |

Summing `payment_value` over that result counts o1's payment twice. The fix is the same as in SQL: **aggregate each child table to the order grain first, then join one row per order**. Always check: is my total the same as summing the source table directly?

### 3. groupby and named aggregation

```python
items.groupby("order_id", as_index=False).agg(
    n_items=("order_item_id", "size"),
    items_value=("price", "sum"),
)
```

- `size` counts rows; `count` counts non-missing values; `nunique` counts distinct values.
- Filter groups *after* aggregating (SQL `HAVING`): `summary[summary["n_orders"] >= 30]`.
- `transform` returns a value per original row (e.g. each order's share of its customer's spend); `agg` returns one row per group.

### 4. Ranking and order within groups (window functions)

```python
df.sort_values(["state", "revenue"], ascending=[True, False]).groupby("state").cumcount() + 1  # ROW_NUMBER
df.groupby("state")["revenue"].rank(method="first", ascending=False)                         # RANK variants
df.groupby("customer_unique_id")["order_value"].cumsum()                                      # running total
```

As in SQL, decide the tie-breaker explicitly — sort by a second column before `cumcount`.

### 5. Time series without silent gaps

```python
month = orders["order_purchase_timestamp"].dt.to_period("M")
monthly = df.groupby(month).agg(...)
full = pd.period_range(monthly.index.min(), monthly.index.max(), freq="M")
monthly = monthly.reindex(full, fill_value=0)
```

A `groupby` only returns months that have data. If a month has no orders, it simply disappears, and a chart or a month-over-month calculation then compares January with March. Reindex to the full range and decide what each measure should be in an empty month (0 orders, 0 revenue, but average order value *undefined*, not 0).

`pct_change()` divides by the previous value; after a 0 it produces `inf`. Replace `inf` with missing and say so.

### 6. Reconciliation

Compute the same quantity two independent ways and compare: the value of an order from its items (`price + freight_value`) and from its payments (`payment_value`). Most orders match within a cent; the rest are interesting (vouchers, instalment interest, data errors). Report how many differ and by how much — do not just drop them.

### 7. Correlation is not causation

Late orders get worse reviews (you will measure this in E09). That does not prove lateness *causes* low scores on its own — late orders may also be bigger, from certain sellers or regions. Day 13 gives you the tools to ask whether a difference is real and how large it is.

### 8. A chart that answers a question

```python
ax = monthly["revenue"].plot(kind="line", marker="o", title="Delivered-order revenue by purchase month")
ax.set_xlabel("Purchase month"); ax.set_ylabel("Revenue (BRL)")
ax.figure.savefig("monthly_revenue.png", dpi=150, bbox_inches="tight")
```

Title states what is shown, axes have units, and the first and last months are checked — the Olist data starts and ends with partial months.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | `order_totals(items)`: one row per order — items, value, freight, total | Totals equal the column sums of `items` |
| 02 | `payments_per_order(payments)`: one row per order | Total equals `payments.payment_value.sum()` |
| 03 | `fan_out_totals(orders, items, payments)`: naive vs correct payment total | Naive is larger; correct equals the source |
| 04 | `reconcile_payments(items, payments, tol)`: orders whose payments ≠ item value | Orders missing on one side are reported too |
| 05 | `revenue_by_state(orders, customers, items)`: delivered orders only | Sorted by revenue desc, state asc |
| 06 | `monthly_summary(orders, items)`: delivered orders by purchase month | Empty months present: 0 orders, 0 revenue, missing average |
| 07 | `add_mom_growth(monthly)`: month-over-month revenue change in % | After a 0 month the change is missing, not `inf` |
| 08 | `top_categories_per_state(orders, customers, items, products, n)` | Top n per state with rank; ties by category name |
| 09 | `review_score_by_lateness(orders, reviews)`: mean score late vs on time | Undelivered orders excluded |
| 10 | `payment_type_share(payments)`: share of value by payment type | Shares sum to 1, sorted descending |
| 11 | `add_order_sequence(orders, customers)`: 1st, 2nd, … order of each person | Ties by `order_id`; original row order kept |
| 12 | `seller_summary(orders, items, min_orders)`: orders, revenue, average delivery days | Sellers below `min_orders` removed (HAVING) |

*Explain* questions for notes.md: why does joining items and payments inflate totals, and how did you prove your fixed total is right? Why should an empty month have a missing average order value rather than 0? What would you need before claiming lateness *causes* low review scores?

## Apply to Olist

```python
import importlib.util
from pathlib import Path
import pandas as pd
import exercises as ex


def load_module(name, path):
    """Import another day's exercises.py under a different name."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


day11 = load_module("day11", "../day-11/exercises.py")
DATA = Path("../../data/raw/olist")
orders = day11.load_orders(DATA / "olist_orders_dataset.csv")
items = pd.read_csv(DATA / "olist_order_items_dataset.csv")
payments = pd.read_csv(DATA / "olist_order_payments_dataset.csv")
print(ex.fan_out_totals(orders, items, payments))
print(ex.reconcile_payments(items, payments).describe())
```

Record in notes.md: the naive vs correct payment total, how many orders fail reconciliation and the largest differences, revenue by state (top 5), the monthly series with your note on the partial first and last months, the late vs on-time review scores, and a saved `monthly_revenue.png` if you made one (small images are fine to commit).

## Stretch

Plot the share of late orders by month and by state. Then find the five sellers with the most late deliveries among sellers with at least 30 orders, and describe one limitation of that ranking.

## Important pandas pitfalls

- A merge on columns with different dtypes (`int` vs `str` IDs) matches nothing — check `dtypes` first.
- `how="inner"` silently drops unmatched rows; count rows before and after every merge.
- `groupby` drops rows whose key is missing unless you pass `dropna=False`.
- `mean()` of a boolean column is a share (proportion of `True`), which is handy — but missing values are skipped, so state the denominator.
- `as_index=False` (or `.reset_index()`) keeps the group key as a column; otherwise it becomes the index.

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Official documentation | [Merge, join, concatenate](https://pandas.pydata.org/docs/user_guide/merging.html) | `merge`, `validate`, `indicator` | Core |
| Official documentation | [Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html) | `agg`, `transform`, `filter` | Core |
| Official documentation | [Time series / date functionality](https://pandas.pydata.org/docs/user_guide/timeseries.html) | Periods, resampling, `period_range` | Core |
| Official documentation | [Chart visualization](https://pandas.pydata.org/docs/user_guide/visualization.html) | `DataFrame.plot` | Further |
| Book | [Python for Data Analysis, 3rd ed.](https://wesmckinney.com/book/) (Wes McKinney, free online) | Chapters on data wrangling and group operations | Further |

## Done when

- [ ] All twelve exercises attempted; `python exercises.py` reports 12 passed.
- [ ] Functions applied to the real Olist files; actual results recorded in notes.md.
- [ ] Fan-out demonstrated and the corrected total reconciled against the source table.
- [ ] *Explain* questions answered; one corrected mistake documented.
