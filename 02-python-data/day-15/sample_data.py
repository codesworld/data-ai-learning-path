import pandas as pd
import polars as pl

def sample():
    orders = {"order_id":["a","b","c","d","e"],
              "order_purchase_timestamp":["2018-01-01 00:00:00","2018-01-25 12:00:00",
              "2018-03-31 23:59:59","2018-04-01 00:00:00","2017-12-31 23:59:59"]}
    items = {"order_id":["a","a","c","d","e"],"price":["0.10","0.20","2.50","1.00","2.00"]}
    return orders, items
