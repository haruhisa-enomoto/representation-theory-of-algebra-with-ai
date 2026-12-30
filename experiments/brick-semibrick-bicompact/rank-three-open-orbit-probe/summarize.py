"""Tabulate the probe outputs: python summarize.py <data-dir>"""
import sys, json, glob, os, collections


def wit(r):
    x = r.get('witness')
    if not x:
        return None
    return x[0] if isinstance(x[0], list) else x


rows = []
tot = collections.Counter()
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.jsonl'))):
    lines = [json.loads(l) for l in open(f)]
    rs = [r for r in lines[1:] if 'status' in r]
    if os.path.basename(f).startswith(('climb', 'endo', 'skel')) or not rs:
        continue
    c = collections.Counter(r['status'] for r in rs)
    fin = [r for r in rs if r['status'] == 'finite']
    inf = [r for r in rs if r['status'] == 'E-infinite']
    twoleaf = os.path.basename(f).startswith(('out_', 'rnd', 'sint'))
    wn = collections.Counter(wit(r)[0] if twoleaf else max(map(abs, wit(r))) for r in inf)
    maxch = max((r['chambers'] for r in fin), default=0)
    maxray = max((max(map(abs, r['maxray'])) for r in fin if 'maxray' in r), default=0)
    rows.append((os.path.basename(f), len(rs), c['E-infinite'], c['finite'], c['CANDIDATE'], c['ERROR'],
                 dict(sorted(wn.items())), maxch, maxray))
    tot.update(c)
    tot['n'] += len(rs)
print('| file | algebras | not E-finite | brick-finite | candidate | witness size (x for two-leaf files, max-norm otherwise): count | largest closed fan | largest ray coordinate |')
print('|---|---|---|---|---|---|---|---|')
for r in rows:
    print(f'| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[6]} | {r[7]} | {r[8]} |')
print()
print(dict(tot))
