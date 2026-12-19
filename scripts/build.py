import csv
import json
from statistics import median, correlation
from source import ROOT, snapshot

OUT = ROOT / 'data/processed'
REPORTS = ROOT / 'reports'
names = ['Adelie', 'Chinstrap', 'Gentoo']


def calculate():
    with snapshot().open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    points = []
    for row in rows:
        kind, x, y = [row[key] for key in ('species','flipper_length_mm','body_mass_g')]
        if any(value in ('', 'NA') for value in (kind,x,y)):
            continue
        if kind not in names or not (0 < float(x) < 1000 and 0 < float(y) < 50000):
            raise ValueError(row)
        points.append((kind,float(x),float(y)))
    stats = []
    for label in ['All'] + names:
        pairs = [(x,y) for k,x,y in points if label in ('All',k)]
        if len(pairs) < 3:
            raise ValueError(label)
        x,y = zip(*pairs)
        if min(x)==max(x) or min(y)==max(y):
            raise ValueError('Zero variance')
        stats.append(dict(group=label,n=len(y),mass=median(y),r=round(correlation(x,y),6)))
    if sum(s['n'] for s in stats[1:]) != len(points):
        raise ValueError('Group count mismatch')
    OUT.mkdir(parents=True,exist_ok=True)
    for name,header,values in [
        ('clean',['species','flipper_length_mm','body_mass_g'],points),
        ('summary',list(stats[0]),[s.values() for s in stats])]:
        with (OUT / (name+'.csv')).open('w',encoding='utf8',newline='') as f:
            writer=csv.writer(f,lineterminator='\n')
            writer.writerow(header)
            writer.writerows(values)
    return rows,points,stats


if __name__ == '__main__':
    rows, points, stats = calculate()
    print(len(rows), len(points),stats)
    import subprocess, sys
    import charts, harness
    subprocess.run([sys.executable, str(ROOT/'scripts/test_mcp.py')],check=True)
    charts.render(rows,points,stats)
    harness.render()
