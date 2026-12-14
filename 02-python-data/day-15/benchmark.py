"""Compare transformations in isolated workers on the local Olist files."""
import json
from pathlib import Path
import platform
import subprocess
import sys
from time import perf_counter

RAW = Path(__file__).resolve().parents[2] / 'data/raw/olist'
EXPECTED = [['2018-01',7269,49,95003036], ['2018-02',6728,34,84417871],
            ['2018-03',7211,23,98321344]]


def worker(engine):
    import psutil
    import pandas as pd
    import polars as pl
    if '--student' in sys.argv:
        import exercises as solution
    else:
        import reference_solutions as solution
    order_path = RAW / 'olist_orders_dataset.csv'
    item_path = RAW / 'olist_order_items_dataset.csv'
    a = ['order_id','order_purchase_timestamp']
    b = ['order_id','price']
    if engine == 'pandas':
        orders = pd.read_csv(order_path, usecols=a, dtype=str)
        items = pd.read_csv(item_path, usecols=b, dtype=str)
        report = solution.pandas_report
    else:
        orders = pl.read_csv(order_path, columns=a, infer_schema=False)
        items = pl.read_csv(item_path, columns=b, infer_schema=False)
        report = solution.polars_report
    report(orders, items)
    times = []
    for _ in range(5):
        start = perf_counter()
        frame = report(orders, items)
        times.append(perf_counter() - start)
    rows = frame.values.tolist() if engine == 'pandas' else frame.rows()
    mem = psutil.Process().memory_info()
    if hasattr(mem, 'peak_wset'):
        peak = mem.peak_wset
    else:
        import resource
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if sys.platform != 'darwin':
            peak *= 1024
    print(json.dumps(dict(rows=rows, columns=list(frame.columns), times=times,
                          summary=solution.summary(times), peak_mib=peak/2**20,
                          version=pd.__version__ if engine == 'pandas' else pl.__version__)))


def compare():
    reports = {}
    for engine in ('pandas','polars'):
        cmd = [sys.executable, str(Path(__file__).resolve()), '--worker', engine]
        if '--student' in sys.argv:
            cmd.append('--student')
        reports[engine] = json.loads(subprocess.check_output(cmd, text=True))
    for name, result in reports.items():
        if result['columns'] != ['month','orders','missing','cents'] or result['rows'] != EXPECTED:
            raise SystemExit(f'{name} disagrees with the SQL baseline. Inspect filters and source version.')
    print('Both engines match all three SQL rows.', EXPECTED)
    print(platform.system(),platform.machine(),platform.python_version())
    for name, result in reports.items():
        med, low, high = result['summary']
        print(f"{name} {result['version']} median {med:.4f}s range {low:.4f}–{high:.4f}s peak {result['peak_mib']:.1f} MiB")


if __name__ == '__main__':
    if '--worker' in sys.argv:
        worker(sys.argv[2])
    else:
        compare()
