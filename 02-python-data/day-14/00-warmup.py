from sample_data import sample
import polars as pl

print('Polars',pl.__version__)
df = sample()
print(df, df.schema)
query = df.lazy().filter(pl.col('cents').is_not_null()).select('order_id','cents')
print(query.explain())
print(query.collect())
