from sample_data import sample
import polars as pl
import pandas as pd


def run(m):
    orders,items = sample()
    po,pi = pd.DataFrame(orders),pd.DataFrame(items)
    lo,li = pl.DataFrame(orders),pl.DataFrame(items)
    expected = [('2018-01',2,1,30),('2018-03',1,0,250)]
    left = pd.DataFrame(expected,columns=['month','orders','missing','cents'])
    right = pl.DataFrame(expected,schema=list(left.columns),orient='row')
    tests = [
        lambda: m.pandas_q1(po).to_records(index=False).tolist() == [('a','2018-01'),('b','2018-01'),('c','2018-03')],
        lambda: m.polars_q1(lo).rows() == [('a','2018-01'),('b','2018-01'),('c','2018-03')],
        lambda: m.pandas_lines(pi)['cents'].tolist() == [30,250,100,200],
        lambda: m.polars_lines(li).rows() == [('a',30),('c',250),('d',100),('e',200)],
        lambda: m.pandas_report(po,pi).to_records(index=False).tolist() == expected,
        lambda: m.polars_report(lo,li).rows() == expected,
        lambda: m.compare(left,right) and not m.compare(left,right.with_columns(pl.col('cents')+1)),
        lambda: m.summary([3,1,2]) == (2,1,3),
    ]
    passed = failed = todo = 0
    for i, test in enumerate(tests, 1):
        try:
            if not test():
                raise AssertionError('Unexpected result')
            if not po.equals(pd.DataFrame(orders)) or not pi.equals(pd.DataFrame(items)):
                raise AssertionError('Input changed')
        except NotImplementedError:
            todo += 1
            print(f'E{i:02} TODO')
        except Exception as exc:
            failed += 1
            print(f'E{i:02} FAIL {exc}')
        else:
            passed += 1
            print(f'E{i:02} PASS')
    print(f'{passed} passed, {failed} failed, {todo} not attempted')
    if failed:
        raise SystemExit(1)
