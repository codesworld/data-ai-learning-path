from sample_data import sample
import polars as pl


def run(m):
    df = sample()
    original = df.clone()
    lookup = pl.DataFrame({'state':['SP','RJ'],'region':['SE','SE']})
    tests = [
        lambda: m.clean_state(df)['state'].to_list() == ['SP','SP','RJ',None],
        lambda: m.parse_dates(df).schema['purchased'] == pl.Date,
        lambda: m.february(df)['order_id'].to_list() == ['b','c'],
        lambda: m.missing(df).row(0) == (0,1,0,1,1),
        lambda: m.late_flag(df)['late'].to_list() == [False,True,None,False],
        lambda: m.by_state(df).rows() == [('RJ',1,0),('SP',2,2),(None,1,1)],
        lambda: m.top_two(df)['order_id'].to_list() == ['b','a'],
        lambda: m.state_total(df)['state_cents'].to_list() == [350,350,None,0],
        lambda: m.enrich(df,lookup)['region'].to_list() == ['SE','SE','SE',None],
        lambda: isinstance(m.lazy_known(df),pl.LazyFrame) and m.lazy_known(df).collect().rows() == [('a',100),('b',250),('d',0)],
    ]
    passed = failed = todo = 0
    for i, test in enumerate(tests, 1):
        try:
            if not test():
                raise AssertionError('Unexpected result')
            if not df.equals(original):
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
