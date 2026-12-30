"""python summarize.py FILE...   Table of outcomes per dimension for scan output files."""
import sys, json, collections
import engine

rows = []
for fn in sys.argv[1:]:
    with open(fn) as fh:
        for n, l in enumerate(fh):
            r = json.loads(l)
            if 'status' in r:
                rows.append(r)
dims = sorted(set(r['dim'] for r in rows))
print('dim | algebras | finite | E-infinite | candidate | other | witness norm: count | orbit form<=0 | max chambers (finite) | cpu s')
for d in dims:
    R = [r for r in rows if r['dim'] == d]
    c = collections.Counter(r['status'] for r in R)
    w = collections.Counter(max(map(abs, r['witness'])) for r in R if r['status'] == 'E-infinite')
    t = sum(1 for r in R if r['status'] == 'E-infinite' and engine.orbit_form(r['cartan'], r['witness']) <= 0)
    mc = max([r['chambers'] for r in R if r['status'] == 'finite'], default=0)
    other = len(R) - c['finite'] - c['E-infinite'] - c['CANDIDATE']
    print(d, '|', len(R), '|', c['finite'], '|', c['E-infinite'], '|', c['CANDIDATE'], '|', other, '|',
          ', '.join('%d: %d' % kv for kv in sorted(w.items())), '|', t, '|', mc, '|', round(sum(r['sec'] for r in R)))
bad = [r for r in rows if r['status'] == 'finite' and not r.get('euler', True)]
dis = [r for r in rows if r['status'] == 'E-infinite' and len(set(r['coranks'])) > 1]
print('total', len(rows), '| Euler failures', len(bad), '| corank triples that disagree', len(dis))
for r in rows:
    if r['status'] not in ('finite', 'E-infinite'):
        print('UNRESOLVED', json.dumps(r))
deep = [r for r in rows if r['status'] == 'E-infinite' and max(map(abs, r['witness'])) >= 3]
for r in deep:
    print('DEEP', json.dumps({k: r[k] for k in ('dim', 'arrows', 'paths', 'cartan', 'witness', 'coranks', 'tits', 'chambers') if k in r}))
