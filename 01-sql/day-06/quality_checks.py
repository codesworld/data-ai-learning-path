"""Run fixture checks through the classic MySQL client. Use a saved login path."""
from pathlib import Path
import argparse, subprocess
parser = argparse.ArgumentParser()
parser.add_argument('--mysql', default='mysql')
parser.add_argument('--login-path', default='course')
parser.add_argument('--port', type=int)
args = parser.parse_args()
connection = ['--login-path='+args.login_path] if not args.port else ['--no-defaults','--host=127.0.0.1','--port='+str(args.port),'--user=root']
folder = Path(__file__).parent
warm = (folder / '00-warmup.sql').read_text(encoding='utf8')
ref = (folder / 'reference-solutions.sql').read_text(encoding='utf8')
batch = ref[ref.index('-- E07:'):ref.index('-- E08:')]
report = ref[ref.index('-- E10:'):ref.index('-- E11:')]
cases = [
    ('seed defects', '', ['FAIL','1','1','1','3']),
    ('replay leaves unexpected key', batch, ['FAIL','0','1','0','1']),
    ('equal inputs', batch + 'DELETE FROM lab_target WHERE record_id=4;', ['PASS','0','0','0','0']),
    ('zero versus null', batch + 'DELETE FROM lab_target WHERE record_id=4; UPDATE lab_target SET amount=0 WHERE record_id=2;', ['FAIL','0','0','1','1'])]
for label, change, expected in cases:
    sql = '\n'.join([warm,change,report])
    result = subprocess.run([args.mysql, *connection, '--batch',
        '--skip-column-names', '--database=Chinook'], input=sql, text=True,
        capture_output=True, check=True)
    actual = result.stdout.splitlines()[-1].split('\t')[:5]
    if actual != expected:
        raise SystemExit(f'{label} expected {expected}, got {actual}')
    print('Passed', label)

