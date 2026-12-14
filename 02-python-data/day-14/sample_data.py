import polars as pl

def sample():
    return pl.DataFrame({
        "order_id": ["a","b","c","d"],
        "state": [" sp ", "SP", "RJ", None],
        "purchased": ["2018-01-01","2018-02-01","2018-02-28","2018-03-01"],
        "cents": [100, 250, None, 0],
        "days_late": [-1, 2, None, 0],
    })
