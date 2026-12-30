"""python report_tables.py DATADIR   Markdown tables for the results record, from the scan outputs."""
import sys, json, os, glob, collections
import engine

D = sys.argv[1]


def rows_of(fn):
    with open(fn) as fh:
        for l in fh:
            r = json.loads(l)
            if 'status' in r:
                yield r


def table(files, key='dim', title=''):
    acc = collections.defaultdict(lambda: collections.Counter())
    mc = collections.Counter()
    for fn in files:
        for r in rows_of(fn):
            a = acc[r[key]]
            a['n'] += 1
            a[r['status']] += 1
            a['cpu'] += r.get('sec', 0)
            if r['status'] == 'E-infinite':
                a['w%d' % max(map(abs, r['witness']))] += 1
                a['tits'] += engine.orbit_form(r['cartan'], r['witness']) <= 0
                a['dis'] += len(set(r['coranks'])) > 1
            if r['status'] == 'finite':
                mc[r[key]] = max(mc[r[key]], r['chambers'])
                a['eul'] += not r.get('euler', True)
    print(title)
    print('| %s | algebras | finite | E-infinite | flagged | witness max-norm 1 / 2 / 3 / 4 / 5+ | orbit form ≤ 0 | largest finite fan |' % key)
    print('|---|---|---|---|---|---|---|---|')
    tot = collections.Counter()
    for d in sorted(acc):
        a = acc[d]
        fl = a['n'] - a['finite'] - a['E-infinite']
        w5 = sum(v for k, v in a.items() if k.startswith('w') and int(k[1:]) >= 5)
        print('| %s | %d | %d | %d | %d | %d / %d / %d / %d / %d | %d | %d |' % (
            d, a['n'], a['finite'], a['E-infinite'], fl, a['w1'], a['w2'], a['w3'], a['w4'], w5, a['tits'], mc[d]))
        for k in ('n', 'finite', 'E-infinite', 'w1', 'w2', 'w3', 'w4', 'tits', 'eul', 'dis'):
            tot[k] += a[k]
        tot['fl'] += fl
        tot['w5'] += w5
    print('| total | %d | %d | %d | %d | %d / %d / %d / %d / %d | %d | |' % (
        tot['n'], tot['finite'], tot['E-infinite'], tot['fl'], tot['w1'], tot['w2'], tot['w3'], tot['w4'], tot['w5'], tot['tits']))
    print('Euler check failures: %d; corank triples that disagree: %d' % (tot['eul'], tot['dis']))
    print()


g = lambda pat: sorted(glob.glob(os.path.join(D, pat)))
import re
main = [f for f in g('mono_*.jsonl') if re.fullmatch(r'mono_\d\d(_\d\d)?\.jsonl', os.path.basename(f))]
table(main, 'dim', 'Monomial algebras, at most two loops per vertex, F_p: ' + ', '.join(os.path.basename(f) for f in main))
table(g('mono3loops_*.jsonl'), 'dim', 'Monomial algebras with a vertex carrying exactly three loops, F_p')
table(g('mono_q71_*.jsonl'), 'dim', 'Monomial algebras on quiver 71 only, F_p')
ids = [f for f in g('ident_*.jsonl') if 'gf' not in f]
table(ids, 'dim', 'Identifications, F_p, by dimension of the quotient')
table(ids, 'cover_dim', 'Identifications, F_p, by dimension of the monomial cover')
for fld in ('gf2', 'gf3'):
    table(g('mono_*_%s.jsonl' % fld), 'dim', 'Monomial algebras over ' + fld)
    table(g('ident_*_%s.jsonl' % fld), 'cover_dim', 'Identifications over %s, by dimension of the monomial cover' % fld)


print('Exact certificates (certify.py)')
print('| file | uncovered weights | orbit form | pencil over Z | pencil mod p | corank 1 / 2 / 3 / 4+ | largest grid | failed |')
print('|---|---|---|---|---|---|---|---|')
tot = collections.Counter()
for fn in g('cert_*.jsonl'):
    c = collections.Counter()
    grid = 0
    with open(fn) as fh:
        for l in fh:
            r = json.loads(l)
            if 'ok' not in r:
                continue
            c['n'] += 1
            if not r['ok']:
                c['failed'] += 1
                continue
            c[r['method']] += 1
            grid = max(grid, r.get('grid', 0))
            if 'c' in r:
                c['c%d' % min(r['c'], 4)] += 1
    print('| %s | %d | %d | %d | %d | %d / %d / %d / %d | %d | %d |' % (
        os.path.basename(fn)[5:-6], c['n'], c['orbit'], c['pencil'], c['pencil mod p'], c['c1'], c['c2'], c['c3'], c['c4'], grid, c['failed']))
    tot.update(c)
print('| total | %d | %d | %d | %d | %d / %d / %d / %d | | %d |' % (
    tot['n'], tot['orbit'], tot['pencil'], tot['pencil mod p'], tot['c1'], tot['c2'], tot['c3'], tot['c4'], tot['failed']))
