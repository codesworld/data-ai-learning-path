"""Day 11 warm-up: list the Olist files you downloaded, their columns and row counts.

Run from this folder: `python 00-warmup.py`. Expects the CSV files in data/raw/olist/.
"""
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data" / "raw" / "olist"

print("pandas", pd.__version__, "| Python", sys.version.split()[0])
if not DATA.exists():
    sys.exit(f"Folder not found: {DATA}\nDownload Olist from Kaggle and unzip the CSV files there.")

for path in sorted(DATA.glob("*.csv")):
    df = pd.read_csv(path, nrows=5)
    rows = sum(len(chunk) for chunk in pd.read_csv(path, chunksize=50000, usecols=[0]))
    print(f"\n{path.name}: {rows:,} rows")
    print("  columns:", ", ".join(df.columns))
