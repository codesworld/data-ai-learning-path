from sample_data import sample
import polars as pl

print('Polars',pl.__version__)
import pandas as pd
print('pandas',pd.__version__)
orders, items = sample()
print(pd.DataFrame(orders))
print(pl.DataFrame(items))
print('Count orders and item rows separately before joining.')
