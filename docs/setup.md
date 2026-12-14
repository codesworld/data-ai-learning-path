# Setup

## VS Code and Git

Open **only the data-ai-learning-path folder** as the repository root, not its parent ChatGPT project. Use VS Code for files, notes and version control; execute SQL in Workbench. 

## Existing MySQL Workbench + Chinook

1. Connect using your existing Workbench connection. Keep passwords in the connection manager.
2. In SCHEMAS, double-click your existing Chinook schema to make it the default.
3. Open `01-sql/day-01/00-warmup.sql` in Workbench and run statements one at a time.
4. Confirm `DATABASE()`, server version, table names and columns. SQL files assume upstream names such as `Customer`, `Track` and `Invoice`. Match your installation's exact case/names if they differ.
5. Open `exercises.sql`, add your queries and save back to this repository.

Do not reimport Chinook over an existing database. If it is missing, obtain the MySQL script from the [upstream project](https://github.com/lerocha/chinook-database) and inspect its creation/drop statements before importing into a separate practice database.

Day 01 uses basic MySQL syntax. Days 03–04 require MySQL 8.0+ for CTEs and window functions. The Day 05 lab's `CHECK` constraints are enforced from MySQL 8.0.16; `EXPLAIN ANALYZE` is available from 8.0.18. Workbench's version is not the database server's version.

## Later: Colab

Upload `templates/colab-session.ipynb` to Colab, rename it for the session, and save the downloaded notebook into `02-python-data/day-08/` when that work begins. [Colab supports Jupyter notebooks](https://research.google.com/colaboratory/faq.html); its runtime is temporary, so save your work.

The template records package versions and provides empty sections for your work. It contains no completed analysis. Install missing analysis packages in a notebook cell only when needed. Do not run the whole requirements file blindly over a managed runtime.

Keep small, non-sensitive outputs that support conclusions. Remove credentials, personal paths and private data from cells and outputs before committing.

## Optional local Python environment

Not needed for SQL or hosted Colab. From the repository root in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

If the Python launcher is unavailable, use `python -m venv .venv`. Dependencies are an unpinned starting set, not a tested lockfile. At your first successful Python session, record Python/package versions; add a reviewed, pinned environment file for any finished project.

## Later: Databricks and ML

Use the Spark/Python environment provided by the chosen Databricks runtime. Record its version in session notes. Do not install an unrelated PySpark version into that runtime. Export notebooks as source files or .ipynb into the relevant session folder and document input paths as configurable values.

ML dependencies will be chosen and recorded when an actual ML project begins. No cloud resources, accounts or paid jobs are created by this repository.


## SQL expansion S01–S14

Use MySQL 8.0.31 or newer for INTERSECT and EXCEPT. Use an isolated practice instance. Upstream SQL installers may drop their own schemas. Inspect existing databases first. The local compatibility run used MySQL 8.0.40 and the same sample databases as SQL Data Engineering Masterclass. If those schemas are already present, use them directly.

| Session | Source and setup | Check |
|---|---|---|
| S01–07, S09, S11 | [Chinook](https://github.com/lerocha/chinook-database), MySQL 1.4.5, MIT. Use the selected Chinook schema. S09 also requires [Day 05 setup](../01-sql/day-05/practice-setup.sql) on a disposable server. Switch back to Chinook afterwards. | 412 invoices in this release |
| S08 | [Sakila installation](https://dev.mysql.com/doc/sakila/en/sakila-installation.html). Load sakila-schema.sql then sakila-data.sql. Keep the distribution notices. | 16,044 rentals |
| S10 | [Employees](https://github.com/datacharmer/test_db), CC BY-SA 3.0. Start mysql in the extracted directory and run SOURCE employees.sql so relative dump paths resolve. | 300,024 employees |
| S12 | [MyWind](https://github.com/dalers/mywind), BSD licence. Import northwind.sql then northwind-data.sql. Only temporary tables are used for changes. | 48 orders in this variant |
| S13–14 | [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), CC BY-NC-SA 4.0. Use the same extract as Python Day 11. | 99,441 orders, 112,650 items and 99,441 customer rows |

### Olist setup

For a fresh checkout extract the CSVs there and run `python 01-sql/prepare_olist.py` from the project root. It uses only Python's standard library and refuses to overwrite course_olist.sql. Reuse the generated file if it exists.

On a new lab server, run `mysql -u USER -p` from data/raw/olist and then `SOURCE course_olist.sql`. Verify that course_olist does not already exist before using SOURCE. Stop on any import error. If populated, skip the import and run the S13 warm-up. This is a local subset of columns from customers, orders and order_items. The scripts use purchased, delivered and promised as shorter names for the purchase, actual delivery and estimated delivery timestamps. Item prices exclude freight. Do not publish the raw files or generated SQL.

The archive retrieved on 2026-12-14 had SHA-256 `967e41e04fc306fe604e2a693f488995a8b41e5047418f8a5c8e4abd6deca784`. The Kaggle version number was not independently confirmed. The test instance was stopped after verification. No import into a personal Workbench server is implied.
