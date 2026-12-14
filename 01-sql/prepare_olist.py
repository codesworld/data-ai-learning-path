"""Build a local, importable SQL file from the Olist CSVs. Python 3.9+."""
from pathlib import Path
from datetime import datetime
from decimal import Decimal
import csv, re
raw = Path(__file__).resolve().parents[1] / "data/raw/olist"
output = raw / "course_olist.sql"

def literal(value, kind):
    if not value:
        return 'NULL'
    if kind == 'time':
        value = datetime.strptime(value, '%Y-%m-%d %H:%M:%S').isoformat(' ')
    elif kind == 'number':
        amount = Decimal(value)
        if not amount.is_finite():
            raise ValueError(value)
        return format(amount, 'f')
    elif not re.fullmatch('[A-Za-z0-9_-]+', value):
        raise ValueError('Unexpected ID or category')
    return "'" + value + "'"

tables = [
    ('customers', 'customer_id CHAR(32) PRIMARY KEY, customer_unique_id CHAR(32) NOT NULL, customer_state CHAR(2)',
     [('customer_id','id'),('customer_unique_id','id'),('customer_state','id')]),
    ('orders', 'order_id CHAR(32) PRIMARY KEY, customer_id CHAR(32), order_status VARCHAR(30), purchased DATETIME, delivered DATETIME, promised DATETIME, INDEX(purchased), INDEX(customer_id)',
     [('order_id','id'),('customer_id','id'),('order_status','id'),('order_purchase_timestamp','time'),('order_delivered_customer_date','time'),('order_estimated_delivery_date','time')]),
    ('order_items', 'order_id CHAR(32), order_item_id INT, price DECIMAL(12,2), freight_value DECIMAL(12,2), PRIMARY KEY(order_id,order_item_id)',
     [('order_id','id'),('order_item_id','number'),('price','number'),('freight_value','number')])]
with output.open('x', encoding='utf-8') as dest:
    print('CREATE DATABASE course_olist;\nUSE course_olist;', file=dest)
    for table, schema, columns in tables:
        print(f'CREATE TABLE {table} ({schema});', file=dest)
        rows = []
        with (raw / f'olist_{table}_dataset.csv').open(encoding='utf-8-sig', newline='') as source:
            for row in csv.DictReader(source):
                rows.append('(' + ','.join(literal(row[key], kind) for key,kind in columns) + ')')
                if len(rows) == 500:
                    print(f'INSERT INTO {table} VALUES ' + ','.join(rows) + ';', file=dest)
                    rows.clear()
        if rows:
            print(f'INSERT INTO {table} VALUES ' + ','.join(rows) + ';', file=dest)
print(output)
