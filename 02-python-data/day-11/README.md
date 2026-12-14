# Day 11 — Pandas I: loading, profiling and cleaning (Olist)

## Status

**Not started.** Materials are prepared; no exercise has been run or checked, and no Olist result is recorded.

## Goal

Load a real multi-table dataset into pandas, state the grain of each table, profile types and missing values, and clean what needs cleaning — with checks that prove the cleaning did what you intended. This is the SQL Day 01/06 mindset (NULL semantics, data quality) in Python.

## Prerequisites

- [Day 10](../day-10/README.md) (NumPy) and SQL Day 01–02 (grain, NULL, joins).
- pandas 2.x (`pip install pandas`; preinstalled in Colab).
- The Olist dataset downloaded as described in [Data](#data). The self-checks do not need it; the *Apply to Olist* part does.

## Estimated time

One study week (~10 h): ~3 h lesson, ~5 h exercises, ~2 h applying them to the real data.

## Data

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle — about 100k orders from 2016–2018 across several linked CSV files. License: **CC BY-NC-SA 4.0** (non-commercial, share-alike, attribution); record the version and download date in notes.md.

1. Download the archive from Kaggle (an account is needed).
2. Unzip the CSV files into `data/raw/olist/` at the repository root. That folder is ignored by Git; never commit the raw files.
3. Run `python 00-warmup.py` to list the files, columns and row counts you actually have.

The tables used this week (verify the column names against your download):

| File | Grain (one row per…) | Key columns |
|---|---|---|
| `olist_orders_dataset.csv` | order | `order_id`, `customer_id`, `order_status`, five timestamp columns |
| `olist_customers_dataset.csv` | customer **per order** | `customer_id`, `customer_unique_id`, `customer_city`, `customer_state` |
| `olist_order_items_dataset.csv` | item within an order | `order_id`, `order_item_id`, `product_id`, `seller_id`, `price`, `freight_value` |
| `olist_order_reviews_dataset.csv` | review (check it!) | `review_id`, `order_id`, `review_score`, timestamps |
| `olist_products_dataset.csv` | product | `product_id`, `product_category_name`, size and weight columns |
| `product_category_name_translation.csv` | category | Portuguese → English category name |

Known traps, which the exercises make you handle: `customer_id` is a new ID for every order — the real person is `customer_unique_id`; a few product columns are misspelled (`product_name_lenght`); delivery dates are missing for orders that were never delivered; review IDs and orders are not one-to-one.

## Learning objectives

After this you can…
- Read CSVs with explicit date parsing, and inspect a DataFrame's shape, dtypes, missing values and cardinality.
- State and test the grain of a table (is this column set a unique key?).
- Explain `NaN`/`NaT`/`pd.NA` and why missing is not the same as zero or `False`.
- Clean strings, dates and categories with vectorised `.str` / `.dt` methods.
- Remove duplicates deliberately, with a rule for which row wins.
- Write validation checks that return the problems they find.

## Workflow

1. Read the concepts below and run [00-warmup.py](00-warmup.py).
2. Solve [exercises.py](exercises.py); `python exercises.py` runs [checks.py](checks.py) on small Olist-shaped sample tables.
3. Compare with [reference_solutions.py](reference_solutions.py) only after an attempt.
4. Apply your functions to the real Olist files (see *Apply to Olist*) and record the actual numbers in [notes.md](notes.md).

## Concepts

### 1. Series, DataFrame, index

A `Series` is a labelled 1-D array; a `DataFrame` is a table of Series sharing one **index** (row labels). Every column is backed by a NumPy-like array, which is why Day 10's vectorised thinking applies: `df["price"] * 1.1` works on the whole column at once.

```python
import pandas as pd
orders = pd.read_csv(path, parse_dates=["order_purchase_timestamp"])
orders.shape, orders.dtypes, orders.head()
orders.info()                       # dtypes + non-null counts
orders["order_status"].value_counts(dropna=False)
```

Select with `df["col"]` (one column), `df[["a", "b"]]` (several), `df.loc[mask, "col"]` (by label/boolean mask), `df.iloc[0:5]` (by position).

### 2. Grain first

Before any analysis, answer: *one row per what?* Then test it:

```python
orders["order_id"].is_unique                              # one row per order?
items.duplicated(subset=["order_id", "order_item_id"]).sum()  # composite key
```

If you join two tables without knowing their grain, totals inflate silently — Day 12 is about exactly that.

### 3. Missing values

| Marker | Where | Note |
|---|---|---|
| `NaN` | float columns | `NaN == NaN` is `False`, like SQL `NULL = NULL` |
| `NaT` | datetime columns | "not a time" |
| `pd.NA` | nullable dtypes (`Int64`, `boolean`, `string`) | three-valued logic, like SQL |

`df.isna().sum()` counts them per column. Most aggregations skip missing values (`mean` of `[1, NaN, 3]` is 2), exactly like SQL `AVG`. Filling with 0 changes the meaning — an undelivered order does not have "0 delivery days". Decide per column whether missing means *unknown*, *not applicable* or *really zero*, and write that decision down.

### 4. Dtypes matter

- Dates read as `object` (strings) until you parse them: `parse_dates=[...]` or `pd.to_datetime(col, errors="coerce")` (bad values become `NaT` instead of crashing — then count them).
- Low-cardinality text such as `customer_state` (27 values) can be `category`: smaller and faster.
- `int64` cannot hold missing values; pandas silently turns such a column into `float64`. Use the nullable `Int64` when you need integers with gaps.

### 5. Vectorised string and date methods

```python
customers["customer_city"].str.strip().str.lower()
orders["order_purchase_timestamp"].dt.to_period("M")     # month
(orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]).dt.days
```

Removing accents (`são paulo` → `sao paulo`) needs Unicode normalisation: `unicodedata.normalize("NFKD", s)` splits `ã` into `a` + a combining mark, which you then drop.

### 6. Duplicates need a rule

`df.drop_duplicates()` removes fully identical rows. Usually you need a business rule instead — *keep the latest review per order*:

```python
reviews.sort_values("review_answer_timestamp").drop_duplicates("order_id", keep="last")
```

Always count rows before and after, and explain the difference.

### 7. Do not modify a slice

```python
delivered = orders[orders["order_status"] == "delivered"]
delivered["x"] = 1          # warning in pandas 2, silently ignored or confusing
delivered = orders[orders["order_status"] == "delivered"].copy()   # explicit copy
orders = orders.assign(x=1)                                        # or build a new frame
```

Prefer functions that take a DataFrame and **return a new one** (`assign`, `rename`, `merge`); never change the input. All exercises follow that rule, and the checks verify it.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | `load_orders(path)`: read the orders CSV with all five timestamp columns parsed | Timestamp columns are `datetime64` |
| 02 | `profile(df)`: per column dtype, missing count, missing %, unique count | One row per column, in column order |
| 03 | `duplicate_key_count(df, cols)`: rows whose key appears more than once | 0 means `cols` is a unique key |
| 04 | `missing_delivery_by_status(orders)`: missing delivered date per status | Sorted by count descending, status ascending |
| 05 | `add_delivery_columns(orders)`: `delivery_days`, `is_late` (nullable) | Undelivered → missing, not 0 or `False`; input unchanged |
| 06 | `clean_products(products, translation)`: fix misspelled columns, add English category | Missing category → `"unknown"`; row count unchanged |
| 07 | `latest_review_per_order(reviews)`: one review per order, latest answer wins | Unique `order_id`; ties keep the later row |
| 08 | `normalise_city(series)`: trim, lowercase, remove accents, collapse spaces | `" São  Paulo "` → `"sao paulo"` |
| 09 | `orders_per_person(orders, customers)`: orders per `customer_unique_id` | Shows repeat customers that `customer_id` hides |
| 10 | `filter_purchase_period(orders, start, end)`: half-open period | Includes `start`, excludes `end` |
| 11 | `to_category(df, cols)`: convert columns to `category` | Values unchanged; input unchanged |
| 12 | `validate_orders(orders)`: list of human-readable issues | Detects delivered-before-purchase, approved-before-purchase, delivered without date |

*Explain* questions for notes.md: what is the grain of each Olist table you used, and how did you test it? Why is `customer_unique_id` needed? Why must `is_late` be missing (not `False`) for undelivered orders?

## Apply to Olist

After the checks pass, run your functions on the real files, for example in a notebook from [the template](../../templates/colab-session.ipynb):

```python
from pathlib import Path
import pandas as pd
import exercises as ex

DATA = Path("../../data/raw/olist")
orders = ex.load_orders(DATA / "olist_orders_dataset.csv")
print(ex.profile(orders))
print(ex.duplicate_key_count(orders, ["order_id"]))
print(ex.missing_delivery_by_status(orders))
print(ex.validate_orders(orders)[:10])
```

Record in notes.md: row counts per table, the grain test results, missing-value counts by status, how many reviews `latest_review_per_order` removed, how many people bought more than once, and every issue `validate_orders` reports. Do not copy numbers from elsewhere — only what your run printed.

## Stretch

Profile all nine Olist files and draw the table relationships (keys and cardinalities) as a small ER diagram in notes.md, in the style of the [Chinook schema reference](../../01-sql/chinook-schema.md).

## Important pandas pitfalls

- `df[df.a > 1]["b"] = 0` is chained assignment and does not reliably write; use `df.loc[df.a > 1, "b"] = 0` on a frame you own.
- `inplace=True` rarely saves memory and makes code harder to follow; return new frames.
- `value_counts()` hides missing values unless you pass `dropna=False`.
- `pd.to_datetime` without a format guesses; check a few parsed values, and use `errors="coerce"` plus a count of `NaT`.
- Comparing with `NaN` (`df.col == np.nan`) is always `False`; use `.isna()`.

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Official documentation | [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html) | Core API tour | Core |
| Official documentation | [Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) | `NaN`, `NaT`, `pd.NA` | Core |
| Official documentation | [Comparison with SQL](https://pandas.pydata.org/docs/getting_started/comparison/comparison_with_sql.html) | Map your SQL knowledge to pandas | Core |
| Official documentation | [Copy-on-Write](https://pandas.pydata.org/docs/user_guide/copy_on_write.html) | Why modifying slices misbehaves | Further |
| Dataset | [Olist on Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) | Source, schema description and license | Core |

## Done when

- [ ] All twelve exercises attempted; `python exercises.py` reports 12 passed.
- [ ] Functions applied to the real Olist files; actual results recorded in notes.md.
- [ ] Dataset version, download date and license recorded.
- [ ] *Explain* questions answered; one corrected mistake documented.
