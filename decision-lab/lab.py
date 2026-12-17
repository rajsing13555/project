"""Reproduce the decision experiments and their static portfolio."""
import argparse
import csv
import importlib
import json
import os
from pathlib import Path

for var in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[var] = '1'

ROOT = Path(__file__).resolve().parent
FEATURED = ['dispatch', 'uplift', 'policy', 'checkout', 'roadmap']


def load_case(folder):
    case = json.loads((folder/'case.json').read_text())
    model = importlib.import_module(f'projects.{folder.name}.model')
    case['values'] = [[round(float(x), 3) for x in row] for row in model.run(case['levels'])]
    assert len(case['values']) == len(case['levels'])
    assert all(len(row) == 3 for row in case['values'])
    if folder.name == 'dispatch':
        case["plans"] = [model.allocate(x)[0].astype(int).tolist() for x in case["levels"]]
        case['notes'] = [
            'Units sent by hubs A, B and C: ' + ', '.join(str(int(v)) for v in model.allocate(level)[0].sum(1)[:3])
            for level in case['levels']]
    if folder.name == 'roadmap':
        case['notes'] = ['Selected: ' + ', '.join(i[0] for i in model.choose(w)) for w in case['levels']]
    return case


def write_case(folder, case):
    header = [case['axis'] + ' (' + case['unit'].strip() + ')', *case['metrics']]
    rows = [[x, *v] for x, v in zip(case['levels'], case['values'])]
    if 'notes' in case:
        header.append('Plan')
        for row, note in zip(rows, case['notes']):
            row.append(note)
    with (folder/'results.csv').open('w', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)
    table = ['| ' + ' | '.join(map(str, row)) + ' |' for row in [header, ['---']*len(header), *rows]]
    lines = [f"# {case['title']}", f"**{case['role']}** · {case['method']}", case['question'],
             '## Method and assumptions', case['how'], '## Results', case['finding'],
             '\n'.join(table), '## Decision rule', case['use'], '## Limitations', case['limit'],
             '## Reproduce', 'From the decision-lab directory after installing [dependencies](../../requirements.txt), run',
             '    python lab.py ' + folder.name,
             '[Model](model.py) · [Scenario settings](case.json) · [CSV](results.csv) · [Portfolio](../../README.md)']
    if (folder/'brief.md').exists():
        lines.append('[Product brief and acceptance criteria](brief.md)')
    (folder/'README.md').write_text('\n\n'.join(lines)+'\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', nargs='?', default='all')
    args = parser.parse_args()
    paths = sorted(p.parent for p in (ROOT/'projects').glob('*/case.json'))
    if args.project != 'all':
        paths = [p for p in paths if p.name == args.project]
    if not paths:
        parser.error('Unknown project. See README.md for folder names.')
    cases = []
    for path in paths:
        case = load_case(path)
        print(path.name, case['values'][case['default']])
        write_case(path, case)
        cases.append(case)
    if args.project == 'all':
        cases.sort(key=lambda c: FEATURED.index(c['slug']) if c['featured'] else 10)
        (ROOT/'data.js').write_text('const CASES = ' + json.dumps(cases, ensure_ascii=False, allow_nan=False) + ';\n')


if __name__ == '__main__':
    main()
